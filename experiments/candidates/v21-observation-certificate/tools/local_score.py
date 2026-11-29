"""Local per-commit scorer for the sample, used to target and verify changes.

It mirrors score.py's cost model exactly (max worker load + 2000 ms per worker,
300000 ms per missed failing commit) but runs the selector in-process so the
per-commit breakdown is visible. answers.json is read only to count misses
after the selection has already been made; it never reaches selection logic.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


WORKER_COST_MILLISECONDS = 2_000
MISS_PENALTY_MILLISECONDS = 300_000
MAXIMUM_WORKERS = 8


def duration_ms(seconds: float) -> int:
    import math

    return math.floor(seconds * 1000 + 0.5)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--sample", type=Path, required=True)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--map", type=Path, default=None)
    parser.add_argument("--json-out", type=Path, default=None)
    parser.add_argument("--quiet", action="store_true")
    options = parser.parse_args()

    root = options.root.resolve()
    sys.path.insert(0, str(root))

    from src.input_validator import TestMetadata
    from src.patch_parser import parse_all_patches
    from src.changeset import build_all_changesets
    from src.coverage_selector import CoverageSelector
    from src.worker_scheduler import WorkerScheduler

    sample = options.sample.resolve()
    tests_document = json.loads((sample / "tests.json").read_text())
    tests = [
        TestMetadata(
            number=item["number"],
            id=item["id"],
            file=item["file"],
            seconds=item["seconds"],
            skipped=item.get("skipped", False),
        )
        for item in tests_document["tests"]
    ]
    duration_by_number = {test.number: duration_ms(test.seconds) for test in tests}

    patches = parse_all_patches(sample / "commits")
    changesets = build_all_changesets(patches)

    map_path = options.map or (root / "maps" / "maps.json.z")
    selector = CoverageSelector(tests, map_path=map_path, source_root=options.source_root)
    scheduler = WorkerScheduler(tests)

    answers_path = sample / "answers.json"
    answers = json.loads(answers_path.read_text())["commits"] if answers_path.exists() else {}

    rows = []
    total = 0
    missed_commits = []
    for commit_id in sorted(changesets):
        decision = selector.select_tests(changesets[commit_id])
        assignment = scheduler.schedule(decision.selected_test_numbers)
        workers = [worker for worker in assignment.workers if worker]
        if workers:
            largest_load = max(
                sum(duration_by_number[number] for number in worker) for worker in workers
            )
            cost = largest_load + WORKER_COST_MILLISECONDS * len(workers)
        else:
            cost = 0
        selected = {number for worker in assignment.workers for number in worker}
        failing = set(answers.get(commit_id, {}).get("failing", []))
        missed = sorted(failing - selected)
        if missed:
            missed_commits.append(commit_id)
        total += cost
        rows.append(
            {
                "commit": commit_id,
                "selected": len(selected),
                "workers": len(workers),
                "cost_ms": cost,
                "missed": missed,
                "analysis_status": getattr(decision, "analysis_status", ""),
                "uncertainty": getattr(decision, "uncertainty_level", ""),
            }
        )

    penalty = MISS_PENALTY_MILLISECONDS * len(missed_commits)
    summary = {
        "total_ms": total + penalty,
        "total_s": round((total + penalty) / 1000, 3),
        "base_ms": total,
        "missed_commits": missed_commits,
        "rows": rows,
    }
    if not options.quiet:
        for row in rows:
            print(
                f"{row['commit']:>6} {row['selected']:>5} tests {row['workers']:>2} workers "
                f"{row['cost_ms'] / 1000:>9.3f} s  {row['analysis_status']:<28} "
                f"{'MISS ' + str(row['missed']) if row['missed'] else ''}"
            )
        print(f"total {summary['total_s']} s (base {total / 1000:.3f} s, misses {missed_commits})")
    if options.json_out:
        options.json_out.write_text(json.dumps(summary, indent=2))
    return 1 if missed_commits else 0


if __name__ == "__main__":
    raise SystemExit(main())
