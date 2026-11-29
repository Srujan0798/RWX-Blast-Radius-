"""E-P5-1 Python dynamic-feature census (P05 research probe, NOT product code).
Counts, with the stdlib `ast` only, constructs in a sqlglot checkout that are known in the
RTS literature to break purely static dependency analysis (reflection, dynamic import,
metaclass registration, decorators, eval/exec, class-level shared tables, module-level
side effects, module __getattr__ lazy loading).
Usage: python e_p5_1_dynamic_census.py /path/to/sqlglot_checkout out.json
"""
import ast, collections, json, os, sys

REFLECT = {"getattr", "setattr", "hasattr", "delattr", "vars", "globals", "locals", "__import__", "eval", "exec", "compile", "type"}

def files(root, top):
    out = []
    for d, _, fs in os.walk(os.path.join(root, top)):
        out += [os.path.join(d, f) for f in fs if f.endswith(".py")]
    return sorted(out)

def census(root, top):
    c = collections.Counter(); deco = collections.Counter(); per_file = {}
    lazy = []; metaclass_users = collections.Counter(); init_subclass = []
    for f in files(root, top):
        rel = os.path.relpath(f, root)
        tree = ast.parse(open(f, encoding="utf-8").read(), f)
        fc = collections.Counter()
        for n in ast.walk(tree):
            if isinstance(n, ast.Call):
                fn = n.func
                name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else None)
                if isinstance(fn, ast.Name) and fn.id in REFLECT:
                    fc["call_" + fn.id] += 1
                if name == "import_module":
                    fc["call_importlib.import_module"] += 1
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                for d in n.decorator_list:
                    t = d.func if isinstance(d, ast.Call) else d
                    nm = ast.unparse(t)
                    deco[nm] += 1; fc["decorated_defs"] += 1
                if isinstance(n, ast.FunctionDef) and n.name == "__init_subclass__":
                    init_subclass.append(rel)
                if isinstance(n, ast.FunctionDef) and n.name in ("__getattr__", "__getattribute__"):
                    fc["def_" + n.name] += 1
            if isinstance(n, ast.ClassDef):
                for kw in n.keywords:
                    if kw.arg == "metaclass":
                        fc["metaclass_kw"] += 1; metaclass_users[ast.unparse(kw.value)] += 1
                for b in n.body:  # class-level tables (NameRTS 'SharedVariable' analogue)
                    if isinstance(b, (ast.Assign, ast.AnnAssign)) and isinstance(b.value, (ast.Dict, ast.Set, ast.List, ast.DictComp, ast.Call, ast.BinOp)):
                        fc["class_level_table_assign"] += 1
        for b in tree.body:  # module-level side effects
            if isinstance(b, ast.Expr) and isinstance(b.value, ast.Call):
                fc["module_level_call_stmt"] += 1
            if isinstance(b, ast.FunctionDef) and b.name == "__getattr__":
                lazy.append(rel)
            if isinstance(b, (ast.Assign, ast.AnnAssign)):
                fc["module_level_assign"] += 1
        per_file[rel] = dict(fc); c.update(fc)
    return {"scope": top, "files": len(per_file), "totals": dict(sorted(c.items())),
            "top_decorators": deco.most_common(15), "metaclasses": dict(metaclass_users),
            "module___getattr___lazy_loaders": lazy, "__init_subclass__defs": init_subclass,
            "top_files_by_reflection_calls": sorted(((k, sum(v.get(x, 0) for x in v if x.startswith("call_"))) for k, v in per_file.items()), key=lambda x: -x[1])[:10]}

if __name__ == "__main__":
    root, out = sys.argv[1], sys.argv[2]
    res = {"python": sys.version.split()[0], "source": census(root, "sqlglot"), "tests": census(root, "tests")}
    json.dump(res, open(out, "w"), indent=2)
    print(json.dumps({k: (v["totals"] if isinstance(v, dict) else v) for k, v in res.items()}, indent=1))
    print("metaclasses", res["source"]["metaclasses"]); print("lazy", res["source"]["module___getattr___lazy_loaders"])
    print("decorators", res["source"]["top_decorators"][:10])
