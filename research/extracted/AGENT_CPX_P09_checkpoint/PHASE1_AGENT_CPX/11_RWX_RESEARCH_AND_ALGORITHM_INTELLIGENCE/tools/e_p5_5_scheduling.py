"""E-P5-5 worker-count / makespan math on the PUBLIC sample durations (research probe, NOT product code).
Reads tests.json read-only (keys: tests[{id,file,seconds}], skipped); executes no kit code.
Cost model taken from the official scoring text summarised in P02 (08/...):
   cost(k) = max_worker_load(k) + 2.0 s * (#non-empty workers), 1 <= k <= 8   [misses/CPU ignored here]
For a selected set S (durations p_i, total T, longest p_max):
   lower bound LB(k) = max(p_max, T/k, p_(k) + p_(k+1)) + 2k   (p_(j) = j-th largest; standard P||Cmax bounds)
   LPT(k): Graham 1969 longest-processing-time list schedule, <= (4/3 - 1/(3k)) * OPT.
Shows that k = 8 is not always optimal and that the optimal k depends on S.
Per 08/02_SCORING_MATHEMATICS.md the scorer uses the RECORDED durations d_t = round(1000*s_t) ms from
tests.json (tests are not timed per worker), so this is an exact deterministic P||Cmax + 2 s/worker problem;
order inside a worker has no effect on the score. Selector CPU time is added separately (1 s CPU = 1 s score).
Usage: python e_p5_5_scheduling.py tests.json out.json"""
import heapq, json, math, random, statistics, sys

def lpt(p, k):
    loads = [0.0] * k; heap = [(0.0, i) for i in range(k)]
    for x in sorted(p, reverse=True):
        l, i = heapq.heappop(heap); loads[i] = l + x; heapq.heappush(heap, (loads[i], i))
    return max(loads), sum(1 for l in loads if l > 0)

def lb(p, k):
    s = sorted(p, reverse=True); pair = (s[k - 1] + s[k]) if len(s) > k else 0.0
    return max(s[0], sum(s) / k, pair)

def profile(p):
    rows = []
    for k in range(1, 9):
        m, used = lpt(p, k)
        rows.append({"k": k, "lpt_makespan": round(m, 3), "lpt_cost": round(m + 2 * used, 3),
                     "lower_bound_cost": round(lb(p, k) + 2 * min(k, len(p)), 3),
                     "graham_ratio_bound": round(4 / 3 - 1 / (3 * k), 4)})
    best = min(rows, key=lambda r: r["lpt_cost"])
    return rows, best["k"], best["lpt_cost"]

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    d = json.load(open(src)); p_all = [t["seconds"] for t in d["tests"]]
    T = sum(p_all); pm = max(p_all)
    rows, kbest, cbest = profile(p_all)
    res = {"tests": len(p_all), "skipped": len(d.get("skipped", [])), "T_s": round(T, 3), "p_max_s": pm,
           "top5_s": sorted(p_all, reverse=True)[:5], "run_all_profile": rows, "run_all_best_k": kbest, "run_all_best_cost": cbest,
           "continuous_optimum_k_ignoring_pmax": round(math.sqrt(T / 2), 2)}
    # random selections: how often is k=8 optimal?
    rng = random.Random(20261121); hist = {}; examples = []
    without_heavy = [x for x in p_all if x < 5]
    for frac in (0.01, 0.05, 0.10, 0.25, 0.50, 1.0):
        for pool_name, pool in (("all", p_all), ("excluding_tests_>=5s", without_heavy)):
            ks = []
            for _ in range(200):
                n = max(1, int(frac * len(pool))); S = rng.sample(pool, n)
                _, kb, _ = profile(S); ks.append(kb)
            hist[f"{pool_name}|frac={frac}"] = {str(k): ks.count(k) for k in range(1, 9) if ks.count(k)}
    res["optimal_k_histogram_200_random_selections"] = hist
    res["seed"] = 20261121
    # exact small-instance check of LPT vs brute force optimum (n<=10, k<=3)
    worst = 1.0
    for _ in range(300):
        S = rng.sample(p_all, 9); k = rng.choice([2, 3])
        best = min(max(sum(S[i] for i in range(9) if a[i] == w) for w in range(k))
                   for a in __import__("itertools").product(range(k), repeat=9))
        worst = max(worst, lpt(S, k)[0] / best if best else 1.0)
    res["lpt_vs_bruteforce_worst_ratio_300_instances_n9"] = round(worst, 4)
    json.dump(res, open(out, "w"), indent=2)
    print(json.dumps({k: v for k, v in res.items() if k not in ("optimal_k_histogram_200_random_selections",)}, indent=0)[:2500])
    print(json.dumps(res["optimal_k_histogram_200_random_selections"]))
