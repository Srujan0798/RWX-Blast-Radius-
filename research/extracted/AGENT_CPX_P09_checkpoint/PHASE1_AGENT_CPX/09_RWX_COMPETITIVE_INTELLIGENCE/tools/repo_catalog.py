"""Catalogue public GitHub repositories that self-describe as RWX Blast Radius entries (metadata only, unauthenticated API)."""
import json, time, urllib.request, urllib.parse, sys, datetime
QUERIES = ["blast-radius sqlglot", "buildathon blast radius", "blast radius rwx", "sqlglot test selection", "buildathon sqlglot",
           "joinbuilders", "rwx blast", "sqlglot patches tests", "sqlglot selector workers", "blast radius selector", "blast-radius buildathon 2026"]
def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "cpx-research"})
    with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
repos = {}
for q in QUERIES:
    for page in (1, 2, 3):
        url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": q + " created:>=2026-11-20", "sort": "updated", "per_page": 100, "page": page})
        try: d = get(url)
        except Exception as e: print("ERR", q, page, e, file=sys.stderr); time.sleep(20); continue
        items = d.get("items", [])
        for r in items:
            repos.setdefault(r["full_name"], {k: r.get(k) for k in ["full_name", "html_url", "description", "created_at", "pushed_at", "size", "language", "stargazers_count", "forks_count", "default_branch", "fork", "license"]} | {"license": (r.get("license") or {}).get("spdx_id"), "queries": []})["queries"].append(q)
        print(q, page, d.get("total_count"), len(items), file=sys.stderr)
        time.sleep(7)
        if len(items) < 100: break
out = {"retrieved_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"), "filter": "created:>=2026-11-20", "queries": QUERIES, "repos": sorted(repos.values(), key=lambda r: r["full_name"].lower())}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print("unique repos", len(repos))
