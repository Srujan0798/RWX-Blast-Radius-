#!/usr/bin/env python3
"""Local per-commit selection analysis for the candidate (no Docker)."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path("/Users/srujansai/Desktop/RWX - Blast Radius")
SAMPLE = ROOT / "evaluation" / "sample"
SQLGLOT = Path("/tmp/sqlglot-clean")


def duration_ms(seconds: float) -> int:
    return math.floor(seconds * 1000 + 0.5)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True)
    args = parser.parse_args()
    src = Path(args.src).resolve()
    sys.path.insert(0, str(src.parent))

    from src.patch_parser import parse_all_patches
    from src.changeset import build_all_changesets
    from src.coverage_selector import CoverageSelector
    from src.worker_scheduler import WorkerScheduler
    from src.input_validator import TestMetadata

    tests_data = json.loads((SAMPLE / "tests.json").read_text())["tests"]
    answers = json.loads((SAMPLE / "answers.json").read_text())
    failing_by_commit = {c: set(answers["commits"][c]["failing"]) for c in answers["commits"]}
    durations = {t["number"]: duration_ms(t["seconds"]) for t in tests_data}
    tests = [
        TestMetadata(
            number=t["number"], id=t["id"], file=t["file"],
            seconds=t["seconds"], skipped=t.get("skipped", False),
        )
        for t in tests_data
    ]

    selector = CoverageSelector(tests, ROOT / "maps" / "maps.json.z", source_root=SQLGLOT)
    scheduler = WorkerScheduler(tests)
    changesets = build_all_changesets(parse_all_patches(SAMPLE / "commits"))

    total_base = 0.0
    total_misses = 0
    total_selected = 0
    per_commit = {}
    for cid in sorted(changesets):
        decision = selector.select_tests(changesets[cid])
        selected = set(decision.selected_test_numbers)
        workers = [w for w in scheduler.schedule(sorted(selected)).workers if w]
        base_ms = (
            max(sum(durations[t] for t in w) for w in workers) + 2000 * len(workers)
            if workers else 0
        )
        misses = failing_by_commit.get(cid, set()) - selected
        total_base += base_ms / 1000
        total_misses += len(misses)
        total_selected += len(selected)
        per_commit[cid] = (round(base_ms / 1000, 3), len(misses), len(selected), sorted(misses))

    print(f"BASE {total_base:.3f}s MISSES {total_misses} SELECTED {total_selected}")
    for cid in sorted(per_commit):
        base, misses, selected, missed = per_commit[cid]
        print(f"{cid} {base:.3f} {misses} {selected} {missed}")


if __name__ == "__main__":
    main()
