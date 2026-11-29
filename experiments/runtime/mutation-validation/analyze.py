#!/usr/bin/env python3
"""Recompute validation verdicts from raw artifacts using corrected subtest parsing."""

from __future__ import annotations

import json
import re
from pathlib import Path

ART = Path("/artifacts")
TESTS = json.loads((ART / "tests.json").read_text())["tests"]
ID_TO_NUMBER = {test["id"]: test["number"] for test in TESTS}
NUMBER_TO_ID = {test["number"]: test["id"] for test in TESTS}


def failing_numbers(log_path: Path) -> tuple[set[int], list[str]]:
    failing: set[int] = set()
    unknown: list[str] = []
    for line in log_path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = re.match(r"^(FAILED|ERROR)\s+(\S+)\s*-", line)
        if match:
            node_id = match.group(2)
        else:
            subtest = re.match(r"^SUBFAILED\[.*\]\s+(\S+)\s*$", line)
            node_id = subtest.group(1) if subtest else None
        if not node_id:
            continue
        if node_id in ID_TO_NUMBER:
            failing.add(ID_TO_NUMBER[node_id])
        else:
            unknown.append(node_id)
    return failing, sorted(set(unknown))


def selected_numbers(selection_path: Path, commit: str) -> set[int]:
    numbers: set[int] = set()
    for line in selection_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        if record["commit"] == commit:
            for worker in record["workers"]:
                numbers.update(worker)
    return numbers


def main() -> None:
    partial = json.loads((ART / "partial_results.json").read_text()) if (ART / "partial_results.json").exists() else []
    final = []
    for record in partial:
        mutation_id = record["id"]
        failing, unknown = failing_numbers(ART / "pytest" / f"{mutation_id}.log")
        selected = selected_numbers(ART / "selection" / f"{mutation_id}.jsonl", mutation_id)
        missed = sorted(failing - selected)
        final.append({
            "id": mutation_id,
            "category": record["category"],
            "status": record["status"],
            "driver_verdict": record.get("verdict"),
            "corrected_verdict": "PASS" if not missed else "MISS",
            "selected_count": len(selected),
            "real_failing_test_count": len(failing),
            "selected_failing_test_count": len(failing & selected),
            "missed_test_count": len(missed),
            "missed_test_ids": [NUMBER_TO_ID.get(number, str(number)) for number in missed],
            "uncatalogued_failing_node_ids": unknown,
            "pytest_summary": record.get("pytest_summary"),
            "pytest_wall_seconds": record.get("pytest_wall_seconds"),
        })
    (ART / "analysis.json").write_text(json.dumps(final, indent=2) + "\n", encoding="utf-8")
    for row in final:
        print(row["id"], row["corrected_verdict"], "failures", row["real_failing_test_count"], "misses", row["missed_test_count"])


if __name__ == "__main__":
    main()
