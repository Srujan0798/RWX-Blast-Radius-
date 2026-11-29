"""Exploratory analysis: per-commit duration structure and partition bounds.

Loads the v26 selector+scheduler, computes the final assigned multiset per commit
(selected + free-fill), and reports lower bounds vs baseline max_load.
"""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

CAND = Path(__file__).resolve().parents[1]
SAMPLE = CAND / "evaluation" / "sample"
SOURCE_ROOT = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")


def load_modules(src_root: Path):
    for name in list(sys.modules):
        if name == "src" or name.startswith("src."):
            del sys.modules[name]
    sys.path.insert(0, str(src_root))
    cov = importlib.import_module("src.coverage_selector")
    sched = importlib.import_module("src.worker_scheduler")
    pp = importlib.import_module("src.patch_parser")
    cs = importlib.import_module("src.changeset")
    iv = importlib.import_module("src.input_validator")
    return cov, sched, pp, cs, iv


def main():
    cov, sched, pp, cs, iv = load_modules(CAND)
    raw = json.loads((SAMPLE / "tests.json").read_text())["tests"]
    dur = {t["number"]: round(t["seconds"] * 1000) for t in raw}
    tests = [iv.TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"]) for t in raw]
    patches = pp.parse_all_patches(SAMPLE / "commits")
    changesets = cs.build_all_changesets(patches)
    selector = cov.CoverageSelector(tests, CAND / "maps" / "maps.json.z", SOURCE_ROOT)
    scheduler = sched.WorkerScheduler(tests)

    print(f"{'commit':8} {'sel':>5} {'final':>5} {'k':>2} {'M0':>7} {'Tsum':>7} {'LB':>7} {'big1':>7} {'gap':>6}")
    gaps = []
    for cid in sorted(changesets):
        dec = selector.select_tests(changesets[cid])
        asg = scheduler.schedule(dec.selected_test_numbers)
        if not asg.workers:
            continue
        final = [n for w in asg.workers for n in w]
        loads = [sum(dur[n] for n in w) for w in asg.workers]
        M0 = max(loads)
        k = len(loads)
        Tsum = sum(dur[n] for n in final)
        LB = max((Tsum + k - 1) // k, max(dur[n] for n in final))
        big1 = max(dur[n] for n in final)
        gap = M0 - LB
        gaps.append((cid, gap, M0, LB, k, len(final)))
        print(f"{cid:8} {len(dec.selected_test_numbers):5d} {len(final):5d} {k:2d} {M0:7d} {Tsum:7d} {LB:7d} {big1:7d} {gap:6d}")

    print("\n=== top gaps (M0-LB) ===")
    for cid, gap, M0, LB, k, nf in sorted(gaps, key=lambda x: -x[1])[:15]:
        print(f"{cid:8} gap={gap:6d}ms M0={M0} LB={LB} k={k} final={nf}")


if __name__ == "__main__":
    main()
