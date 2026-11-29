"""Locate candidate repositories for each catalogue name via GitHub search API (unauthenticated). Prints top candidates by stars."""
import json, time, urllib.request, urllib.parse, sys, datetime
NAMES = ["superpowers", "matt pocock skills", "everything claude code", "karpathy skills", "ponytail", "agent skills", "REA skill", "graphify",
         "agent reach", "understand anything", "career ops", "last30days", "gstack", "caveman", "claude-mem", "headroom", "get shit done", "BMAD method",
         "ui ux pro max", "taste skill", "archify", "impeccable", "ppt master", "diagram design skill", "anthropic skills", "openmontage", "hyperframes",
         "humanizer", "i have adhd", "marketing skills"]
out = {"retrieved_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"), "results": {}}
for n in NAMES:
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": n, "sort": "stars", "per_page": 6})
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "cpx", "Accept": "application/vnd.github+json"}), timeout=30))
    except Exception as e:
        print("ERR", n, e); time.sleep(30); continue
    items = [{k: r.get(k) for k in ["full_name", "html_url", "description", "stargazers_count", "pushed_at", "language", "archived"]} | {"license": (r.get("license") or {}).get("spdx_id")} for r in d.get("items", [])]
    out["results"][n] = items
    print("==", n); [print("  ", i["full_name"], i["stargazers_count"], (i["description"] or "")[:90]) for i in items[:4]]
    time.sleep(6.5)
json.dump(out, open(sys.argv[1], "w"), indent=1)
