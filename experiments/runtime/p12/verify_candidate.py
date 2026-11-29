#!/usr/bin/env python3
"""Verify an isolated candidate against the official scorer, offline.

Runs the candidate's own CoverageSelector (not a policy shim) end to end:
selection -> official WorkerScheduler -> score.py evaluate_run.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CANDIDATE = Path(sys.argv[1]).resolve()
SQLGLOT = Path(
    "/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/p12img/sqlglot"
)

sys.path.insert(0, str(CANDIDATE))

from src.changeset import build_all_changesets  # noqa: E402
from src.coverage_selector import CoverageSelector  # noqa: E402
from src.input_validator import TestMetadata  # noqa: E402
from src.patch_parser import parse_all_patches  # noqa: E402
from src.worker_scheduler import WorkerScheduler  # noqa: E402


def _load_score_module():
    spec = importlib.util.spec_from_file_location("official_score", ROOT / "score.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    score = _load_score_module()
    raw = json.loads((ROOT / "evaluation" / "sample" / "tests.json").read_text("utf-8"))["tests"]
    tests = [
        TestMetadata(
            number=t["number"],
            id=t["id"],
            file=t["file"],
            seconds=t["seconds"],
            skipped=t.get("skipped", False),
        )
        for t in raw
    ]
    answers = json.loads(
        (ROOT / "evaluation" / "sample" / "answers.json").read_text("utf-8")
    )["commits"]

    selector = CoverageSelector(
        tests, CANDIDATE / "maps" / "maps.json.z", SQLGLOT
    )
    scheduler = WorkerScheduler(tests)
    patches = parse_all_patches(ROOT / "evaluation" / "sample" / "commits")
    changesets = build_all_changesets(patches)

    lines = []
    per_commit = {}
    for commit_id in sorted(changesets):
        decision = selector.select_tests(changesets[commit_id])
        assignment = scheduler.schedule(decision.selected_test_numbers)
        lines.append(json.dumps({"commit": commit_id, "workers": assignment.workers}))
        per_commit[commit_id] = (
            len(decision.selected_test_numbers),
            assignment.total_score_contribution_ms / 1000.0,
        )
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    evaluation = score.evaluate_run(payload, raw, answers)
    if not evaluation["ok"]:
        print("REJECTED:", evaluation)
        return 1
    print(
        f"candidate={CANDIDATE.name} total={evaluation['simulated_milliseconds'] / 1000:.3f}s "
        f"misses={len(evaluation['missed_commits'])} {evaluation['missed_commits']}"
    )
    out = CANDIDATE / "offline_output.jsonl"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for cid in sorted(per_commit):
        sel, cost = per_commit[cid]
        print(f"  {cid}: sel={sel:4} cost={cost:8.3f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
