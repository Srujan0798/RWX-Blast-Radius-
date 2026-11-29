"""E-P9-3 Worker scheduling benchmark, independent of selection (Phase 1 probe).
Cost per SCORING.md: max worker load + 2000 ms per non-empty worker (<= 8). Durations from the sample tests.json.
Selection sets: (O) the 30 sample oracle failing sets (aggregate only), (F_m) all tests of m random test files,
seeded, 200 sets per m. Policies: fixed-k LPT (k=1,2,3,4,8), greedy list order k-sweep, LPT k-sweep, and a
lower bound LB(k) = max(max d, ceil(sum/k)) + 2000k minimised over k (so gap_to_LB >= the true gap)."""
import json, random, time, os, statistics as st, itertools
tests = json.load(open("/tmp/br/kit/sample/tests.json"))["tests"]
ans = json.load(open("/tmp/br/kit/sample/answers.json"))["commits"]
d = {t["number"]: round(t["seconds"] * 1000) for t in tests}
byfile = {}
for t in tests: byfile.setdefault(t["file"], []).append(t["number"])
files = sorted(byfile)
W = 2000

def pack(nums, k, order):
    loads = [0] * k
    for x in order(nums):
        i = loads.index(min(loads)); loads[i] += d[x]
    used = [l for l in loads if l] or ([0] if nums else [])
    k_eff = sum(1 for l in loads if l) + (1 if nums and all(l == 0 for l in loads) else 0)
    return (max(loads) + W * k_eff) if nums else 0
lpt = lambda n: sorted(n, key=lambda x: (-d[x], x))
listorder = lambda n: sorted(n)
def sweep(nums, order): return min(pack(nums, k, order) for k in range(1, 9)) if nums else 0
def best_k(nums):
    c = [(pack(nums, k, lpt), k) for k in range(1, 9)]; return min(c)[1]
def lb(nums):
    if not nums: return 0
    s = sum(d[x] for x in nums); m = max(d[x] for x in nums)
    return min(max(m, -(-s // k)) + W * k for k in range(1, 9))
def exact(nums):   # brute force over assignments for n <= 9, k <= 8 (canonical labelling)
    n = sorted(nums, key=lambda x: -d[x]); best = None
    def rec(i, loads):
        nonlocal best
        if i == len(n):
            k = sum(1 for l in loads if l) or 1; c = max(loads) + W * k
            best = c if best is None or c < best else best; return
        seen = set()
        for j in range(min(len(loads) + 1, 8)):
            nl = list(loads) + ([0] if j == len(loads) else [])
            if j < len(loads) and loads[j] in seen: continue
            if j < len(loads): seen.add(loads[j])
            nl[j] += d[n[i]]; rec(i + 1, nl)
    rec(0, []); return best

rng = random.Random(20261121)
sets = {"O_oracle30": [ans[c]["failing"] for c in sorted(ans)]}
for m in (1, 2, 4, 8, 16, 32):
    sets[f"F_{m}"] = [sorted({x for f in rng.sample(files, m) for x in byfile[f]}) for _ in range(200)]
pol = {"k1": lambda n: pack(n, 1, lpt), "k2": lambda n: pack(n, 2, lpt), "k3_starter": lambda n: pack(n, 3, lpt),
       "k4": lambda n: pack(n, 4, lpt), "k8": lambda n: pack(n, 8, lpt),
       "greedy_listorder_sweep": lambda n: sweep(n, listorder), "lpt_sweep": lambda n: sweep(n, lpt)}
out = {"experiment": "E-P9-3", "status": "COMPLETED (Phase 1 probe; synthetic selection sets; sandbox CPU)",
       "seed": 20261121, "worker_cost_ms": W, "families": {}}
for name, S in sets.items():
    nonempty = [s for s in S if s]
    row = {"n_sets": len(S), "n_empty": len(S) - len(nonempty),
           "tests_per_set_median": st.median(len(s) for s in S) if S else 0,
           "mean_cost_ms": {}, "lpt_sweep_vs_policy_mean_saving_ms": {}}
    lp = [pol["lpt_sweep"](s) for s in S]
    for p, f in pol.items():
        c = [f(s) for s in S]; row["mean_cost_ms"][p] = round(st.mean(c), 1)
        row["lpt_sweep_vs_policy_mean_saving_ms"][p] = round(st.mean(a - b for a, b in zip(c, lp)), 1)
    gaps = [a - lb(s) for a, s in zip(lp, S)]
    row["lpt_sweep_gap_to_lower_bound_ms"] = {"mean": round(st.mean(gaps), 1), "max": max(gaps), "share_zero": round(sum(g == 0 for g in gaps) / len(gaps), 3)}
    small = [s for s in S if 0 < len(s) <= 9]
    if small:
        eg = [pol["lpt_sweep"](s) - exact(s) for s in small]
        row["exact_check_n_le_9"] = {"n": len(small), "lpt_minus_exact_max_ms": max(eg), "n_positive": sum(e > 0 for e in eg)}
    ks = [best_k(s) for s in nonempty]
    row["best_k_distribution"] = {str(k): ks.count(k) for k in range(1, 9) if ks.count(k)}
    t0 = time.process_time(); [pol["lpt_sweep"](s) for s in S]; row["lpt_sweep_cpu_ms_per_set"] = round((time.process_time() - t0) * 1000 / len(S), 3)
    out["families"][name] = row
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "evidence", "E-P9-3_scheduling_benchmark.json"), "w"), indent=1)
for k, v in out["families"].items():
    print(k, v["mean_cost_ms"], "gapLB", v["lpt_sweep_gap_to_lower_bound_ms"], v.get("exact_check_n_le_9"), v["best_k_distribution"], v["lpt_sweep_cpu_ms_per_set"])
