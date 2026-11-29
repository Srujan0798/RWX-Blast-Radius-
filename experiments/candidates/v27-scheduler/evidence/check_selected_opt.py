"""Check whether baseline LPT is cost-optimal on the pre-fill SELECTED sets (v26).

For each commit and each k, compare baseline LPT cost to the theoretical lower bound
max(ceil(selected_sum/k), max_single_duration) + 2000*k. If any k beats the chosen
baseline cost, a better partition of the selected set could lower simulated seconds.
"""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

CAND = Path(__file__).resolve().parents[1]
SAMPLE = CAND / "evaluation" / "sample"
SOURCE_ROOT = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
sys.path.insert(0, str(CAND))


def main():
    for name in list(sys.modules):
        if name == "src" or name.startswith("src."):
            del sys.modules[name]
    cov = importlib.import_module("src.coverage_selector")
    sched = importlib.import_module("src.worker_scheduler")
    pp = importlib.import_module("src.patch_parser")
    cs = importlib.import_module("src.changeset")
    iv = importlib.import_module("src.input_validator")

    raw = json.loads((SAMPLE / "tests.json").read_text())["tests"]
    dur = {t["number"]: round(t["seconds"] * 1000) for t in raw}
    tests = [iv.TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"]) for t in raw]
    patches = pp.parse_all_patches(SAMPLE / "commits")
    changesets = cs.build_all_changesets(patches)
    selector = cov.CoverageSelector(tests, CAND / "maps" / "maps.json.z", SOURCE_ROOT)
    scheduler = sched.WorkerScheduler(tests)

    print(f"{'commit':8} {'sel':>5} {'base_k':>6} {'base_cost':>9} {'optLBcost':>9} {'delta':>7}  detail")
    any_gain = False
    for cid in sorted(changesets):
        dec = selector.select_tests(changesets[cid])
        sel = list(dec.selected_test_numbers)
        if not sel:
            continue
        base = scheduler.schedule(sel)
        base_cost = base.max_load + 2000 * base.worker_count
        S = sum(dur[t] for t in sel)
        big = max(dur[t] for t in sel)
        bestcost = None
        bestk = None
        for k in range(1, min(8, len(sel)) + 1):
            lb = max((S + k - 1) // k, big)
            cost = lb + 2000 * k
            if bestcost is None or cost < bestcost:
                bestcost, bestk = cost, k
        delta = base_cost - bestcost
        if delta > 0:
            any_gain = True
        print(f"{cid:8} {len(sel):5d} {base.worker_count:6d} {base_cost:9d} {bestcost:9d} {delta:7d}  optk={bestk} S={S} big={big} baseload={base.max_load}")
    print("\nANY_GAIN_POSSIBLE =", any_gain)


if __name__ == "__main__":
    main()
