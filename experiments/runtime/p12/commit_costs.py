#!/usr/bin/env python3
"""Per-commit official cost breakdown for a Blast Radius output file.

Uses the exact formula from score.py:
    per commit: max(worker_load) + 2000ms * occupied_workers
    total:      sum(per commit) + 300000ms * missed_commits

Reads answers.json only for reporting the missed-commit list; it is never
consulted by the product's selection logic.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def duration_ms(seconds: float) -> int:
    return math.floor(seconds * 1000 + 0.5)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("data_dir", type=Path)
    parser.add_argument("answers", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--top", type=int, default=100)
    parser.add_argument("--json", type=Path)
    arguments = parser.parse_args()

    tests = json.loads((arguments.data_dir / "tests.json").read_text("utf-8"))["tests"]
    answers = json.loads(arguments.answers.read_text("utf-8"))["commits"]
    duration_by_number = {t["number"]: duration_ms(t["seconds"]) for t in tests}
    duration_by_test_id = {t["id"]: t["seconds"] for t in tests}
    file_by_test_id = {t["id"]: t.get("file", "?") for t in tests}

    rows = []
    total = 0
    missed = []
    for line in arguments.output.read_text("utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        commit = value["commit"]
        workers = [w for w in value["workers"] if w]
        loads = [sum(duration_by_number[n] for n in w) for w in workers]
        largest = max(loads) if loads else 0
        cost = largest + 2000 * len(workers)
        selected = [n for w in value["workers"] for n in w]
        failing = answers.get(commit, {}).get("failing", [])
        is_missed = any(n not in set(selected) for n in failing)
        total += cost
        rows.append(
            {
                "commit": commit,
                "cost_ms": cost,
                "largest_ms": largest,
                "workers": len(workers),
                "selected": len(selected),
                "failing": len(failing),
                "missed": is_missed,
                "files": sorted({file_by_test_id.get(t["id"], "?") for t in tests if t["number"] in set(selected)}),
            }
        )

    penalty = 300_000 * sum(1 for r in rows if r["missed"])
    rows.sort(key=lambda r: (-r["cost_ms"], r["commit"]))

    print(f"{'commit':8} {'cost_s':>9} {'maxload':>9} {'wk':>3} {'sel':>6} {'fail':>5}  files")
    for row in rows[: arguments.top]:
        flag = "  MISS" if row["missed"] else ""
        files = ",".join(Path(f).name for f in row["files"][:4])
        if len(row["files"]) > 4:
            files += f",+{len(row['files']) - 4}"
        print(
            f"{row['commit']:8} {row['cost_ms'] / 1000:9.3f} {row['largest_ms'] / 1000:9.3f} "
            f"{row['workers']:3} {row['selected']:6} {row['failing']:5}  {files}{flag}"
        )

    print()
    print(f"commits: {len(rows)}")
    print(f"runtime sum : {total / 1000:.3f} s")
    print(f"penalty     : {penalty / 1000:.3f} s")
    print(f"TOTAL       : {(total + penalty) / 1000:.3f} s")
    print(f"missed      : {sorted(r['commit'] for r in rows if r['missed'])}")

    if arguments.json:
        arguments.json.write_text(
            json.dumps({"rows": rows, "runtime_ms": total, "penalty_ms": penalty}, indent=2),
            "utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
