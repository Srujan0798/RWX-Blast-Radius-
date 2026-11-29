"""E-P5-4 coverage-inflation probe on an existing coverage.py (dynamic_context=test_function)
SQLite database of the public sqlglot suite (research probe, NOT product code; read-only).
Measures: tests per covered line; lines covered by >50%/>90% of test contexts; lines covered ONLY
under the empty context '' (import-time / collection-time execution, not attributed to any test);
file-level inflation (tests touching each file). Decodes coverage 'numbits' with the stdlib.
Usage: python e_p5_4_coverage_inflation.py cov.db out.json"""
import collections, json, sqlite3, statistics, sys

def numbits_to_lines(b):
    return [i * 8 + j for i, byte in enumerate(b) for j in range(8) if byte & (1 << j)]

db, out = sys.argv[1], sys.argv[2]
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
ctx = dict(c.execute("select id, context from context"))
files = dict(c.execute("select id, path from file"))
empty = [k for k, v in ctx.items() if v == ""]
tests = [k for k, v in ctx.items() if v != ""]
per_line = collections.defaultdict(set); per_file = collections.defaultdict(set)
for fid, cid, nb in c.execute("select file_id, context_id, numbits from line_bits"):
    for ln in numbits_to_lines(nb):
        per_line[(fid, ln)].add(cid)
    if cid in tests: per_file[fid].add(cid)
src = {f for f, p in files.items() if "/sqlglot/" in p and "/tests/" not in p}
lines = {k: v for k, v in per_line.items() if k[0] in src}
nt = len(tests)
tcount = [len(v - set(empty)) for v in lines.values()]
only_empty = sum(1 for v in lines.values() if v and v <= set(empty))
res = {"coverage_version": dict(c.execute("select key, value from meta")).get("version"),
       "contexts_total": len(ctx), "test_contexts": nt, "empty_contexts": len(empty),
       "source_files": len(src), "covered_source_lines": len(lines),
       "lines_only_in_empty_context(import_time)": only_empty,
       "fraction_only_in_empty_context": round(only_empty / len(lines), 4),
       "tests_per_covered_line": {"mean": round(statistics.mean(tcount), 2), "median": statistics.median(tcount),
                                  "p90": sorted(tcount)[int(.9 * len(tcount))], "max": max(tcount)},
       "lines_covered_by_gt_50pct_tests": sum(1 for x in tcount if x > nt / 2),
       "lines_covered_by_gt_90pct_tests": sum(1 for x in tcount if x > .9 * nt),
       "files_touched_by_gt_50pct_tests": sum(1 for f in src if len(per_file[f]) > nt / 2),
       "files_touched_by_gt_90pct_tests": sum(1 for f in src if len(per_file[f]) > .9 * nt),
       "file_level_mean_tests_per_file": round(statistics.mean(len(per_file[f]) for f in src), 1)}
# what a single-line change in a random covered line would select (line-level vs file-level), averaged
res["mean_selected_fraction_if_one_covered_line_changes"] = round(statistics.mean(tcount) / nt, 4)
res["mean_selected_fraction_if_one_covered_file_changes_file_level"] = round(statistics.mean(len(per_file[f]) for f in src if per_file[f]) / nt, 4)
json.dump(res, open(out, "w"), indent=2); print(json.dumps(res, indent=1))
