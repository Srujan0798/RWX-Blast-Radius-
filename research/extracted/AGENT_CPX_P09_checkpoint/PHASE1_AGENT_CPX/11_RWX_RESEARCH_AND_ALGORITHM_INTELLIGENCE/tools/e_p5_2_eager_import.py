"""E-P5-2 eager-import inflation probe (P05 research probe, NOT product code).
For every test file in a sqlglot checkout computes
 (a) STATIC: transitive closure over the AST import graph, adding every parent package
     __init__ (importing a.b.c executes a/__init__ and a/b/__init__); two variants:
     'all' = every import statement, 'toplevel' = module-body imports outside
     `if TYPE_CHECKING:` and outside functions (closer to what executes at import time);
 (b) DYNAMIC: number of sqlglot.* modules in sys.modules after importing the test module
     in a fresh interpreter (import-time only; lazy dialect loads triggered while tests
     RUN are not observed).
Reports the fraction of sqlglot source modules visible per test file, for comparison with
the NameRTS paper-reported 83.27% / 80.92% (different projects; not an RWX result).
Usage: python e_p5_2_eager_import.py /path/to/sqlglot_checkout out.json
"""
import ast, json, os, statistics, subprocess, sys

def modname(root, path):
    rel = os.path.relpath(path, root)[:-3].replace(os.sep, ".")
    return rel[:-9] if rel.endswith(".__init__") else rel

def is_tc(test):
    return "TYPE_CHECKING" in ast.unparse(test)

def collect(tree, toplevel_only):
    out = []
    def visit(body):
        for n in body:
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                out.append(n)
            elif isinstance(n, ast.If):
                if toplevel_only and is_tc(n.test):
                    visit(n.orelse); continue
                visit(n.body); visit(n.orelse)
            elif isinstance(n, ast.Try):
                visit(n.body); [visit(h.body) for h in n.handlers]; visit(n.orelse); visit(n.finalbody)
            elif not toplevel_only:
                for c in ast.iter_child_nodes(n):
                    if isinstance(c, ast.stmt): visit([c])
                    elif hasattr(c, "body") and isinstance(getattr(c, "body"), list): visit(c.body)
    if toplevel_only:
        visit(tree.body)
    else:
        out = [n for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))]
    return out

def graph(root, toplevel_only):
    files = []
    for top in ("sqlglot", "tests"):
        for d, _, fs in os.walk(os.path.join(root, top)):
            files += [os.path.join(d, f) for f in fs if f.endswith(".py")]
    mods = {modname(root, f): f for f in sorted(files)}
    imp = {}
    for m, f in mods.items():
        tree = ast.parse(open(f, encoding="utf-8").read(), f)
        pkg = m if f.endswith("__init__.py") else m.rpartition(".")[0]
        out = set()
        for n in collect(tree, toplevel_only):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            else:
                base = n.module or ""
                if n.level:
                    p = pkg.split(".")
                    p = p[: len(p) - (n.level - 1)] if n.level > 1 else p
                    base = ".".join(p + ([base] if base else []))
                out.add(base); out |= {f"{base}.{a.name}" for a in n.names}
        full = set()
        for t in out:  # parents execute first
            parts = t.split(".")
            full |= {".".join(parts[:i]) for i in range(1, len(parts) + 1)}
        imp[m] = {t for t in full if t in mods and t != m}
    return mods, imp

def closure(start, imp):
    seen, todo = set(), [start]
    parts = start.split(".")
    todo += [".".join(parts[:i]) for i in range(1, len(parts))]
    while todo:
        x = todo.pop()
        if x in seen or x not in imp: continue
        seen.add(x); todo += imp[x]
    return seen

def summarize(xs):
    return {"mean": round(statistics.mean(xs), 4), "median": round(statistics.median(xs), 4), "min": round(min(xs), 4), "max": round(max(xs), 4)}

if __name__ == "__main__":
    root, out = sys.argv[1], sys.argv[2]
    res = {"python": sys.version.split()[0]}
    mods_all, _ = graph(root, False)
    src = sorted(m for m in mods_all if m == "sqlglot" or m.startswith("sqlglot."))
    tests = sorted(m for m, f in mods_all.items() if os.path.basename(f).startswith("test_"))
    res["source_modules"] = len(src); res["test_files"] = len(tests)
    for variant, tl in (("static_all_imports", False), ("static_toplevel_runtime_imports", True)):
        _, imp = graph(root, tl)
        fr = {t: len([m for m in closure(t, imp) if m in set(src)]) / len(src) for t in tests}
        every = set(src)
        for t in tests: every &= closure(t, imp)
        res[variant] = {"fraction_of_source_modules_per_test_file": summarize(list(fr.values())),
                        "modules_visible_to_every_test_file": len(every),
                        "fraction_visible_to_every_test_file": round(len(every) / len(src), 4)}
    dyn = {}
    code = ("import importlib,sys;sys.path.insert(0,sys.argv[1]);importlib.import_module(sys.argv[2]);"
            "print(sum(1 for m in sys.modules if m=='sqlglot' or m.startswith('sqlglot.')))")
    for t in tests:
        p = subprocess.run([sys.executable, "-c", code, root, t], capture_output=True, text=True, cwd=root)
        dyn[t] = int(p.stdout.strip()) if p.returncode == 0 and p.stdout.strip() else None
    ok = [v / len(src) for v in dyn.values() if v is not None]
    p = subprocess.run([sys.executable, "-c", code, root, "sqlglot"], capture_output=True, text=True, cwd=root)
    res["dynamic_import_time"] = {"import_sqlglot_only_modules": int(p.stdout.strip()),
                                  "fraction_of_source_modules_per_test_file": summarize(ok),
                                  "failed_imports": [t for t, v in dyn.items() if v is None],
                                  "note": "sys.modules may include sqlglotc/compiled or namespace entries; counted by name prefix only"}
    json.dump(res, open(out, "w"), indent=2); print(json.dumps(res, indent=1))
