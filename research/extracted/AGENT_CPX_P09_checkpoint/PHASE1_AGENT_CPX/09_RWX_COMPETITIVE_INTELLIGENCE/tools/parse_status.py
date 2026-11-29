"""Extract RWX Blast Radius operational data from a saved official status page. Read-only; no requests."""
import re, json, sys, csv, statistics as st
def payload(path):
    h = open(path, encoding="utf-8").read()
    return h.replace('\\\\"', '\u0000').replace('\\"', '"').replace('\u0000', '\\"')
def grab(u, key):
    i = u.find('"%s":' % key); obj, _ = json.JSONDecoder().raw_decode(u, i + len(key) + 3); return obj
if __name__ == "__main__":
    snap, out = sys.argv[1], sys.argv[2]
    u = payload(snap)
    series = grab(u, "series")["tracks"]["blast-radius"]
    recent = [r for r in grab(u, "recent") if r["track"] == "blast-radius"]
    i = u.find('"totals":'); totals, _ = json.JSONDecoder().raw_decode(u, i + 9)
    j = u.find('"tracks":[', i); tracks, _ = json.JSONDecoder().raw_decode(u, j + 9)
    br = [t for t in tracks if t["key"] == "blast-radius"][0]
    with open(out, "w", newline="") as f:
        keys = sorted(series[0]["m"]); w = csv.writer(f); w.writerow(["at"] + keys)
        for s in series: w.writerow([s["at"]] + [s["m"].get(k) for k in keys])
    print("totals", totals); print("blast-radius now", br)
    print("series points", len(series), series[0]["at"], "->", series[-1]["at"])
    for k in ["submits_5m", "scored_5m", "rejected_5m", "failed_5m", "queued", "scoring", "runs_1h", "scored_1h", "rejected_1h", "p50_ms", "p95_ms", "avg_total_ms", "scored_total"]:
        v = [s["m"].get(k) for s in series if s["m"].get(k) is not None]
        if v: print(f"  {k}: min {min(v)} max {max(v)} last {v[-1]}")
    print("recent BR runs:", len(recent))
    for r in recent[:40]: print("  ", r["at"][11:19], r["status"], r["stage"], r["total_ms"], r["queue_wait_ms"])
    done = [r["total_ms"] for r in recent if r["total_ms"]]
    if done: print("recent total_ms median", st.median(done), "max", max(done))
