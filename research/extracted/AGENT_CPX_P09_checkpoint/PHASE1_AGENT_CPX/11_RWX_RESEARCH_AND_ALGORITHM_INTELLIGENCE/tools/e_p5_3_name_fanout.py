"""E-P5-3 name fan-out and unpruned name-propagation probe (P05 research probe, NOT product code).
Independent stdlib re-statement of the *idea* in NameRTS (Wang, Pradel, Liu, ISSTA 2026)
-- no NameRTS code used. Elements = code objects obtained by compile() (never executed):
module bodies, class bodies, functions/methods (recursively, incl. nested/lambdas).
Def edges: name n -> elements that define n (function/class name; module-/class-level
assigned names). Use edges: element -> co_names of its code object (global + attribute
names; locals live in co_varnames and are excluded).
Propagation from a test file = fixed point over Use->Def edges restricted to a visibility
set, WITHOUT critical-function pruning or context matching (i.e. the worst case that NameRTS's
Algorithm 2 is designed to cut). Reports name fan-out, reachable fraction per test file,
graph size, timings.
Usage: python e_p5_3_name_fanout.py /path/to/sqlglot_checkout out.json
"""
import ast, collections, json, os, statistics, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from e_p5_2_eager_import import graph, closure, modname

def code_objects(co, prefix):
    yield co
    for c in co.co_consts:
        if hasattr(c, "co_code"):
            yield from code_objects(c, prefix)

SKIPPED = collections.Counter()

def build(root):
    elems = []  # (id, module, qualname, kind, names)
    defs = collections.defaultdict(set)
    for top in ("sqlglot", "tests"):
        for d, _, fs in os.walk(os.path.join(root, top)):
            for f in sorted(fs):
                if not f.endswith(".py"): continue
                p = os.path.join(d, f); src = open(p, encoding="utf-8").read(); m = modname(root, p)
                co = compile(src, p, "exec", dont_inherit=True)
                tree = ast.parse(src, p)
                assigned_module = {t.id for n in tree.body if isinstance(n, (ast.Assign, ast.AnnAssign))
                                   for t in (n.targets if isinstance(n, ast.Assign) else [n.target]) if isinstance(t, ast.Name)}
                class_assigned = {}
                for n in ast.walk(tree):
                    if isinstance(n, ast.ClassDef):
                        class_assigned[n.name] = {t.id for b in n.body if isinstance(b, (ast.Assign, ast.AnnAssign))
                                                  for t in (b.targets if isinstance(b, ast.Assign) else [b.target]) if isinstance(t, ast.Name)}
                for c in code_objects(co, m):
                    if c.co_name == "__annotate__":  # PEP 649 (3.14+) artefact; absent on the 3.13 target
                        SKIPPED["__annotate__"] += 1; continue
                    i = len(elems); q = c.co_qualname if hasattr(c, "co_qualname") else c.co_name
                    kind = "module" if c.co_name == "<module>" else ("lambda/comp" if c.co_name.startswith("<") else "function_or_class")
                    elems.append((i, m, q, kind, sorted(set(c.co_names))))
                    if kind == "module":
                        for n in assigned_module: defs[n].add(i)
                    elif kind == "function_or_class":
                        defs[c.co_name].add(i)
                        for n in class_assigned.get(c.co_name, ()):  # class body defines its table names
                            defs[n].add(i)
    return elems, defs

def propagate(start_ids, elems, defs, visible_mods):
    seen = set(); todo = list(start_ids); names_seen = set()
    while todo:
        e = todo.pop()
        if e in seen: continue
        seen.add(e)
        for n in elems[e][4]:
            if n in names_seen: continue
            names_seen.add(n)
            for d in defs.get(n, ()):
                if elems[d][1] in visible_mods and d not in seen: todo.append(d)
    return seen

if __name__ == "__main__":
    root, out = sys.argv[1], sys.argv[2]
    t0 = time.perf_counter(); elems, defs = build(root); t_build = time.perf_counter() - t0
    mods, imp_all = graph(root, False)
    src_mods = {m for m in mods if m == "sqlglot" or m.startswith("sqlglot.")}
    src_elems = [e for e in elems if e[1] in src_mods]
    fan = collections.Counter({n: len([d for d in ds if elems[d][1] in src_mods]) for n, ds in defs.items()})
    tests = sorted(m for m, f in mods.items() if os.path.basename(f).startswith("test_"))
    res = {"python": sys.version.split()[0], "elements_total": len(elems), "source_elements": len(src_elems),
           "def_names": len(defs), "skipped_code_objects": dict(SKIPPED), "use_edges": sum(len(e[4]) for e in elems),
           "def_edges": sum(len(v) for v in defs.values()), "build_wall_s": round(t_build, 3),
           "top_fanout_names_in_source": fan.most_common(25),
           "names_with_fanout_ge_10": sum(1 for v in fan.values() if v >= 10),
           "parse_star_methods": sum(1 for e in src_elems if e[2].split(".")[-1].startswith("_parse_")),
           "graph_json_bytes": len(json.dumps({"e": elems, "d": {k: sorted(v) for k, v in defs.items()}}, separators=(",", ":")))}
    by_mod = collections.defaultdict(list)
    for e in elems: by_mod[e[1]].append(e[0])
    for variant in ("visible=static_import_closure", "visible=all_source_modules"):
        fr, times = {}, []
        for t in tests:
            vis = (closure(t, imp_all) | {t}) if variant.startswith("visible=static") else (src_mods | {t})
            t1 = time.perf_counter(); r = propagate(by_mod[t], elems, defs, vis); times.append(time.perf_counter() - t1)
            fr[t] = len([x for x in r if elems[x][1] in src_mods]) / len(src_elems)
        v = list(fr.values())
        res[variant] = {"reachable_source_element_fraction": {"mean": round(statistics.mean(v), 4), "median": round(statistics.median(v), 4),
                        "min": round(min(v), 4), "max": round(max(v), 4)}, "total_propagation_s": round(sum(times), 3)}
    json.dump(res, open(out, "w"), indent=2); print(json.dumps(res, indent=1)[:3000])
