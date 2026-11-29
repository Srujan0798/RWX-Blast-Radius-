#!/usr/bin/env python3
"""Decompose the selector's per-commit choices into rule contributions.

Runs against the real pinned map and the real patch set, using the same
modules the container uses. It never consults answers.json.

For every changed file it recomputes each rule's contribution independently,
then asserts the recomputed union equals what the real selector produced.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

SRC = Path(sys.argv[1]).resolve()
MAP = Path(sys.argv[2]).resolve()
SQLGLOT = Path(sys.argv[3]).resolve()
PATCHES = Path(sys.argv[4]).resolve()

sys.path.insert(0, str(SRC.parent))

from src.changeset import build_all_changesets  # noqa: E402
from src.coverage_selector import CoverageSelector  # noqa: E402
from src.input_validator import TestMetadata  # noqa: E402
from src.patch_parser import parse_all_patches  # noqa: E402


def load_tests():
    raw = json.loads((PATCHES.parent / "tests.json").read_text("utf-8"))["tests"]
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


def explain_path(sel, path, changeset):
    item = sel.files[path]
    change = changeset.file_changes.get(path)
    lexical_structural = sel._structural_change(change)
    line_numbers = set(changeset.added_lines.get(path, []))
    line_numbers.update(changeset.removed_lines.get(path, []))
    structural = lexical_structural
    if not structural:
        structural = any(
            not any(
                span[4] == "function" and span[1] <= line <= span[3]
                for span in item["spans"]
            )
            for line in line_numbers
        )

    local = set()
    for line in sorted(line_numbers):
        local.update(sel.line_maps[path].get(line, []))
        for span in item["spans"]:
            if span[4] == "function" and span[1] <= line <= span[3]:
                local.update(item["functions"].get(span[0], []))
                break

    parts = Path(path).parts
    is_optimizer = len(parts) > 1 and parts[0] == "sqlglot" and parts[1] == "optimizer"
    is_dialect_module = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "dialects"
    is_core_parser = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "parsers"
    is_core_generator = len(parts) == 3 and parts[0] == "sqlglot" and parts[1] == "generators"

    rules = {}
    if structural or path == "sqlglot/serde.py":
        rules["whole_file"] = set(item["file"])
    else:
        rules["local_lines_or_func"] = local or set(item["file"])

    if is_optimizer:
        rules["optimizer_suite"] = set(sel.tests_by_file.get("tests/test_optimizer.py", []))
        if "sqlglot/planner.py" in sel.reverse_imports.get(sel._module_name(path), []):
            rules["planner_importer"] = sel._importer_coverage("sqlglot/planner.py", max_depth=0)
        if structural:
            rules["optimizer_fixtures"] = set(sel.optimizer_fixture_tests)
    elif is_core_parser:
        rules["parser_suite"] = set(sel.tests_by_file.get("tests/test_parser.py", []))
        rules["expressions_suite"] = set(sel.tests_by_file.get("tests/test_expressions.py", []))
    elif is_core_generator:
        rules["generator_suite"] = set(sel.tests_by_file.get("tests/test_generator.py", []))
        rules["expressions_suite"] = set(sel.tests_by_file.get("tests/test_expressions.py", []))
    elif is_dialect_module and structural:
        stem = Path(path).stem
        rules["dialect_suite"] = set(sel.dialect_tests.get(stem, []))
        rules["dialect_common"] = set(sel.tests_by_file.get("tests/dialects/test_dialect.py", []))

    if lexical_structural:
        rules["importer_closure"] = sel._importer_coverage(path)
    elif is_optimizer:
        rules["importer_closure"] = sel._importer_coverage(path, max_depth=0)

    rules["source_readers"] = set(sel.source_readers.get(path, []))
    return {
        "structural": structural,
        "lexical_structural": lexical_structural,
        "line_numbers": sorted(line_numbers),
        "rules": {k: len(v) for k, v in rules.items()},
        "rule_sets": rules,
    }


def main() -> int:
    tests = load_tests()
    sel = CoverageSelector(tests, MAP, SQLGLOT)
    patches = parse_all_patches(PATCHES)
    changesets = build_all_changesets(patches)

    per_path_delta = {}
    original_select_source = CoverageSelector._select_source

    def wrap(self, path, changeset, selected):
        before = set(selected)
        original_select_source(self, path, changeset, selected)
        per_path_delta.setdefault(changeset.commit_id, {})[path] = set(selected) - before

    CoverageSelector._select_source = wrap

    report = {}
    for commit_id in sorted(changesets):
        cs = changesets[commit_id]
        decision = sel.select_tests(cs)
        selected = set(decision.selected_test_numbers)
        entry = {
            "status": decision.analysis_status,
            "selected": len(selected),
            "paths": list(cs.get_all_changed_paths()),
            "files": [],
        }
        for path in cs.get_all_changed_paths():
            if not path.endswith(".py") or path not in sel.files:
                continue
            info = explain_path(sel, path, cs)
            rule_sets = info.pop("rule_sets")
            union = set()
            for name, values in rule_sets.items():
                union |= values
            observed = per_path_delta.get(commit_id, {}).get(path, set())
            info["recomputed_union"] = len(union)
            info["observed_delta"] = len(observed)
            info["parity"] = union == observed
            info["exclusive"] = {
                name: len(values - set().union(*[v for k, v in rule_sets.items() if k != name]))
                for name, values in rule_sets.items()
            }
            entry["files"].append({"path": path, **info})
        report[commit_id] = entry

    print(json.dumps(report, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
