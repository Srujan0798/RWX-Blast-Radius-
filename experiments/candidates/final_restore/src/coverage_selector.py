from __future__ import annotations

import json
from pathlib import Path
import zlib

from .changeset import ChangeSet
from .input_validator import TestMetadata
from .test_selector import FallbackLevel, SelectionDecision, UncertaintyLevel


DIALECT_PARSER_MAP = {
    "dremio": "tests.dialects.test_dremio",
    "bigquery": "tests.dialects.test_bigquery",
    "clickhouse": "tests.dialects.test_clickhouse",
    "snowflake": "tests.dialects.test_snowflake",
    "databricks": "tests.dialects.test_databricks",
    "postgres": "tests.dialects.test_postgres",
    "mysql": "tests.dialects.test_mysql",
    "sqlite": "tests.dialects.test_sqlite",
    "tsql": "tests.dialects.test_tsql",
    "presto": "tests.dialects.test_presto",
    "spark": "tests.dialects.test_spark",
    "redshift": "tests.dialects.test_redshift",
    "athena": "tests.dialects.test_athena",
    "drill": "tests.dialects.test_drill",
    "duckdb": "tests.dialects.test_duckdb",
    "teradata": "tests.dialects.test_teradata",
    "oracle": "tests.dialects.test_oracle",
}

DIALECT_GENERATOR_MAP = DIALECT_PARSER_MAP.copy()


class CoverageSelector:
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
        self.call_graph = document.get("call_graph", {})
        self.function_callers = document.get("function_callers", {})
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
        # Build qualname -> file mapping from spans for importer traversal
        self.qualname_to_file: dict[str, str] = {}
        for rel_path, item in self.files.items():
            for span in item.get("spans", []):
                qualname = span[0]
                if qualname not in self.qualname_to_file:
                    self.qualname_to_file[qualname] = rel_path
        covered_ids = {
            document["test_ids"][index]
            for item in self.files.values()
            for index in item["file"]
        }
        self.unmapped_numbers = [test.number for test in tests if test.id not in covered_ids]

    def select_tests(self, changeset: ChangeSet) -> SelectionDecision:
        decision = SelectionDecision(commit_id=changeset.commit_id)
        if changeset.parse_status == "error" or changeset.parse_errors or changeset.parse_warnings:
            return self._full(decision, "parse_uncertainty")
        paths = changeset.get_all_changed_paths()
        if not paths:
            decision.analysis_status = "no_changes"
            return decision

        ast_identical_paths: set[str] = set()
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

        selected: set[int] = set()
        direct_numbers: set[int] = set()
        for path in sorted(paths):
            if path in ast_identical_paths and path in self.files:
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
        is_core_parser = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "parsers"
        is_core_generator = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "generators"
        is_dialect_module = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "dialects"
        is_typing_module = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "typing"

        if lexical_structural:
            selected.update(self._importer_coverage(path))
        elif is_optimizer:
            callers = self._call_graph_reachable(path, line_numbers, item)
            if callers:
                for caller in callers:
                    caller_path = self._qualname_to_path(caller)
                    if caller_path in self.files:
                        selected.update(self.files[caller_path]["file"])
            if "sqlglot/planner.py" in self.reverse_imports.get(self._module_name(path), []):
                selected.update(self._importer_coverage("sqlglot/planner.py", max_depth=0))
            selected.update(self._importer_coverage(path, max_depth=0))

        if is_optimizer and structural:
            selected.update(self.optimizer_fixture_tests)

        selected.update(self.source_readers.get(path, []))

        if structural:
            if is_dialect_module:
                stem = Path(path).stem
                selected.update(self.dialect_tests.get(stem, []))
            elif is_core_parser or is_core_generator:
                stem = Path(path).stem
                selected.update(self.dialect_tests.get(stem, []))
            elif is_typing_module:
                stem = Path(path).stem
                if stem in self.dialect_tests:
                    selected.update(
                        self.optimizer_fixture_tests.intersection(self.dialect_tests[stem])
                    )

        if is_dialect_module:
            selected.update(self.tests_by_file.get("tests/dialects/test_dialect.py", []))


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
        selected.update(self.source_readers.get(path, []))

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
                # Resolve importer to file path: try direct file, then qualname mapping
                importer_path = None
                if importer in self.files:
                    importer_path = importer
                elif importer in self.qualname_to_file:
                    importer_path = self.qualname_to_file[importer]
                if importer_path and importer_path in self.files:
                    selected.update(self.files[importer_path]["file"])
                    if depth < max_depth:
                        pending.append((importer_path, depth + 1))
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
        return selected

    def _full(self, decision: SelectionDecision, reason: str) -> SelectionDecision:
        decision.uncertainty_level = UncertaintyLevel.U3_STRUCTURAL
        decision.fallback_level = FallbackLevel.FULL
        decision.selected_test_numbers = [test.number for test in self.tests]
        decision.candidate_test_numbers = list(decision.selected_test_numbers)
        decision.mandatory_test_numbers = list(decision.selected_test_numbers)
        decision.analysis_status = reason
        return decision