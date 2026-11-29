#!/usr/bin/env python3
"""Offline policy search over the real coverage map and the real scorer.

Evaluates candidate selection policies end to end -- selection, official
scheduling, and the official scoring formula -- without a Docker build, so a
policy can be measured in seconds instead of minutes.

The "baseline" policy reproduces the frozen 148.440 s candidate exactly; every
other policy is a one-variable change from it.

answers.json is used only to report misses, the same way score.py does. No
policy reads it.
"""

from __future__ import annotations

import ast
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASELINE = ROOT / "experiments" / "candidates" / "p12-v21-baseline"
SQLGLOT = Path(
    "/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/p12img/sqlglot"
)

sys.path.insert(0, str(BASELINE))

from src.change_analysis import analyze_change  # noqa: E402
from src.changeset import build_all_changesets  # noqa: E402
from src.coverage_selector import CoverageSelector  # noqa: E402
from src.input_validator import TestMetadata  # noqa: E402
from src.patch_parser import Patch, parse_all_patches  # noqa: E402
from src.worker_scheduler import WorkerScheduler  # noqa: E402


def _load_score_module():
    spec = importlib.util.spec_from_file_location("official_score", ROOT / "score.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SCORE = _load_score_module()

DEFAULTS = {
    "statement_scope": False,
    "class_const_scope": False,
    "serde_function_scope": False,
    "optimizer_suite": False,
    "ast_statement_scope": False,
    "dialect_module_scope": False,
    "ifexp_statement_scope": False,
    "exact_line_scope": False,
    "drop_source_readers_ast_identical": False,
}


def load_tests():
    raw = json.loads((ROOT / "evaluation" / "sample" / "tests.json").read_text("utf-8"))["tests"]
    return [
        TestMetadata(
            number=t["number"],
            id=t["id"],
            file=t["file"],
            seconds=t["seconds"],
            skipped=t.get("skipped", False),
        )
        for t in raw
    ]


class PolicySelector(CoverageSelector):
    def __init__(self, tests, map_path, source_root, options):
        super().__init__(tests, map_path, source_root)
        self.options = {**DEFAULTS, **options}
        self._analysis_cache = {}
        self._ast_cache = {}

    def _analysis_for(self, changeset):
        if changeset.commit_id not in self._analysis_cache:
            patch = Patch(
                commit_id=changeset.commit_id,
                file_changes=[changeset.file_changes[p] for p in sorted(changeset.file_changes)],
                parse_errors=list(changeset.parse_errors),
            )
            self._analysis_cache[changeset.commit_id] = analyze_change(patch, self.source_root)
        return self._analysis_cache[changeset.commit_id]

    def _statement_scope(self, path, lines):
        """Coverage of the affected scope of each changed line.

        A changed line that is an ordinary statement only affects the tests
        that execute that statement. A changed line that is part of an if or
        while condition can redirect control flow to any branch of the
        enclosing function, so that case keeps function scope.
        """
        ranges = self._scope_ranges(path, lines)
        if ranges is None:
            return set(), False
        selected: set[int] = set()
        for start, end in ranges:
            if self.options["exact_line_scope"]:
                start = end = start
            for covered_line in range(start, end + 1):
                selected.update(self.line_maps[path].get(covered_line, []))
        return selected, True

    def _scope_ranges(self, path, lines):
        tree = self._ast_tree(path)
        if tree is None:
            return None
        statements = [n for n in ast.walk(tree) if isinstance(n, ast.stmt)]
        functions = [
            n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
        ]
        conditions = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.While)):
                test = node.test
                conditions.append((test.lineno, test.end_lineno or test.lineno))
            elif isinstance(node, ast.IfExp) and not self.options["ifexp_statement_scope"]:
                conditions.append((node.test.lineno, node.test.end_lineno or node.test.lineno))

        ranges = []
        for line in lines:
            enclosing = [n for n in statements if n.lineno <= line <= (n.end_lineno or n.lineno)]
            if not enclosing:
                return None
            node = min(enclosing, key=lambda n: (n.end_lineno or n.lineno) - n.lineno)
            is_condition = any(low <= line <= high for low, high in conditions)
            if is_condition:
                owners = [n for n in functions if n.lineno <= line <= (n.end_lineno or n.lineno)]
                if not owners:
                    return None
                owner = min(owners, key=lambda n: (n.end_lineno or n.lineno) - n.lineno)
                ranges.append((owner.lineno, owner.end_lineno or owner.lineno))
            else:
                ranges.append((node.lineno, node.end_lineno or node.lineno))
        return ranges

    def _ast_tree(self, path):
        if path in self._ast_cache:
            return self._ast_cache[path]
        tree = None
        if self.source_root is not None:
            source_file = self.source_root / path
            if source_file.exists():
                try:
                    tree = ast.parse(source_file.read_text(encoding="utf-8"), filename=path)
                except (OSError, SyntaxError):
                    tree = None
        self._ast_cache[path] = tree
        return tree

    def _select_ast_identical_source(self, path, selected):
        if self.options.get("drop_source_readers_ast_identical"):
            return
        super()._select_ast_identical_source(path, selected)

    def _select_source(self, path, changeset, selected):
        opt = self.options
        if not any(opt.values()):
            return super()._select_source(path, changeset, selected)
        item = self.files[path]
        change = changeset.file_changes.get(path)
        analysis = self._analysis_for(changeset)
        item_analysis = next((a for a in analysis.file_analyses if a.path == path), None)

        added = set(changeset.added_lines.get(path, []))
        removed = set(changeset.removed_lines.get(path, []))
        line_numbers = added | removed

        lexical_structural = self._structural_change(change)
        structural = lexical_structural
        if not structural:
            structural = any(
                not any(
                    span[4] == "function" and span[1] <= line <= span[3]
                    for span in item["spans"]
                )
                for line in line_numbers
            )

        # ---- local coverage -------------------------------------------------
        line_only: set[int] = set()
        function_scope: set[int] = set()
        missing_added = False
        for line in sorted(line_numbers):
            covered = self.line_maps[path].get(line)
            if covered:
                line_only.update(covered)
            elif line in added:
                missing_added = True
            for span in item["spans"]:
                if span[4] == "function" and span[1] <= line <= span[3]:
                    function_scope.update(item["functions"].get(span[0], []))
                    break

        local = line_only | function_scope
        statement_local = set(line_only)
        if missing_added:
            statement_local |= function_scope

        ast_statement_local = None
        if opt["ast_statement_scope"]:
            scope, complete = self._statement_scope(path, line_numbers)
            if complete:
                ast_statement_local = scope | line_only
            else:
                ast_statement_local = local

        parts = Path(path).parts
        is_optimizer = len(parts) > 1 and parts[0] == "sqlglot" and parts[1] == "optimizer"
        is_dialect_family = (
            len(parts) == 3
            and parts[0] == "sqlglot"
            and parts[1] in {"dialects", "parsers", "generators"}
        )
        stem = Path(path).stem
        dialect_scope = set(self.dialect_tests.get(stem, []))
        dialect_scope.update(self.tests_by_file.get("tests/dialects/test_dialect.py", []))
        if opt["dialect_module_scope"]:
            dialect_scope.update(self.tests_by_file.get(f"tests/dialects/test_{stem}.py", []))
        dialect_scope_plain = set(self.dialect_tests.get(stem, []))
        dialect_scope_plain.update(self.tests_by_file.get("tests/dialects/test_dialect.py", []))

        ast_class_const = (
            item_analysis is not None
            and not item_analysis.changed_functions
            and not item_analysis.module_level_changes
            and not item_analysis.ast_identical
        )

        # ---- core selection -------------------------------------------------
        if opt["serde_function_scope"] and path == "sqlglot/serde.py":
            selected.update(statement_local if opt["statement_scope"] else local)
        elif opt["class_const_scope"] and ast_class_const and is_dialect_family:
            selected.update(dialect_scope if dialect_scope else item["file"])
        elif opt["ast_statement_scope"] and not structural and path != "sqlglot/serde.py":
            selected.update(ast_statement_local or item["file"])
        elif structural or path == "sqlglot/serde.py":
            selected.update(item["file"])
        else:
            base = statement_local if opt["statement_scope"] else local
            selected.update(base or item["file"])

        # ---- importer closure ----------------------------------------------
        if lexical_structural:
            selected.update(self._importer_coverage(path))
        elif is_optimizer:
            if "sqlglot/planner.py" in self.reverse_imports.get(self._module_name(path), []):
                selected.update(self._importer_coverage("sqlglot/planner.py", max_depth=0))

        if opt["optimizer_suite"] and is_optimizer:
            selected.update(self.tests_by_file.get("tests/test_optimizer.py", []))

        if is_optimizer and structural:
            selected.update(self.optimizer_fixture_tests)

        selected.update(self.source_readers.get(path, []))

        if structural and is_dialect_family:
            selected.update(self.dialect_tests.get(stem, []))


def run_policy(options, tests, changesets, scheduler, answers):
    selector = PolicySelector(tests, BASELINE / "maps.json.z", SQLGLOT, options)
    lines = []
    rows = {}
    for commit_id in sorted(changesets):
        decision = selector.select_tests(changesets[commit_id])
        assignment = scheduler.schedule(decision.selected_test_numbers)
        lines.append(json.dumps({"commit": commit_id, "workers": assignment.workers}))
        rows[commit_id] = {
            "selected": len(decision.selected_test_numbers),
            "workers": assignment.worker_count,
            "max_load_ms": assignment.max_load,
            "cost_ms": assignment.total_score_contribution_ms,
        }
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    evaluation = SCORE.evaluate_run(payload, [t.__dict__ for t in tests], answers)
    return evaluation, rows


POLICIES = {
    "baseline": {},
    "statement": {"statement_scope": True},
    "class_const": {"class_const_scope": True},
    "serde_fn": {"serde_function_scope": True},
    "opt_suite": {"optimizer_suite": True},
    "stmt+class": {"statement_scope": True, "class_const_scope": True},
    "stmt+class+serde": {
        "statement_scope": True,
        "class_const_scope": True,
        "serde_function_scope": True,
    },
    "stmt+class+serde+opt": {
        "statement_scope": True,
        "class_const_scope": True,
        "serde_function_scope": True,
        "optimizer_suite": True,
    },
    "ast_stmt": {"ast_statement_scope": True},
    "ast_stmt+class": {"ast_statement_scope": True, "class_const_scope": True},
    "ast_stmt+serde": {"ast_statement_scope": True, "serde_function_scope": True},
    "ast+class+mod": {
        "ast_statement_scope": True,
        "class_const_scope": True,
        "dialect_module_scope": True,
    },
    "ast+class": {
        "ast_statement_scope": True,
        "class_const_scope": True,
    },
    "class+mod": {
        "class_const_scope": True,
        "dialect_module_scope": True,
    },
    "v21a": {"ast_statement_scope": True, "ifexp_statement_scope": True},
    "v21b": {
        "ast_statement_scope": True,
        "ifexp_statement_scope": True,
        "exact_line_scope": True,
    },
    "v21c": {
        "ast_statement_scope": True,
        "ifexp_statement_scope": True,
        "drop_source_readers_ast_identical": True,
    },
    "v21d": {
        "ast_statement_scope": True,
        "ifexp_statement_scope": True,
        "exact_line_scope": True,
        "drop_source_readers_ast_identical": True,
    },
}


def main() -> int:
    tests = load_tests()
    scheduler = WorkerScheduler(tests)
    patches = parse_all_patches(ROOT / "evaluation" / "sample" / "commits")
    changesets = build_all_changesets(patches)
    answers = json.loads(
        (ROOT / "evaluation" / "sample" / "answers.json").read_text("utf-8")
    )["commits"]

    names = sys.argv[1:] or list(POLICIES)
    baseline_rows = None
    for name in names:
        options = POLICIES[name]
        evaluation, rows = run_policy(options, tests, changesets, scheduler, answers)
        if not evaluation["ok"]:
            print(f"{name:24} REJECTED {evaluation}")
            continue
        total = evaluation["simulated_milliseconds"]
        print(
            f"{name:24} total={total / 1000:9.3f}s misses={len(evaluation['missed_commits'])} "
            f"{evaluation['missed_commits']}"
        )
        if baseline_rows is None:
            baseline_rows = rows
        else:
            for commit_id in sorted(rows):
                base = baseline_rows[commit_id]["cost_ms"]
                now = rows[commit_id]["cost_ms"]
                if base != now:
                    print(
                        f"    {commit_id}: {base / 1000:8.3f}s -> {now / 1000:8.3f}s "
                        f"({(now - base) / 1000:+8.3f}) sel={rows[commit_id]['selected']}"
                    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
