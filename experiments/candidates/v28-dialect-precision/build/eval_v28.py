"""Evaluate v28 AST-dialect narrowing hypotheses (read-only on root/pinned source).

For each mode, sets CoverageSelector.NARROW_MODE, then computes:
  - local sample simulated seconds (v26 scorer),
  - M01 + A7C1/C2/C3 required failing-test selection,
  - per-commit cost for the two expensive dialect commits.

Usage:
  python3 build/eval_v28.py [--json /tmp/v28-eval.json]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAND = HERE.parent
ROOT = CAND.parent.parent.parent
SOURCE = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")

sys.path.insert(0, str(CAND))
for _name in list(sys.modules):
    if _name == "src" or _name.startswith("src."):
        del sys.modules[_name]

from src.coverage_selector import CoverageSelector
from src.input_validator import TestMetadata
from src.patch_parser import parse_all_patches
from src.changeset import build_all_changesets
from src.worker_scheduler import WorkerScheduler

DOCS = json.loads((ROOT / "tests.json").read_text())["tests"]
TESTS = [
    TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"])
    for t in DOCS
]
DURATION = {t["number"]: round(t["seconds"] * 1000) for t in DOCS}
BY_NUMBER = {t.number: t for t in TESTS}

MODES = ("H0", "HA", "HB", "HC", "HD", "HE", "HF", "HG")
BASELINE = 127.763

MUT_REQUIRED = {
    "M01": {563, 617},
    "A7C1": {91},
    "A7C2": {563, 1601},
    "A7C3": {476},
}
PATCHES = {
    "M01": ROOT / "experiments/agents/agent7/artifacts/patches/M01.patch",
    "A7C1": ROOT / "experiments/agents/a7-h4/own_patches/A7C1.patch",
    "A7C2": ROOT / "experiments/agents/a7-h4/own_patches/A7C2.patch",
    "A7C3": ROOT / "experiments/agents/a7-h4/own_patches/A7C3.patch",
}


def make_selector(mode: str) -> CoverageSelector:
    CoverageSelector.NARROW_MODE = mode
    return CoverageSelector(TESTS, CAND / "maps" / "maps.json.z", SOURCE)


def local_score(mode: str):
    selector = make_selector(mode)
    scheduler = WorkerScheduler(TESTS)
    cs = build_all_changesets(parse_all_patches(ROOT / "evaluation" / "sample" / "commits"))
    total = 0
    per_commit = {}
    for cid in sorted(cs):
        decision = selector.select_tests(cs[cid])
        assignment = scheduler.schedule(decision.selected_test_numbers)
        workers = [w for w in assignment.workers if w]
        loads = [sum(DURATION[n] for n in w) for w in workers]
        cost = (max(loads) if loads else 0) + 2000 * len(workers)
        total += cost
        per_commit[cid] = (round(cost / 1000, 3), sum(len(w) for w in workers))
    return total / 1000, per_commit


def mutation_checks(mode: str):
    selector = make_selector(mode)
    results = {}
    patch_dir = Path("/tmp/v28-mutation-patches")
    patch_dir.mkdir(parents=True, exist_ok=True)
    for name, path in PATCHES.items():
        (patch_dir / f"{name}.patch").write_bytes(path.read_bytes())
    cs = build_all_changesets(parse_all_patches(patch_dir))
    for name in PATCHES:
        decision = selector.select_tests(cs[name])
        selected = set(decision.selected_test_numbers)
        required = MUT_REQUIRED[name]
        missing = sorted(required - selected)
        results[name] = {
            "required": sorted(required),
            "selected_count": len(selected),
            "missing": missing,
            "ok": not missing,
        }
    return results


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="/tmp/v28-eval.json")
    args = ap.parse_args()
    report = {}
    for mode in MODES:
        score, per_commit = local_score(mode)
        muts = mutation_checks(mode)
        ok = all(m["ok"] for m in muts.values())
        improved = score < BASELINE - 1e-9
        report[mode] = {
            "score_seconds": round(score, 3),
            "savings_vs_v26": round(BASELINE - score, 3),
            "mutations": muts,
            "all_mutations_ok": ok,
            "verdict": "PASS" if ok and improved else "REJECT",
            "dialect_commits": {k: per_commit[k] for k in ("4d63", "535z", "6ze8", "gbav")},
        }
        print(
            f"{mode:4s} score={score:8.3f}s savings={BASELINE - score:7.3f}s "
            f"muts_ok={ok} verdict={report[mode]['verdict']} "
            f"4d63={per_commit['4d63']} 535z={per_commit['535z']}"
        )
        for name, m in muts.items():
            print(f"    {name:5} sel={m['selected_count']:4} missing={m['missing']}")
    Path(args.json).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("json:", args.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
