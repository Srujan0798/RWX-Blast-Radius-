"""E-P4-1 graph cost probe (P04 resource sizing, NOT product code).
Builds, with the stdlib only, (a) a module import graph and (b) a top-level symbol
definition index over a sqlglot checkout, and reports node/edge counts, wall/CPU time and
serialized JSON size. Two runs are compared for determinism (sha256 of the output).
Usage: python graph_cost_probe.py /path/to/sqlglot_checkout out.json
"""
import ast, hashlib, json, os, sys, time

def modname(root, path):
    rel = os.path.relpath(path, root)[:-3].replace(os.sep, ".")
    return rel[:-9] if rel.endswith(".__init__") else rel

def build(root):
    files = []
    for top in ("sqlglot", "tests"):
        for d, _, fs in os.walk(os.path.join(root, top)):
            files += [os.path.join(d, f) for f in fs if f.endswith(".py")]
    files.sort()
    mods = {modname(root, f): f for f in files}
    imp, sym = {}, {}
    for m, f in mods.items():
        tree = ast.parse(open(f, encoding="utf-8").read(), f)
        pkg = m if f.endswith("__init__.py") else m.rpartition(".")[0]
        out = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                base = n.module or ""
                if n.level:
                    p = pkg.split(".")
                    p = p[: len(p) - (n.level - 1)] if n.level > 1 else p
                    base = ".".join(p + ([base] if base else []))
                out.add(base)
                out |= {f"{base}.{a.name}" for a in n.names}
        imp[m] = sorted(t for t in out if t in mods)
        sym[m] = sorted(n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)))
    return {"modules": len(mods), "import_edges": sum(map(len, imp.values())),
            "symbols": sum(map(len, sym.values())), "imports": imp, "symbols_by_module": sym}

if __name__ == "__main__":
    root, out = sys.argv[1], sys.argv[2]
    res = []
    for i in range(2):
        t0, c0 = time.perf_counter(), time.process_time()
        g = build(root)
        blob = json.dumps(g, sort_keys=True, separators=(",", ":")).encode()
        res.append({"run": i + 1, "wall_s": round(time.perf_counter() - t0, 3),
                    "cpu_s": round(time.process_time() - c0, 3), "json_bytes": len(blob),
                    "sha256": hashlib.sha256(blob).hexdigest()})
    summary = {"modules": g["modules"], "import_edges": g["import_edges"], "symbols": g["symbols"],
               "runs": res, "deterministic": res[0]["sha256"] == res[1]["sha256"],
               "python": sys.version.split()[0], "platform": sys.platform, "machine": os.uname().machine}
    json.dump(summary, open(out, "w"), indent=2)
    print(json.dumps(summary, indent=2))
