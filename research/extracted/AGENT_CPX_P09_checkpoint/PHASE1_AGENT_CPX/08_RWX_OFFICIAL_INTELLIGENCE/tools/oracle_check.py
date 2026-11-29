"""Recompute the sample 'oracle' (exact failing set, LPT-packed over 1..8 workers) with ref_scorer. Uses only sample tests.json + answers.json."""
import json, sys
from ref_scorer import best_split_ms, duration_ms
t = json.load(open(sys.argv[1])); a = json.load(open(sys.argv[2]))["commits"]
dur = {x["number"]: duration_ms(x["seconds"]) for x in t["tests"]}
tot = 0; rows = []
for c, v in sorted(a.items()):
    cost, bins = best_split_ms(v["failing"], dur); tot += cost; rows.append((c, v["kind"], len(v["failing"]), cost, len(bins)))
for r in rows: print(*r)
print("oracle_total_s", tot/1000, "per_commit", round(tot/1000/len(a), 3), "commits", len(a))
