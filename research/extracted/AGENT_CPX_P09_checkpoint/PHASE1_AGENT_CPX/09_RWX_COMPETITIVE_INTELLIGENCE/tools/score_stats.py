"""Score register + distribution statistics from the rendered-board snapshot (+ embedded JSON timestamps). Read-only."""
import json, sys, csv, statistics as st, collections, math
from extract_board import extract
board = json.load(open(sys.argv[1])); emb = extract(sys.argv[2])["blast-radius"]; out_csv = sys.argv[3]
ts = {s["team"]: s for s in emb["standings"]}
rows = [r for r in board["rows"] if not r["baseline"]]
for r in rows: r["score"] = float(r["score_text"].replace(" s", ""))
base = [r for r in board["rows"] if r["baseline"]][0]; BASE = float(base["score_text"].split()[0])
# independent sort: score asc, then embedded 'at' (earlier first) where available
rows.sort(key=lambda r: (r["score"], ts.get(r["team"], {}).get("at", "~")))
for k, r in enumerate(rows, 1): r["indep"] = k
mism = [(r["team"], r["displayed_rank"], r["indep"]) for r in rows if int(r["displayed_rank"]) != r["indep"]]
# ties: equal scores whose order cannot be checked without timestamps
groups = collections.defaultdict(list)
for r in rows: groups[r["score"]].append(r)
with open(out_csv, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["independent_rank", "displayed_rank", "team", "practice_score_s", "best_submission_at_utc", "embedded_json_rank", "page_order", "pct_better_than_baseline", "gap_to_best_s", "gap_to_best_pct", "retrieved_utc", "source_url", "confidence"])
    best = rows[0]["score"]
    for r in rows:
        j = ts.get(r["team"], {})
        w.writerow([r["indep"], int(r["displayed_rank"]), r["team"], r["score"], j.get("at", ""), j.get("rank", ""), r["page_order"],
                    round(100 * (BASE - r["score"]) / BASE, 2), round(r["score"] - best, 1), round(100 * (r["score"] - best) / best, 2),
                    board["retrieved_utc"], board["url"],
                    "VERIFIED (rendered row" + ("; timestamp from embedded JSON)" if j else ")")])
s = [r["score"] for r in rows]; n = len(s)
q = st.quantiles(s, n=4, method="inclusive")
print("retrieved", board["retrieved_utc"], "teams on board", n, "header", board["header"], "json team_count", emb["team_count"])
print("page order is score-sorted?", s == [float(r["score_text"].split()[0]) for r in board["rows"] if not r["baseline"]])
print("displayed rank vs independent rank mismatches:", len(mism), mism[:10])
print("equal-score groups (size>1):", sorted([(k, len(v), [x['team'] for x in v]) for k, v in groups.items() if len(v) > 1])[:20])
print("top10:", [(r["indep"], r["team"], r["score"]) for r in rows[:10]])
print("best %.1f second %.1f third %.1f gap1-2 %.1f s" % (s[0], s[1], s[2], s[1] - s[0]))
print("mean %.1f median %.1f sd %.1f Q1 %.1f Q3 %.1f IQR %.1f min %.1f max %.1f" % (st.mean(s), st.median(s), st.stdev(s), q[0], q[2], q[2] - q[0], min(s), max(s)))
print("trimmed (score<=baseline) median %.1f" % st.median([x for x in s if x <= BASE]))
print("below baseline:", sum(x < BASE for x in s), "equal baseline:", sum(x == BASE for x in s), "above baseline:", sum(x > BASE for x in s))
for p in (1, 5, 10, 20, 50): print(f" within {p}% of best (<= {s[0]*(1+p/100):.1f}):", sum(x <= s[0] * (1 + p / 100) for x in s))
for b in (1, 2, 5, 10): print(f" within {b}s of best:", sum(x <= s[0] + b for x in s))
edges = [0, 140, 150, 160, 170, 180, 190, 200, 225, 250, 300, 400, 600, 1000, 1614.0, 1614.2, 10000]
hist = collections.Counter()
for x in s:
    for a, b in zip(edges, edges[1:]):
        if a <= x < b: hist[(a, b)] += 1; break
print("histogram:", [(f"{a}-{b}", hist[(a, b)]) for a, b in zip(edges, edges[1:])])
print("improvement of best over baseline: %.2f%%" % (100 * (BASE - s[0]) / BASE))
# time of best submission for top 50 (embedded JSON)
at = sorted((r["indep"], r["team"], ts[r["team"]]["at"][:19]) for r in rows if r["team"] in ts)
hrs = collections.Counter(a[2][11:13] for a in at)
print("top-50 best-score hour (UTC) histogram:", sorted(hrs.items()))
print("top-10 timestamps:", at[:10])
