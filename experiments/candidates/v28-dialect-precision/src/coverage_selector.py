from __future__ import annotations

import ast
import json
import re
from pathlib import Path
import zlib

from .changeset import ChangeSet
from .input_validator import TestMetadata
from .test_selector import FallbackLevel, SelectionDecision, UncertaintyLevel


_NON_LITERAL_VALUE_NODES = (
    ast.Call,
    ast.Lambda,
    ast.ListComp,
    ast.DictComp,
    ast.SetComp,
    ast.GeneratorExp,
    ast.Subscript,
    ast.Await,
    ast.Yield,
    ast.YieldFrom,
    ast.IfExp,
    ast.NamedExpr,
    ast.BoolOp,
    ast.Compare,
    ast.JoinedStr,
)


def _is_literal_value(value: ast.AST | None) -> bool:
    return value is not None and not any(
        isinstance(node, _NON_LITERAL_VALUE_NODES) for node in ast.walk(value)
    )


def _class_literal_constants(tree: ast.AST) -> dict[tuple[str, ...], str]:
    found: dict[tuple[str, ...], str] = {}

    def walk(node: ast.AST, classes: tuple[str, ...]) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.ClassDef):
                walk(child, (*classes, child.name))
            elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            else:
                if isinstance(child, ast.Assign):
                    for target in child.targets:
                        if isinstance(target, ast.Name) and _is_literal_value(child.value):
                            found[(*classes, target.id)] = ast.dump(child.value)
                elif isinstance(child, ast.AnnAssign) and isinstance(child.target, ast.Name):
                    if _is_literal_value(child.value):
                        found[(*classes, child.target.id)] = ast.dump(child.value)
                walk(child, classes)

    walk(tree, ())
    return found


def _changed_literal_constant_names(analysis) -> set[str]:
    if (
        analysis is None
        or getattr(analysis, "pre_ast", None) is None
        or getattr(analysis, "post_ast", None) is None
    ):
        return set()
    pre = _class_literal_constants(analysis.pre_ast)
    post = _class_literal_constants(analysis.post_ast)
    names: set[str] = set()
    for key in set(pre) | set(post):
        if key and pre.get(key) != post.get(key):
            names.add(key[-1])
    return names


def _name_tokens(names: set[str]) -> set[str]:
    tokens: set[str] = set()
    for name in names:
        for part in re.split(r"[^A-Za-z]+", name):
            if not part:
                continue
            for token in re.findall(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+", part):
                lowered = token.lower()
                if len(lowered) < 3:
                    continue
                tokens.add(lowered)
                if lowered.endswith("s") and len(lowered) > 3:
                    tokens.add(lowered[:-1])
    return tokens


class CoverageSelector:
    NARROW_MODE = "HG"

    def __init__(self, tests: list[TestMetadata], map_path: Path | None = None, source_root: Path | None = None):
        self.tests = tests
        if source_root is None:
            default_source_root = Path("/app/sqlglot")
            self.source_root = default_source_root if default_source_root.is_dir() else None
        else:
            self.source_root = source_root
        self.tests_by_id = {test.id: test for test in tests}
        self.tests_by_file: dict[str, list[int]] = {}
        for test in tests:
            self.tests_by_file.setdefault(test.file, []).append(test.number)

        if map_path is None:
            map_path = Path(__file__).resolve().parent.parent / "maps" / "maps.json.z"
        document = json.loads(zlib.decompress(map_path.read_bytes()))
        if document["source_commit"] != "eb11aec4be8cb2122afe713a4816662c3f0fb2fa":
            raise ValueError("Coverage map source commit mismatch")
        self.test_ids = document["test_ids"]
        self.files = document["files"]
        self.reverse_imports = document["reverse_imports"]
        self.fixtures = document["fixtures"]
        self.source_readers = document["source_readers"]
        self.dialect_tests = document.get("dialect_tests", {})
        self.ast_dialect_tests = document.get("ast_dialect_tests", {})
        self.optimizer_fixture_tests = {
            index
            for path, indexes in self.fixtures.items()
            if path.startswith("tests/fixtures/optimizer/")
            for index in indexes
        }
        self.line_maps = {
            path: {line: indexes for line, indexes in item["lines"]}
            for path, item in self.files.items()
        }
        type_index_path = map_path.parent / "type_index.json.z"
        if type_index_path.exists():
            from .equivalence import TypeIndex

            self.type_index = TypeIndex(type_index_path)
        else:
            self.type_index = None
        covered_ids = {
            document["test_ids"][index]
            for item in self.files.values()
            for index in item["file"]
        }
        self.unmapped_numbers = [test.number for test in tests if test.id not in covered_ids]
        self.evidence_vocab = document.get("evidence_token_vocab", [])
        self.evidence_func_tokens = document.get("evidence_func_tokens", [])
        self.evidence_constant_refs = document.get("evidence_constant_refs", {})
        self._evidence_ids = {token: i for i, token in enumerate(self.evidence_vocab)}
        self._fixture_marker_cache: dict[str, set[int]] = {}
        self._exec_union_cache: dict[str, set[int]] = {}

    def select_tests(self, changeset: ChangeSet) -> SelectionDecision:
        decision = SelectionDecision(commit_id=changeset.commit_id)
        if changeset.parse_status == "error" or changeset.parse_errors or changeset.parse_warnings:
            return self._full(decision, "parse_uncertainty")
        paths = changeset.get_all_changed_paths()
        if not paths:
            decision.analysis_status = "no_changes"
            return decision

        ast_identical_paths: set[str] = set()
        equivalent_paths: set[str] = set()
        analyses_by_path: dict[str, object] = {}
        if self.source_root is not None and any(path.endswith(".py") for path in paths):
            from .change_analysis import analyze_change
            from .patch_parser import FileOperation, Patch

            patch = Patch(
                commit_id=changeset.commit_id,
                file_changes=[changeset.file_changes[path] for path in sorted(changeset.file_changes)],
                parse_errors=list(changeset.parse_errors),
            )
            analysis = analyze_change(patch, self.source_root)
            if analysis.has_errors():
                return self._full(decision, "change_analysis_uncertainty")
            analyses_by_path = {item.path: item for item in analysis.file_analyses}
            for path, change in changeset.file_changes.items():
                item = analyses_by_path.get(path)
                if (
                    change.operation == FileOperation.MODIFIED
                    and item is not None
                    and item.ast_identical
                ):
                    ast_identical_paths.add(path)
                elif (
                    self.type_index is not None
                    and change.operation == FileOperation.MODIFIED
                    and item is not None
                    and item.pre_source
                    and item.post_source
                ):
                    from .equivalence import prove_equivalent

                    try:
                        if prove_equivalent(
                            path, item.pre_source, item.post_source, self.type_index
                        ):
                            equivalent_paths.add(path)
                    except Exception:
                        pass

        selected: set[int] = set()
        direct_numbers: set[int] = set()
        for path in sorted(paths):
            if path in equivalent_paths:
                self._select_ast_identical_source(path, selected)
            elif path in ast_identical_paths and path in self.files:
                self._select_ast_identical_source(path, selected)
            elif path.startswith("tests/") and path.endswith(".py"):
                direct_numbers.update(self.tests_by_file.get(path, []))
                if path not in self.tests_by_file and path not in self.files:
                    return self._full(decision, "unknown_test_module")
            elif path.endswith(".py"):
                if path not in self.files:
                    return self._full(decision, "unknown_source_file")
                self._select_source(path, changeset, selected, analyses_by_path.get(path))
            else:
                fixture_tests = self._fixture_tests(path)
                if not fixture_tests:
                    return self._full(decision, "unmapped_fixture_or_data")
                selected.update(fixture_tests)

        live_numbers = {
            self.tests_by_id[self.test_ids[index]].number
            for index in selected
            if 0 <= index < len(self.test_ids) and self.test_ids[index] in self.tests_by_id
        }
        live_numbers.update(direct_numbers)
        if live_numbers:
            live_numbers.update(self.unmapped_numbers)
        decision.selected_test_numbers = sorted(live_numbers)
        decision.candidate_test_numbers = list(decision.selected_test_numbers)
        decision.mandatory_test_numbers = list(decision.selected_test_numbers)
        decision.analysis_status = "coverage_hybrid"
        return decision

    def _select_source(self, path: str, changeset: ChangeSet, selected: set[int], analysis=None) -> None:
        item = self.files[path]
        change = changeset.file_changes.get(path)
        lexical_structural = self._structural_change(change)
        structural = lexical_structural
        line_numbers = set(changeset.added_lines.get(path, []))
        line_numbers.update(changeset.removed_lines.get(path, []))
        if not structural:
            structural = any(
                not any(
                    span[4] == "function" and span[1] <= line <= span[3]
                    for span in item["spans"]
                )
                for line in line_numbers
            )

        if structural or path == "sqlglot/serde.py":
            selected.update(item["file"])
        else:
            statement_scope = self._statement_scope(path, changeset, analysis)
            if statement_scope is not None:
                selected.update(statement_scope)
            else:
                local: set[int] = set()
                for line in sorted(line_numbers):
                    local.update(self.line_maps[path].get(line, []))
                    for span in item["spans"]:
                        if span[4] == "function" and span[1] <= line <= span[3]:
                            local.update(item["functions"].get(span[0], []))
                            break
                selected.update(local or item["file"])

        parts = Path(path).parts
        is_optimizer = len(parts) > 1 and parts[0] == "sqlglot" and parts[1] == "optimizer"
        if lexical_structural:
            selected.update(self._importer_coverage(path))
        elif is_optimizer:
            if "sqlglot/planner.py" in self.reverse_imports.get(self._module_name(path), []):
                selected.update(self._importer_coverage("sqlglot/planner.py", max_depth=0))
        if is_optimizer and structural:
            selected.update(self.optimizer_fixture_tests)
        selected.update(self.source_readers.get(path, []))
        if (
            structural
            and len(parts) == 3
            and parts[0] == "sqlglot"
            and parts[1] in {"dialects", "parsers", "generators"}
        ):
            stem = Path(path).stem
            selected.update(self.dialect_tests.get(stem, []))
            if self._class_literal_constant_changed(analysis):
                selected.update(
                    self._narrowed_ast_tests(stem, _changed_literal_constant_names(analysis))
                )

    def _narrowed_ast_tests(self, stem: str, names: set[str]) -> list[int]:
        full = self.ast_dialect_tests.get(stem, [])
        if not full:
            return full
        mode = self.NARROW_MODE
        if mode == "H0":
            return full
        if mode == "HA":
            union = self._exec_union_cache.get(stem)
            if union is None:
                union = set()
                for part in ("dialects", "parsers", "generators"):
                    module = f"sqlglot/{part}/{stem}.py"
                    if module in self.files:
                        union.update(self.files[module]["file"])
                self._exec_union_cache[stem] = union
            return [i for i in full if i in union]
        if mode == "HB":
            return [i for i in full if i in self._fixture_marker_tests(stem)]
        if not names:
            return full
        tokens = _name_tokens(names)
        token_ids = {self._evidence_ids[t] for t in tokens if t in self._evidence_ids}
        keyword_hits = [
            i
            for i in full
            if i < len(self.evidence_func_tokens)
            and not token_ids.isdisjoint(self.evidence_func_tokens[i])
        ]
        if mode == "HC":
            return keyword_hits if token_ids and self.evidence_func_tokens else full
        if mode == "HD":
            covered = self._symbol_covered_tests(names)
            return [i for i in full if i in covered] if covered else full
        if mode == "HE":
            return [i for i in full if self._test_ast_references(i, names)]
        if mode in ("HF", "HG"):
            covered = self._symbol_covered_tests(names)
            symbol_hits = [i for i in full if i in covered]
            if mode == "HF":
                if not covered:
                    return full
                return [
                    i
                    for i in full
                    if i in covered or not token_ids.isdisjoint(self.evidence_func_tokens[i])
                ]
            if symbol_hits and len(symbol_hits) * 2 <= len(full):
                return symbol_hits
            return keyword_hits if token_ids and self.evidence_func_tokens else full
        return full

    def _symbol_covered_tests(self, names: set[str]) -> set[int]:
        covered: set[int] = set()
        for name in names:
            for path, line in self.evidence_constant_refs.get(name, ()):
                covered.update(self.line_maps.get(path, {}).get(line, ()))
        return covered

    def _fixture_marker_tests(self, stem: str) -> set[int]:
        if stem in self._fixture_marker_cache:
            return self._fixture_marker_cache[stem]
        selected: set[int] = set()
        if self.source_root is not None:
            pattern = re.compile(r"(?im)^\s*#\s*dialect\s*:\s*([a-z0-9_]+)")
            for path in self.source_root.rglob("*"):
                if not path.is_file() or path.suffix not in {".sql", ".txt", ".yaml"}:
                    continue
                try:
                    markers = {m.lower() for m in pattern.findall(path.read_text(errors="ignore"))}
                except OSError:
                    continue
                if stem in markers:
                    selected.update(self.fixtures.get(path.relative_to(self.source_root).as_posix(), ()))
        self._fixture_marker_cache[stem] = selected
        return selected

    def _test_ast_references(self, index: int, names: set[str]) -> bool:
        test_id = self.test_ids[index]
        relative = test_id.split("::", 1)[0]
        function = re.sub(r"\[.*$", "", test_id.split("::")[-1])
        if self.source_root is None:
            return False
        try:
            source = (self.source_root / relative).read_text(errors="ignore")
            tree = ast.parse(source, filename=relative)
        except (OSError, SyntaxError, UnicodeDecodeError):
            return False
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == function:
                for child in ast.walk(node):
                    if isinstance(child, ast.Attribute) and child.attr in names:
                        return True
                    if isinstance(child, ast.Constant) and child.value in names:
                        return True
                return False
        return False

    @staticmethod
    def _class_literal_constant_changed(analysis) -> bool:
        if analysis is None or getattr(analysis, "pre_ast", None) is None or getattr(analysis, "post_ast", None) is None:
            return False
        return _class_literal_constants(analysis.pre_ast) != _class_literal_constants(analysis.post_ast)

    def _statement_scope(self, path: str, changeset: ChangeSet, analysis=None) -> set[int] | None:
        if analysis is None or getattr(analysis, "pre_ast", None) is None:
            return None
        removed = changeset.removed_lines.get(path, [])
        added = changeset.added_lines.get(path, [])
        if not removed or not added or set(removed) != set(added):
            return None

        from .change_analysis import ASTComparator

        ranges = ASTComparator.get_statement_ranges(analysis.pre_ast)
        if not ranges:
            return None
        line_map = self.line_maps.get(path, {})
        selected: set[int] = set()
        for line in removed:
            span = ASTComparator.innermost_statement_span(ranges, line)
            if span is None:
                return None
            for number in range(span[0], span[1] + 1):
                selected.update(line_map.get(number, []))
        if not selected:
            return None
        return selected

    def _select_ast_identical_source(self, path: str, selected: set[int]) -> None:
        return

    def _structural_change(self, change) -> bool:
        if change is None:
            return True
        for hunk in change.hunks:
            for raw_line in hunk.lines:
                if not raw_line.startswith(("+", "-")):
                    continue
                stripped = raw_line[1:].strip()
                if stripped.startswith((
                    "import ", "from ", "def ", "async def ", "class ", "@",
                    "global ", "nonlocal ", "__all__",
                )):
                    return True
                if any(token in stripped for token in (
                    "getattr(", "setattr(", "eval(", "exec(", "importlib",
                    "sys.modules", "__init_subclass__", "__getattr__",
                )):
                    return True
        return False

    def _importer_coverage(self, path: str, max_depth: int = 1) -> set[int]:
        selected: set[int] = set()
        pending = [(path, 0)]
        seen: set[str] = set()
        while pending:
            current, depth = pending.pop()
            if current in seen:
                continue
            seen.add(current)
            module = self._module_name(current)
            for importer in self.reverse_imports.get(module, []):
                if importer in self.files:
                    selected.update(self.files[importer]["file"])
                    if depth < max_depth:
                        pending.append((importer, depth + 1))
        return selected

    @staticmethod
    def _module_name(path: str) -> str:
        if path.endswith("/__init__.py"):
            path = path.removesuffix("/__init__.py")
        else:
            path = path.removesuffix(".py")
        return path.replace("/", ".")

    def _fixture_tests(self, path: str) -> set[int]:
        selected = set(self.fixtures.get(path, []))
        selected.update(self.source_readers.get(path, []))
        parent = Path(path).parent.as_posix()
        while parent not in {"", "."}:
            selected.update(self.fixtures.get(parent, []))
            parent = Path(parent).parent.as_posix()
        return selected

    def _full(self, decision: SelectionDecision, reason: str) -> SelectionDecision:
        decision.uncertainty_level = UncertaintyLevel.U3_STRUCTURAL
        decision.fallback_level = FallbackLevel.FULL
        decision.selected_test_numbers = [test.number for test in self.tests]
        decision.candidate_test_numbers = list(decision.selected_test_numbers)
        decision.mandatory_test_numbers = list(decision.selected_test_numbers)
        decision.analysis_status = reason
        return decision
