"""E-P8-1: size and load/query cost of candidate coverage-map formats, measured from the P05 coverage DB.

Prototype measurement only (not product code). Inputs (read-only):
  argv[1] coverage.py 7.17.4 SQLite DB produced in P05 (dynamic_context = test_function) — /tmp/br/cov.db
  argv[2] sample tests.json (kit, read as data)
  argv[3] pinned sqlglot checkout (for AST function spans) — /tmp/br/sq
Outputs JSON on stdout: context→test-id match rate, key counts, unique bitsets at line and function granularity,
serialized sizes (JSON, binary, zlib), and decode / query CPU in this sandbox (NOT the grader; Python version recorded).
"""
import ast, json, os, sqlite3, struct, sys, time, zlib
from collections import defaultdict

try:
    from coverage.numbits import numbits_to_nums
except ImportError:  # minimal re-implementation of coverage's numbits format (bit i set => line i)
    def numbits_to_nums(nb):
        out = []
        for i, b in enumerate(nb):
            for j in range(8):
                if b & (1 << j):
                    out.append(i * 8 + j)
        return out


def cpu():
    t = os.times()
    return t.user + t.system


def ctx_to_id(ctx):
    parts = ctx.split(".")
    # find the module boundary: last part starting with "test_" before a class name (Capitalised)
    for i in range(len(parts) - 1, 0, -1):
        if parts[i].startswith("test_") and i + 1 < len(parts) and parts[i + 1][:1].isupper():
            return "/".join(parts[: i + 1]) + ".py::" + "::".join(parts[i + 1:])
    return None


def main(db, tests_json, src):
    tj = json.load(open(tests_json))
    ids = {t["id"]: t["number"] for t in tj["tests"]}
    n_tests = len(tj["tests"])
    c = sqlite3.connect(db)
    files = {fid: path for fid, path in c.execute("select id, path from file")}
    ctxs = {cid: name for cid, name in c.execute("select id, context from context")}
    ctx_num = {}
    unmatched = []
    for cid, name in ctxs.items():
        if name == "":
            continue
        tid = ctx_to_id(name)
        if tid in ids:
            ctx_num[cid] = ids[tid]
        else:
            unmatched.append(name)
    line_tests = defaultdict(int)  # (relpath, line) -> python int bitset over test numbers
    empty_ctx_lines = 0
    for fid, cid, nb in c.execute("select file_id, context_id, numbits from line_bits"):
        path = files[fid]
        if "/sqlglot/" not in path or "/tests/" in path:
            continue
        rel = path.split("/tmp/br/sq/", 1)[-1]
        if cid not in ctx_num:
            if ctxs[cid] == "":
                empty_ctx_lines += len(numbits_to_nums(nb))
            continue
        bit = 1 << ctx_num[cid]
        for ln in numbits_to_nums(nb):
            line_tests[(rel, ln)] |= bit
    keys = len(line_tests)
    uniq = {}
    for v in line_tests.values():
        uniq.setdefault(v, len(uniq))
    # function granularity: union over the innermost def span containing the line
    spans = {}
    for rel in {k[0] for k in line_tests}:
        p = os.path.join(src, rel)
        if not os.path.exists(p):
            continue
        tree = ast.parse(open(p, "rb").read())
        sp = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                sp.append((node.lineno, node.end_lineno, node.name))
        sp.sort(key=lambda s: (s[0], -s[1]))
        spans[rel] = sp
    func_tests = defaultdict(int)
    for (rel, ln), v in line_tests.items():
        best = None
        for a, b, nm in spans.get(rel, ()):
            if a <= ln <= b and (best is None or b - a < best[1] - best[0]):
                best = (a, b, nm)
        func_tests[(rel, best[0] if best else 0)] |= v
    funiq = len(set(func_tests.values()))
    # serialisations of the line map
    nbytes = (n_tests + 7) // 8
    t0 = cpu()
    js = json.dumps({f"{r}:{l}": [i for i in range(n_tests) if v >> i & 1] for (r, l), v in line_tests.items()},
                    separators=(",", ":")).encode()
    t_json_build = cpu() - t0
    # binary: bitset table (uniq × nbytes) + per-file sorted (line:uint32, bitset_id:uint32) arrays
    table = b"".join(v.to_bytes(nbytes, "little") for v, _ in sorted(uniq.items(), key=lambda kv: kv[1]))
    per_file = defaultdict(list)
    for (r, l), v in line_tests.items():
        per_file[r].append((l, uniq[v]))
    blob_index = {}
    body = bytearray()
    for r in sorted(per_file):
        arr = sorted(per_file[r])
        blob_index[r] = (len(body), len(arr))
        for l, b in arr:
            body += struct.pack("<II", l, b)
    binary = table + bytes(body)
    z = zlib.compress(binary, 9)
    zj = zlib.compress(js, 9)
    # decode cost: decompress + build int bitsets for the table (lazy per-file arrays stay bytes)
    reps = 5
    dec = []
    for _ in range(reps):
        a = cpu()
        raw = zlib.decompress(z)
        tab = [int.from_bytes(raw[i * nbytes:(i + 1) * nbytes], "little") for i in range(len(uniq))]
        dec.append(cpu() - a)
    dec.sort()
    jdec = []
    for _ in range(3):
        a = cpu()
        json.loads(zlib.decompress(zj))
        jdec.append(cpu() - a)
    jdec.sort()
    # query: 100 random-ish changed lines -> union bitset -> list of test numbers
    import random
    rnd = random.Random(0)
    sample = rnd.sample(sorted(line_tests), 100)
    a = cpu()
    for _ in range(10):
        acc = 0
        for k in sample:
            acc |= line_tests[k]
        sel = [i for i in range(n_tests) if acc >> i & 1]
    q = (cpu() - a) / 10
    out = {
        "python": sys.version.split()[0],
        "db": db, "tests_in_json": n_tests,
        "contexts_total": len(ctxs), "contexts_matched_to_tests_json": len(ctx_num),
        "contexts_unmatched_examples": unmatched[:5], "contexts_unmatched_count": len(unmatched),
        "source_files_with_coverage": len({k[0] for k in line_tests}),
        "covered_source_lines_attributed": keys,
        "line_hits_only_in_empty_context_rows": empty_ctx_lines,
        "unique_bitsets_line_level": len(uniq),
        "function_keys": len(func_tests), "unique_bitsets_function_level": funiq,
        "bitset_bytes_each": nbytes,
        "size_json_bytes": len(js), "size_json_zlib9_bytes": len(zj),
        "size_binary_bytes": len(binary), "size_binary_zlib9_bytes": len(z),
        "cpu_s_build_json_sandbox": round(t_json_build, 3),
        "cpu_s_decode_binary_zlib_median": round(dec[reps // 2], 4),
        "cpu_s_decode_json_zlib_median": round(jdec[1], 4),
        "cpu_s_query_100_lines_union_and_expand": round(q, 5),
        "note": "Sandbox x86 CPU, Python version above (the product targets python:3.13-slim amd64). Coverage DB from P05 on 3.14 in /tmp/br/sq. Map shape only; not a validated product map.",
    }
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:4])
