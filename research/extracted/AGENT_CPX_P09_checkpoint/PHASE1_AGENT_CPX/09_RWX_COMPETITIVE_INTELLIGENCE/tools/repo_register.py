"""Join catalog + README classification + board register into public_repos/repo_register.csv. Board links are name matches only (INFERRED)."""
import json, csv, re, collections
c = json.load(open("public_repos/catalog.json")); R = json.load(open("public_repos/readme_classification.json"))
r = {x["full_name"]: x for x in R["results"]}
teams = list(csv.DictReader(open("02_COMPLETE_SCORE_REGISTER.csv", encoding="utf-8-sig")))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
tn = {norm(t["team"]): t for t in teams if len(norm(t["team"])) >= 4}
manual = {"SteveWilsonK/blast-radius-selector": "Steve WK", "sophiayuanproj/RWX---Blast-Radius": "SophiaOmri"}  # HYPOTHESIS: partial-name similarity only
rows = []; agg = collections.Counter(); n_doc = 0
for x in c["repos"]:
    fn = x["full_name"]; owner, repo = fn.split("/"); y = r[fn]
    m = [t for k, t in tn.items() if k == norm(owner) or k == norm(repo) or (len(k) >= 6 and (k in norm(repo) or k in norm(owner)))]
    link, cls = "", ""
    if m: link = "; ".join(f"{t['team']} ({t['practice_score_s']} s, rank {t['independent_rank']})" for t in m); cls = "INFERRED (handle/name match)"
    elif fn in manual:
        t = [t for t in teams if t["team"] == manual[fn]][0]; link = f"{t['team']} ({t['practice_score_s']} s, rank {t['independent_rank']})"; cls = "HYPOTHESIS (partial name similarity)"
    if fn == "NecritsSoup/blast-radius-buildathon-2026": cls = "CROSS-VERIFIED (README states 225.4 s on the board = board row)"
    cats = [k for k, v in y["category_hits"].items() if v > 0] if y["readme_bytes"] > 200 else []
    if y["readme_bytes"] > 200:
        n_doc += 1; agg.update(cats)
    rows.append({"repo": fn, "url": x["html_url"], "created_utc": x["created_at"], "last_push_utc": x["pushed_at"], "size_kb": x["size"], "language": x["language"], "license": x["license"],
                 "readme_bytes": y["readme_bytes"], "readme_sha256": y["readme_sha256"], "keyword_categories": " ".join(cats),
                 "board_link": link, "board_link_class": cls, "self_claimed_score_excerpts": " || ".join(y["score_excerpts"][:3]),
                 "evidence_class_of_claims": "PUBLICLY DOCUMENTED (self-claim, unverified)" if y["score_excerpts"] else "", "retrieved_utc": R["retrieved_utc"]})
with open("public_repos/repo_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("repos", len(rows), "documented", n_doc, "linked", sum(1 for x in rows if x["board_link"]))
for k, v in agg.most_common(): print(f"  {k}: {v} ({100*v/n_doc:.0f}%)")
cr = collections.Counter(x["created_at"][:13] for x in c["repos"]); print("created by hour", sorted(cr.items()))
