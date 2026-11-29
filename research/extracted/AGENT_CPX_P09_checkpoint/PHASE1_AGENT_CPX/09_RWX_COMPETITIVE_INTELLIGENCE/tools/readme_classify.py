"""Fetch README (documentation only, never code) of catalogued repos; keyword-classify into P03 categories A-L;
extract self-claimed scores/team names as short excerpts. Stores sha256 of README, not full text."""
import json, re, sys, hashlib, urllib.request, concurrent.futures as cf, datetime
cat = json.load(open(sys.argv[1]))
CATS = {
 "A_file_based": r"\bfile[- ]?(level|based|mapping|to[- ]test)|changed files?\b|path[- ]based",
 "B_test_import_mapping": r"\bimport(s|ed)?\b.*\btests?\b|\btests?\b.*\bimport|import graph|naming convention|test_\w+\.py ↔|dialect[- ]to[- ]test",
 "C_coverage": r"coverage",
 "D_ast": r"\bAST\b|abstract syntax|ast\.parse|tree-sitter",
 "E_symbol_level": r"symbol|function[- ]level|method[- ]level|per[- ]function|identifier",
 "F_dependency_graph": r"dependency graph|call graph|reverse (dependency|import)|transitive|reachab",
 "G_slicing": r"\bslic(e|ing)\b",
 "H_dynamic_execution": r"run (the )?tests? (locally|at runtime)|dynamic|execute (the )?patch|apply (the )?patch.*run|mutation",
 "I_historical_tia": r"histor(y|ical)|git log|co-?change|failure (rate|history)|flak",
 "J_hybrid": r"hybrid|fallback|tier(ed)?|layered|combin",
 "K_runtime_aware": r"duration|timing|runtime[- ]aware|cost model|expected cost|probab",
 "L_parallel_worker": r"worker|bin[- ]?pack|LPT|schedul|makespan|parallel",
 "X_ml_model": r"\bmodel\b|machine learning|classifier|xgboost|LightGBM|neural|embedding|LLM",
}
SCORE = re.compile(r"[^\n]{0,80}\b(\d{2,4}(?:\.\d+)?)\s*(?:s\b|sec|seconds)[^\n]{0,60}", re.I)
TEAM = re.compile(r"[^\n]{0,40}\bteam\b[^\n]{0,60}", re.I)
def fetch(r):
    for name in ("README.md", "readme.md", "README.MD", "README.rst", "README"):
        url = f"https://raw.githubusercontent.com/{r['full_name']}/{r['default_branch'] or 'main'}/{name}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "cpx-research"}), timeout=20) as f:
                return url, f.read().decode("utf-8", "replace")
        except Exception: pass
    return None, ""
def work(r):
    url, txt = fetch(r)
    hits = {k: len(re.findall(v, txt, re.I)) for k, v in CATS.items()}
    scores = [m.group(0).strip()[:160] for m in SCORE.finditer(txt)][:6]
    teams = [m.group(0).strip()[:110] for m in TEAM.finditer(txt)][:3]
    return {"full_name": r["full_name"], "readme_url": url, "readme_bytes": len(txt.encode()), "readme_sha256": hashlib.sha256(txt.encode()).hexdigest() if txt else None,
            "category_hits": hits, "score_excerpts": scores, "team_excerpts": teams}
with cf.ThreadPoolExecutor(12) as ex: res = list(ex.map(work, cat["repos"]))
json.dump({"retrieved_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"), "results": res}, open(sys.argv[2], "w"), indent=1)
print("with readme", sum(1 for x in res if x["readme_bytes"]), "of", len(res))
