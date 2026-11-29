"""E-P5-2b: per test file, modules present at import time (dynamic) but absent from the
static top-level import closure (=> a static-only visibility set would be UNSAFE for them),
and vice versa. Reuses e_p5_2_eager_import.py. Usage: python e_p5_2b_static_vs_dynamic_diff.py ROOT out.json"""
import json, os, subprocess, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from e_p5_2_eager_import import graph, closure
root, out = sys.argv[1], sys.argv[2]
mods, imp_tl = graph(root, True); _, imp_all = graph(root, False)
src = {m for m in mods if m == "sqlglot" or m.startswith("sqlglot.")}
tests = sorted(m for m, f in mods.items() if os.path.basename(f).startswith("test_"))
code = ("import importlib,sys,json;sys.path.insert(0,sys.argv[1]);importlib.import_module(sys.argv[2]);"
        "print(json.dumps(sorted(m for m in sys.modules if m=='sqlglot' or m.startswith('sqlglot.'))))")
res = {}; missing_counter = collections.Counter(); zero = []
for t in tests:
    dyn = set(json.loads(subprocess.run([sys.executable, "-c", code, root, t], capture_output=True, text=True, cwd=root).stdout)) & src
    st = closure(t, imp_tl) & src; sa = closure(t, imp_all) & src
    if not dyn: zero.append(t)
    miss = sorted(dyn - st); miss_all = sorted(dyn - sa)
    missing_counter.update(miss)
    res[t] = {"dynamic": len(dyn), "static_toplevel": len(st), "static_all": len(sa),
              "dynamic_not_in_static_toplevel": len(miss), "dynamic_not_in_static_all": miss_all}
summary = {"test_files": len(tests), "files_with_no_sqlglot_import": zero,
           "files_where_static_toplevel_misses_import_time_modules": sum(1 for v in res.values() if v["dynamic_not_in_static_toplevel"]),
           "files_where_even_static_all_misses": sum(1 for v in res.values() if v["dynamic_not_in_static_all"]),
           "most_commonly_missed_by_static_toplevel": missing_counter.most_common(12), "per_file": res}
json.dump(summary, open(out, "w"), indent=2)
print(json.dumps({k: v for k, v in summary.items() if k != "per_file"}, indent=1))
