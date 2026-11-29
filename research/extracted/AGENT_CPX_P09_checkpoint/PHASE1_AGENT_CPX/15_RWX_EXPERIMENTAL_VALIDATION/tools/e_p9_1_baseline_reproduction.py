"""E-P9-1 Baseline reproduction (Phase 1 probe).
Re-implements the starter's documented split (read from kit selector.py as data; the kit is NOT executed)
and scores it with our independent ref_scorer (08/tools) against the sample tests.json + answers.json.
Also scores two bounds: run-all optimally packed (k-sweep) and the oracle (exact failing set, k-sweep).
Writes aggregate numbers only (no per-commit failing lists)."""
import json, sys, os, hashlib, time, resource
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "08_RWX_OFFICIAL_INTELLIGENCE", "tools"))
from ref_scorer import parse_stdout, simulated_ms, duration_ms, best_split_ms, commit_cost_ms
S = sys.argv[1] if len(sys.argv) > 1 else "/tmp/br/kit/sample"
tj = json.load(open(f"{S}/tests.json")); tests = tj["tests"]
ans = json.load(open(f"{S}/answers.json"))["commits"]
commits = sorted(p[:-6] for p in os.listdir(f"{S}/commits") if p.endswith(".patch"))
dur = {t["number"]: duration_ms(t["seconds"]) for t in tests}

def starter_split(tests, k=3, key="seconds"):          # mirrors kit selector.py split(): float seconds, first-min tie
    w = [[] for _ in range(k)]; loads = [0.0] * k
    for t in sorted(tests, key=lambda t: t[key], reverse=True):
        i = loads.index(min(loads)); w[i].append(t["number"]); loads[i] += t[key]
    return w

t0 = time.process_time()
W = starter_split(tests)
out = "".join(json.dumps({"commit": c, "workers": W}) + "\n" for c in commits).encode()
sel = parse_stdout(out, set(commits), set(dur))
failing = {c: ans[c]["failing"] for c in commits}
sim, miss = simulated_ms(sel, failing, dur)
per = commit_cost_ms(W, dur)
# integer-ms variant of the same greedy (to see whether float balancing changes the cost)
tests_ms = [{"number": t["number"], "ms": dur[t["number"]]} for t in tests]
per_ms = commit_cost_ms(starter_split(tests_ms, key="ms"), dur)
allnums = [t["number"] for t in tests]
ra_cost, ra_bins = best_split_ms(allnums, dur)
orc = sum(best_split_ms(failing[c], dur)[0] for c in commits)
nfail = [len(failing[c]) for c in commits]
res = {
  "experiment": "E-P9-1", "status": "COMPLETED (Phase 1 probe; own code; kit not executed)",
  "inputs": {"tests_json_sha16": hashlib.sha256(open(f"{S}/tests.json","rb").read()).hexdigest()[:16],
             "answers_sha16": hashlib.sha256(open(f"{S}/answers.json","rb").read()).hexdigest()[:16],
             "n_tests": len(tests), "n_skipped": len(tj.get("skipped", [])), "n_commits": len(commits)},
  "starter_reimpl": {"workers": 3, "per_commit_ms": per, "per_commit_ms_if_integer_balancing": per_ms,
       "worker_loads_ms": sorted((sum(dur[x] for x in w) for w in W), reverse=True),
       "sample_simulated_ms": sim, "sample_misses": miss, "stdout_bytes": len(out), "line_bytes": len(out)//len(commits)},
  "bounds": {"run_all_ksweep_per_commit_ms": ra_cost, "run_all_ksweep_workers": len(ra_bins),
             "oracle_sample_simulated_ms": orc, "oracle_per_commit_ms": round(orc/len(commits), 1),
             "commits_with_zero_failing": sum(1 for n in nfail if n == 0),
             "failing_per_commit_min_median_max": [min(nfail), sorted(nfail)[len(nfail)//2], max(nfail)]},
  "practice_baseline_crosscheck": {"official_practice_baseline_s": 1614.1, "assumed_practice_commits": 40,
       "simulated_s_if_40": per*40/1000,
       "implied_cpu_s_range_if_40": [round(1614.05 - per*40/1000, 3), round(1614.15 - per*40/1000, 3)],
       "status": "HYPOTHESIS: assumes the practice batch is 40 commits with this same tests.json (P02 IR-004)"},
  "probe_cpu_s": round(time.process_time() - t0, 3)}
json.dump(res, open(os.path.join(os.path.dirname(__file__), "..", "evidence", "E-P9-1_baseline_reproduction.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
