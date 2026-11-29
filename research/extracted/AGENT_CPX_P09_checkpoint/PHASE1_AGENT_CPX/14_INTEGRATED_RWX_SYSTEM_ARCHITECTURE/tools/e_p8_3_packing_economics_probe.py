"""E-P8-3: packing/economics facts that the architecture relies on (prototype arithmetic, not product code).

From the kit sample tests.json (read as data) and the SCORING.md cost rule (busiest worker ms + 2000 ms per non-empty
worker; durations counted as round(seconds*1000) ms):
  (a) how many tests cost 0 ms (free to add anywhere)
  (b) is LPT+k-sweep cost monotone under supersets? (counts subsets S where cost(S) > cost(ALL) — an anomaly
      that the packer must guard against by also evaluating the run-all packing)
  (c) distribution of the "widening premium" Δ = cost(ALL) − cost(S) for random candidate sets, and the
      break-even miss probability Δ/300 s at which widening to run-all pays (pure arithmetic, no probability estimated)
  (d) slack-fill capacity: how many extra test-ms fit under the makespan of S without raising the cost
"""
import json, random, sys

def ms(s):
    return int(round(s * 1000))

def lpt(durs, k):
    loads = [0] * k; assign = [[] for _ in range(k)]
    for tid, d in sorted(durs, key=lambda x: (-x[1], x[0])):
        i = min(range(k), key=lambda j: (loads[j], j)); loads[i] += d; assign[i].append(tid)
    return loads, assign

def best(durs):
    if not durs:
        return 0, 0, None
    bestc = None
    for k in range(1, 9):
        loads, assign = lpt(durs, k)
        used = sum(1 for a in assign if a)
        c = max(loads) + 2000 * used
        if bestc is None or c < bestc[0]:
            bestc = (c, k, loads)
    return bestc

def main(tests_json):
    T = json.load(open(tests_json))["tests"]
    D = [(t["number"], ms(t["seconds"])) for t in T]
    zero = [x for x in D if x[1] == 0]
    call, kall, _ = best(D)
    rnd = random.Random(8)
    anomalies = 0; prem = []; slack = []
    for trial in range(2000):
        n = rnd.choice([1, 2, 5, 10, 20, 50, 100, 200, 400, 800])
        S = rnd.sample(D, n)
        c, k, loads = best(S)
        if c > call:
            anomalies += 1
        prem.append(call - c)
        slack.append(sum(max(loads) - l for l in loads))
    prem.sort(); slack.sort()
    q = lambda a, p: a[int(p * (len(a) - 1))]
    out = {
        "tests": len(D), "zero_ms_tests": len(zero),
        "sum_ms": sum(d for _, d in D), "max_ms": max(d for _, d in D),
        "run_all_cost_ms_best_k": call, "run_all_best_k": kall,
        "subset_trials": 2000, "lpt_superset_anomalies(cost(S)>cost(ALL))": anomalies,
        "widening_premium_ms_quantiles": {p: q(prem, p) for p in (0.05, 0.25, 0.5, 0.75, 0.95)},
        "break_even_miss_probability_at_median_premium": round(q(prem, 0.5) / 300000, 4),
        "slack_ms_quantiles": {p: q(slack, p) for p in (0.05, 0.5, 0.95)},
        "note": "Random subsets are NOT a model of real candidate sets; (c)/(d) only show the arithmetic range.",
    }
    json.dump(out, sys.stdout, indent=1)

if __name__ == "__main__":
    main(sys.argv[1])
