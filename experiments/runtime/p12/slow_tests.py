#!/usr/bin/env python3
"""Which selected tests actually drive each commit's simulated cost?

For every commit in an output file it reports the slowest selected tests, their
test file, and whether they are among that commit's known failing tests.

answers.json is used here only as local evaluation ground truth. Nothing in
this file is part of the submitted selection logic.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("data_dir", type=Path)
    parser.add_argument("answers", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--top", type=int, default=6)
    arguments = parser.parse_args()

    tests = json.loads((arguments.data_dir / "tests.json").read_text("utf-8"))["tests"]
    answers = json.loads(arguments.answers.read_text("utf-8"))["commits"]
    by_number = {t["number"]: t for t in tests}
    duration = {t["number"]: math.floor(t["seconds"] * 1000 + 0.5) for t in tests}

    grand = 0
    rows = []
    for line in arguments.output.read_text("utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        commit = value["commit"]
        workers = [w for w in value["workers"] if w]
        loads = [sum(duration[n] for n in w) for w in workers]
        max_load = max(loads) if loads else 0
        cost = max_load + 2000 * len(workers)
        selected = [n for w in value["workers"] for n in w]
        failing = set(answers.get(commit, {}).get("failing", []))
        slowest = sorted(selected, key=lambda n: (-duration[n], n))[: arguments.top]
        rows.append(
            {
                "commit": commit,
                "cost_ms": cost,
                "max_load_ms": max_load,
                "workers": len(workers),
                "selected": len(selected),
                "failing": len(failing),
                "slowest": [
                    {
                        "number": n,
                        "ms": duration[n],
                        "file": by_number[n].get("file", "?"),
                        "is_failing": n in failing,
                    }
                    for n in slowest
                ],
            }
        )
        grand += cost

    rows.sort(key=lambda r: (-r["cost_ms"], r["commit"]))
    print(f"{'commit':8} {'cost_s':>8} {'maxload':>8} {'wk':>3} {'sel':>6} {'fail':>5}  slowest selected tests (ms, file, FAIL?)")
    for row in rows:
        detail = " ".join(
            f"{s['ms']}:{Path(s['file']).name}{'*' if s['is_failing'] else ''}" for s in row["slowest"]
        )
        print(
            f"{row['commit']:8} {row['cost_ms'] / 1000:8.3f} {row['max_load_ms'] / 1000:8.3f} "
            f"{row['workers']:3} {row['selected']:6} {row['failing']:5}  {detail}"
        )
    print()
    print(f"runtime sum: {grand / 1000:.3f} s")
    print("* = failing test for that commit")

    slowest_catalog = sorted(tests, key=lambda t: -t["seconds"])[:12]
    print()
    print("slowest tests in the whole catalog:")
    for t in slowest_catalog:
        print(f"  {math.floor(t['seconds'] * 1000 + 0.5):>7} ms  {t['file']}  #{t['number']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
