"""E-P7-1: score-relevant structure of the sample tests.json (no answers, no patches).

Measures, from recorded durations only:
  * duration concentration (heavy tests, near-free tests);
  * selection-unit granularity: cost of selecting a whole test FILE vs a single test ID,
    each packed optimally-enough with LPT over k = 1..8 (cost = max load + 2 s * k);
  * worker-count break-even thresholds.
Usage: python3 e_p7_1_inventory_structure.py /tmp/br/kit/sample/tests.json > ../evidence/E-P7-1_inventory_structure.json
Read-only. Deterministic. stdlib only.
"""
import json, sys, heapq, statistics
from collections import defaultdict

K = 2000  # ms per non-empty worker


def lpt(durs, k):
    loads = [0] * k
    heapq.heapify(loads)
    for d in sorted(durs, reverse=True):
        heapq.heappush(loads, heapq.heappop(loads) + d)
    return max(loads)


def best_cost(durs):
    """min over k of LPT max-load + K*k; returns (cost_ms, k). Empty -> (0, 0)."""
    if not durs:
        return 0, 0
    best = None
    for k in range(1, min(8, len(durs)) + 1):
        c = lpt(durs, k) + K * k
        if best is None or c < best[0]:
            best = (c, k)
    return best


def main(path):
    d = json.load(open(path))
    tests = d["tests"]
    ms = {t["number"]: round(t["seconds"] * 1000) for t in tests}
    by_file = defaultdict(list)
    for t in tests:
        by_file[t["file"]].append(ms[t["number"]])
    total = sum(ms.values())
    srt = sorted(ms.values(), reverse=True)
    heavy = sorted(tests, key=lambda t: -t["seconds"])[:8]

    files = []
    for f, ds in by_file.items():
        c, k = best_cost(ds)
        files.append({
            "file": f, "tests": len(ds), "sum_s": sum(ds) / 1000, "max_test_s": max(ds) / 1000,
            "median_test_s": statistics.median(ds) / 1000,
            "whole_file_best_cost_s": c / 1000, "whole_file_best_k": k,
            "single_median_test_cost_s": (statistics.median(ds) + K) / 1000,
        })
    files.sort(key=lambda r: -r["sum_s"])
    out = {
        "source": path,
        "tests": len(tests), "skipped": len(d.get("skipped", [])), "test_files": len(by_file),
        "total_s": total / 1000,
        "share_of_total_top1": srt[0] / total, "share_top2": sum(srt[:2]) / total,
        "share_top5": sum(srt[:5]) / total, "share_top10": sum(srt[:10]) / total,
        "count_0ms": sum(v == 0 for v in ms.values()),
        "count_le_5ms": sum(v <= 5 for v in ms.values()),
        "count_le_50ms": sum(v <= 50 for v in ms.values()),
        "count_ge_1s": sum(v >= 1000 for v in ms.values()),
        "sum_of_tests_le_50ms_s": sum(v for v in ms.values() if v <= 50) / 1000,
        "heaviest": [{"number": t["number"], "id": t["id"], "seconds": t["seconds"]} for t in heavy],
        "run_all_best": dict(zip(("cost_s", "k"), (lambda c: (c[0] / 1000, c[1]))(best_cost(list(ms.values()))))),
        "files_by_total_seconds": files,
        "worker_break_even": {
            "note": "with perfect balance, k -> k+1 lowers max load from T/k to T/(k+1); pays iff T/(k(k+1)) > 2 s, i.e. T > 2k(k+1) s",
            "T_threshold_s_for_k_to_k_plus_1": {str(k): 2 * k * (k + 1) for k in range(1, 8)},
        },
    }
    out["run_all_except_n_heaviest"] = exclusion_profile(path)
    json.dump(out, sys.stdout, indent=1)



def exclusion_profile(path):
    """Cost of 'run everything except the n heaviest tests' for n = 0..12 (best k)."""
    d = json.load(open(path))
    ms = sorted((round(t["seconds"] * 1000) for t in d["tests"]), reverse=True)
    rows = []
    for n in range(0, 13):
        c, k = best_cost(ms[n:])
        rows.append({"excluded_heaviest_n": n, "cost_s": c / 1000, "k": k, "max_remaining_test_s": ms[n] / 1000})
    return rows


if __name__ == "__main__":
    main(sys.argv[1])
