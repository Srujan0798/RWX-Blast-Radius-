#!/usr/bin/env python3
"""Deterministic source-mutation validation driver (runs inside rwx-mutval container)."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

SOURCE = Path("/app/sqlglot")
ARTIFACTS = Path("/artifacts")
DATA = Path("/data")
TESTS = json.loads((ARTIFACTS / "tests.json").read_text())["tests"]
ID_TO_NUMBER = {test["id"]: test["number"] for test in TESTS}
NUMBER_TO_ID = {test["number"]: test["id"] for test in TESTS}
SEED = 31337

MUTATIONS = [
    {"id": "M01", "category": "constant_change_dialect", "kind": "replace",
     "path": "sqlglot/dialects/postgres.py", "old": "    INDEX_OFFSET = 1", "new": "    INDEX_OFFSET = 0"},
    {"id": "M02", "category": "constant_change_serde", "kind": "replace",
     "path": "sqlglot/serde.py", "old": 'INDEX = "i"', "new": 'INDEX = "j"'},
    {"id": "M03", "category": "class_module_assignment", "kind": "replace",
     "path": "sqlglot/optimizer/scope.py", "old": "ROW_LEVEL_AGG_FUNCS = (exp.Count,)", "new": "ROW_LEVEL_AGG_FUNCS = ()"},
    {"id": "M04", "category": "function_body", "kind": "replace",
     "path": "sqlglot/serde.py", "old": "    i = 0", "new": "    i = 1"},
    {"id": "M05", "category": "condition_flip", "kind": "replace",
     "path": "sqlglot/optimizer/scope.py", "old": "        if not self._collected:", "new": "        if self._collected:"},
    {"id": "M06", "category": "import_change", "kind": "replace",
     "path": "sqlglot/optimizer/scope.py", "old": "from sqlglot import exp\n", "new": "# from sqlglot import exp\n"},
    {"id": "M07", "category": "fixture_change", "kind": "append",
     "path": "tests/fixtures/optimizer/optimizer.sql", "text": "\nSELECT * FROM mutation_nonexistent_table_xyz\n"},
    {"id": "M08", "category": "comment_only_ast_noop", "kind": "append",
     "path": "sqlglot/serde.py", "text": "\n# mutation: comment only, AST unchanged\n"},
    {"id": "M09", "category": "no_op_whitespace", "kind": "append",
     "path": "sqlglot/dialects/postgres.py", "text": "\n"},
    {"id": "M10", "category": "malformed_unknown_source", "kind": "newfile",
     "path": "sqlglot/zz_mutation_unknown.py", "text": "def broken(:\n"},
    {"id": "M11", "category": "test_file_assertion", "kind": "replace",
     "path": "tests/test_optimizer.py",
     "old": 'optimizer.optimize("x = 1 + 1", identify=False).sql(), "x = 2"',
     "new": 'optimizer.optimize("x = 1 + 1", identify=False).sql(), "x = 3"'},
    {"id": "M12", "category": "test_id_rename", "kind": "replace",
     "path": "tests/test_optimizer.py", "old": "    def test_tpch(self):", "new": "    def test_tpch_renamed(self):"},
    {"id": "M13", "category": "load_bearing_serde_condition", "kind": "replace",
     "path": "sqlglot/serde.py", "old": "            if node.comments:\n", "new": "            if not node.comments:\n"},
    {"id": "M14", "category": "load_bearing_optimizer_rule_body", "kind": "replace",
     "path": "sqlglot/optimizer/eliminate_joins.py",
     "old": "                and not join.args.get(\"on\")", "new": "                or not join.args.get(\"on\")"},
    {"id": "M15", "category": "load_bearing_dialect_marker", "kind": "replace",
     "path": "sqlglot/dialects/postgres.py",
     "old": "    TIME_FORMAT = \"'YYYY-MM-DD HH24:MI:SS'\"", "new": "    TIME_FORMAT = \"'YYYY-MM-DD HH24:MI:SS.FF'\""},
]


def command(args: list[str], **kwargs: object) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True, **kwargs)


def reset_checkout() -> None:
    command(["git", "-C", str(SOURCE), "checkout", "--", "."])
    command(["git", "-C", str(SOURCE), "clean", "-fd", "-q"])


def apply_mutation(mutation: dict) -> str:
    path = SOURCE / mutation["path"]
    if mutation["kind"] == "newfile":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(mutation["text"], encoding="utf-8")
        command(["git", "-C", str(SOURCE), "add", "-N", mutation["path"]])
        return mutation["path"]
    original = path.read_text(encoding="utf-8")
    if mutation["kind"] == "replace":
        if original.count(mutation["old"]) != 1:
            raise ValueError(f"anchor not unique: {mutation['id']}")
        path.write_text(original.replace(mutation["old"], mutation["new"]), encoding="utf-8")
    elif mutation["kind"] == "append":
        path.write_text(original + mutation["text"], encoding="utf-8")
    else:
        raise ValueError(f"unknown kind: {mutation['kind']}")
    return mutation["path"]


def parse_selection(path: Path, commit: str) -> set[int]:
    numbers: set[int] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        if record["commit"] == commit:
            for worker in record["workers"]:
                numbers.update(worker)
    return numbers


def parse_pytest_failures(log: Path) -> tuple[set[int], list[str], dict]:
    text = log.read_text(encoding="utf-8", errors="replace")
    failing: set[int] = set()
    unknown: list[str] = []
    for line in text.splitlines():
        match = re.match(r"^(FAILED|ERROR)\s+(\S+)\s*-", line)
        if match:
            node_id = match.group(2)
        else:
            subtest = re.match(r"^SUBFAILED\[[^\]]*\]\s+(\S+)", line)
            node_id = subtest.group(1) if subtest else None
        if not node_id:
            continue
        if node_id in ID_TO_NUMBER:
            failing.add(ID_TO_NUMBER[node_id])
        else:
            unknown.append(node_id)
    summary = {
        "failed_line": next((line for line in reversed(text.splitlines()) if " failed" in line or " passed" in line), None),
        "collection_error": "ERROR collecting" in text or "error" in text.lower() and "collected" not in text.lower(),
    }
    return failing, sorted(set(unknown)), summary


def validate(mutation: dict) -> dict:
    mutation_id = mutation["id"]
    reset_checkout()
    started = time.monotonic()
    try:
        changed = apply_mutation(mutation)
    except ValueError as exc:
        return {"id": mutation_id, "category": mutation["category"], "status": "INVALID_ANCHOR", "detail": str(exc)}

    patch_path = ARTIFACTS / "patches" / f"{mutation_id}.patch"
    patch_path.parent.mkdir(parents=True, exist_ok=True)
    diff = command(["git", "-C", str(SOURCE), "diff", "--no-ext-diff"])
    patch_path.write_text(diff.stdout, encoding="utf-8")

    shutil.rmtree(DATA / "commits", ignore_errors=True)
    (DATA / "commits").mkdir(parents=True, exist_ok=True)
    shutil.copy(patch_path, DATA / "commits" / f"{mutation_id}.patch")
    shutil.copy(ARTIFACTS / "tests.json", DATA / "tests.json")

    env = dict(os.environ, PYTHONHASHSEED=str(SEED))
    selection = command([sys.executable, "-m", "src.main"], cwd="/app", env=env)
    selection_path = ARTIFACTS / "selection" / f"{mutation_id}.jsonl"
    selection_path.parent.mkdir(parents=True, exist_ok=True)
    selection_path.write_text(selection.stdout, encoding="utf-8")
    selected = parse_selection(selection_path, mutation_id) if selection.returncode == 0 else set()

    pytest_log = ARTIFACTS / "pytest" / f"{mutation_id}.log"
    pytest_log.parent.mkdir(parents=True, exist_ok=True)
    pytest_env = dict(os.environ, SKIP_INTEGRATION="0", PYTHONHASHSEED=str(SEED))
    started_pytest = time.monotonic()
    pytest_run = command(
        [sys.executable, "-m", "pytest", "-q", "--tb=no", "-rf", "-p", "no:cacheprovider"],
        cwd=str(SOURCE), env=pytest_env,
    )
    pytest_wall = round(time.monotonic() - started_pytest, 2)
    pytest_log.write_text(pytest_run.stdout + "\n--- STDERR ---\n" + pytest_run.stderr, encoding="utf-8")
    failing, unknown, summary = parse_pytest_failures(pytest_log)

    missed = sorted(failing - selected)
    result = {
        "id": mutation_id,
        "category": mutation["category"],
        "changed_path": changed,
        "status": "EXECUTED",
        "patch_bytes": len(diff.stdout.encode()),
        "selector_returncode": selection.returncode,
        "selected_count": len(selected),
        "pytest_returncode": pytest_run.returncode,
        "pytest_wall_seconds": pytest_wall,
        "pytest_summary": summary["failed_line"],
        "real_failing_count": len(failing),
        "uncatalogued_failing_count": len(unknown),
        "unknown_failing_node_ids": unknown[:20],
        "selected_failing_count": len(failing & selected),
        "missed_count": len(missed),
        "missed_test_ids": [NUMBER_TO_ID.get(number, str(number)) for number in missed[:30]],
        "missed_numbers": missed[:30],
        "verdict": "PASS" if not missed else "MISS",
    }
    return result


def main() -> int:
    only = set(sys.argv[1:])
    results = []
    for mutation in MUTATIONS:
        if only and mutation["id"] not in only:
            continue
        print(f"running {mutation['id']} {mutation['category']}", flush=True)
        result = validate(mutation)
        results.append(result)
        print(f"  {result['status']} {result.get('verdict', '')} "
              f"failures={result.get('real_failing_count', '?')} misses={result.get('missed_count', '?')}", flush=True)
        (ARTIFACTS / "partial_results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    reset_checkout()
    (ARTIFACTS / "summary.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
