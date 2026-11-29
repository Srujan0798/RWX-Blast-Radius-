"""Score-sensitivity figures from the public sample tests.json durations only (no kit code executed)."""
import json, sys
from ref_scorer import best_split_ms, commit_cost_ms, duration_ms
t = json.load(open(sys.argv[1]))
T = t["tests"]; dur = {x["number"]: duration_ms(x["seconds"]) for x in T}
top = sorted(T, key=lambda x: -x["seconds"])[:5]
print("tests", len(T), "sum_s", round(sum(dur.values())/1000, 3), "skipped", t["skipped"])
for x in top: print(" heavy", x["seconds"], x["id"])
print("zero_ms", sum(1 for v in dur.values() if v == 0), "le5ms", sum(1 for v in dur.values() if v <= 5))
cost, bins = best_split_ms(list(dur), dur)
print("run-everything per commit (LPT best w):", cost/1000, "s with", len(bins), "workers")
for w in range(1, 9):
    c, b = best_split_ms(list(dur), dur, max_w=w); print("  w<=%d" % w, c/1000)
print("break-even miss probability to add one worker: 2000/300000 =", round(2000/300000*100, 3), "%")
print("break-even per extra second on the busiest worker:", round(1000/300000*100, 3), "%")
