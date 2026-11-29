"""Parse rendered leaderboard rows (<li ... data-leader data-baseline ...>) from a saved track page. Read-only."""
import re, sys, html, json, csv
from extract_board import extract
ROW = re.compile(r'<li data-leader="(true|false)" data-baseline="(true|false)" data-you="(true|false)"[^>]*style="--place:(\d+)"><span[^>]*__rank">([^<]*)</span><span class="truncate" title="([^"]*)">.*?tabular-nums">([0-9.]+) s</span></li>', re.S)
def rows(path):
    h = open(path, encoding="utf-8").read()
    out = []
    for i, m in enumerate(ROW.finditer(h)):
        out.append({"page_order": i, "leader": m.group(1) == "true", "baseline": m.group(2) == "true",
                    "place_css": int(m.group(4)), "displayed_rank": m.group(5).strip(),
                    "team": html.unescape(m.group(6)), "score": float(m.group(7))})
    return out
if __name__ == "__main__":
    snap, out_csv = sys.argv[1], sys.argv[2]
    R = rows(snap); J = extract(snap)["blast-radius"]
    ts = {s["team"]: s for s in J["standings"]}
    teams = [r for r in R if not r["baseline"]]
    # independent ordering: score ascending, then JSON 'at' (earlier first) where known
    order = sorted(teams, key=lambda r: (r["score"], ts.get(r["team"], {}).get("at", "9999")))
    for k, r in enumerate(order, 1): r["independent_rank"] = k
    retrieved = re.search(r'(\d{8}T\d{6}Z)', snap).group(1)
    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["independent_rank","displayed_rank","team","practice_score_s","best_submission_at_utc","json_rank","page_order","leader_flag","retrieved_utc","source_url","confidence"])
        for r in sorted(teams, key=lambda r: r["independent_rank"]):
            j = ts.get(r["team"], {})
            w.writerow([r["independent_rank"], r["displayed_rank"], r["team"], r["score"], j.get("at",""), j.get("rank",""), r["page_order"], r["leader"], retrieved,
                        "https://www.joinbuilders.org/buildathon/tracks/blast-radius", "VERIFIED (rendered row)" + ("; timestamp from embedded JSON" if j else "")])
    base = [r for r in R if r["baseline"]]
    print("rows", len(R), "teams", len(teams), "baseline rows", [(b["team"], b["score"]) for b in base], "team_count(json)", J["team_count"])
    mism = [(r["team"], r["displayed_rank"], r["independent_rank"]) for r in teams if r["displayed_rank"].isdigit() and int(r["displayed_rank"]) != r["independent_rank"]]
    print("displayed-vs-independent rank mismatches:", len(mism), mism[:15])
    jm = [(t, s["rank"], s["score"]) for t, s in ts.items() if not any(r["team"] == t and r["score"] == s["score"] for r in teams)]
    print("JSON standings not matching a rendered row:", jm)
    print("page order sorted by score?", [r["score"] for r in R[:8]], "alphabetical?", [r["team"] for r in R[:6]])
    print("place_css == displayed-1 for all:", all(r["displayed_rank"].isdigit() and r["place_css"] == int(r["displayed_rank"]) - 1 for r in teams))
    print("leader flags:", [(r["team"], r["score"]) for r in R if r["leader"]])
