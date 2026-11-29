"""E-P5-6 re-aggregation of NameRTS's PUBLISHED RQ1 result files against its PUBLISHED ground truth
(research reproducibility check, NOT product code; nothing from NameRTS is executed or copied).
For each project: match result entries to ground-truth entries by 'current' commit (target==True),
compute per-commit test-file reduction 1-|selected|/total and safety (selected ⊇ GT-affected),
and macro-average. Compares with paper-reported RQ1 aggregates. Output is a check on the artifact,
NOT an RWX result.
Usage: python e_p5_6_namerts_artifact_reaggregation.py /path/to/NameRTS_clone out.json"""
import json, os, statistics, sys
root, out = sys.argv[1], sys.argv[2]
alias = {"DAS": "dask", "LOG": "loguru", "MA": "matplotlib", "PVL": "pvlib", "PYL": "pylint", "SC": "sklearn",
         "SE": "seaborn", "SPH": "sphinx", "SY": "sympy", "XA": "xarray"}
res = {}
for tool in sorted(os.listdir(os.path.join(root, "results", "rq1"))):
    per = {}
    for code, proj in alias.items():
        lst = os.listdir(os.path.join(root, "results", "rq1", tool))
        names = {proj, "scikit-learn" if proj == "sklearn" else proj}
        cand = [f for f in lst if f.endswith(f"_{code}.json") or any(f.startswith(f"BabelRTS_{nm}_") for nm in names)]
        if not cand: continue
        r = json.load(open(os.path.join(root, "results", "rq1", tool, cand[0])))
        gt = {g["current"]: g for g in json.load(open(os.path.join(root, "ground truth", f"gt_{proj}.json"))) if g.get("target", True)}
        red, safe, n = [], 0, 0
        for e in r:
            g = gt.get(e["current"])
            if not g: continue
            n += 1; sel = set(e["tests_to_run"]); need = set(g["tests_to_run"])
            red.append(1 - len(sel) / g["total_tests"]); safe += need <= sel
        if n: per[proj] = {"matched_commits": n, "test_file_reduction_mean": round(statistics.mean(red), 4), "safe_commits": safe}
    if per:
        res[tool] = {"projects": per,
                     "macro_test_file_reduction": round(statistics.mean(p["test_file_reduction_mean"] for p in per.values()), 4),
                     "safe_commits_total": sum(p["safe_commits"] for p in per.values()),
                     "matched_commits_total": sum(p["matched_commits"] for p in per.values())}
res["paper_reported_for_comparison"] = {"NameRTS_TestR": 0.6990, "NameRTS_SafeR": 0.996, "EkstaP_TestR": 0.0742, "BabelRTS_TestR": 0.2836, "BabelRTS_SafeR": 0.766}
json.dump(res, open(out, "w"), indent=2)
print(json.dumps({k: ({kk: vv for kk, vv in v.items() if kk != "projects"} if "projects" in v else v) for k, v in res.items()}, indent=1))
