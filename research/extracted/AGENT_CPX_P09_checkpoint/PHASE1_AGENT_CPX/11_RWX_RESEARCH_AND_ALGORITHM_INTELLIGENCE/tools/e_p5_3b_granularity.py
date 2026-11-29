"""E-P5-3b granularity sensitivity of unpruned name propagation (research probe, NOT product code).
Compares, for each test FUNCTION in tests/, the reachable source-element fraction when
propagation starts from (A) the whole test file (all code objects: module body, classes, all tests)
vs (B) only the test function + its enclosing class body + setUp/setUpClass of that class.
(B) is NOT claimed safe: module-body code also executes; it bounds the possible precision gain of
moving from file-level (NameRTS) to test-ID level (what RWX scores). Visibility = all source modules.
Usage: python e_p5_3b_granularity.py ROOT out.json"""
import json, os, statistics, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from e_p5_3_name_fanout import build, propagate
from e_p5_2_eager_import import graph
root, out = sys.argv[1], sys.argv[2]
elems, defs = build(root); mods, _ = graph(root, False)
src = {m for m in mods if m == "sqlglot" or m.startswith("sqlglot.")}
nsrc = sum(1 for e in elems if e[1] in src)
by_mod = collections.defaultdict(list)
for e in elems: by_mod[e[1]].append(e)
vis = src | {m for m in mods if m.startswith("tests")}
A, B, ratio = [], [], []
for m, es in by_mod.items():
    if not os.path.basename(mods[m]).startswith("test_"): continue
    ra = propagate([e[0] for e in es], elems, defs, vis)
    fa = len([x for x in ra if elems[x][1] in src]) / nsrc
    for e in es:
        parts = e[2].split(".")
        if not parts[-1].startswith("test") or e[3] != "function_or_class": continue
        cls = ".".join(parts[:-1])
        start = [e[0]] + [x[0] for x in es if x[2] == cls or (cls and x[2] in (cls + ".setUp", cls + ".setUpClass"))]
        rb = propagate(start, elems, defs, vis)
        fb = len([x for x in rb if elems[x][1] in src]) / nsrc
        A.append(fa); B.append(fb); ratio.append(fb / fa if fa else 1.0)
s = lambda v: {"mean": round(statistics.mean(v), 4), "median": round(statistics.median(v), 4), "p10": round(sorted(v)[len(v)//10], 4), "max": round(max(v), 4)}
res = {"test_functions": len(A), "file_level_fraction": s(A), "test_function_level_fraction": s(B), "ratio_B_over_A": s(ratio)}
json.dump(res, open(out, "w"), indent=2); print(json.dumps(res))
