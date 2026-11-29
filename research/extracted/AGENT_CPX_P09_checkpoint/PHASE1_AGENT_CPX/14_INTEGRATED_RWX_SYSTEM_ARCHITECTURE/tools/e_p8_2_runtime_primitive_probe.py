"""E-P8-2: CPU cost of runtime primitives on the 30 kit sample patches (prototype measurement, not product code).

Measures, in this sandbox: tests.json load, reading/splitting all patches into per-file sections, applying hunks in memory
to the pinned pre-image, ast.parse of pre and post images, ast.dump equality, compile() bytecode equality.
Reads only: kit sample (as data) and the read-only pinned checkout. Nothing from the kit is executed.
"""
import ast, json, os, re, sys

def cpu():
    t = os.times(); return t.user + t.system

HUNK = re.compile(rb"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")

def split_files(data):
    files, cur = [], None
    for line in data.split(b"\n"):
        if line.startswith(b"diff --git "):
            cur = {"hdr": line, "lines": []}; files.append(cur)
        elif cur is not None:
            cur["lines"].append(line)
    return files

def path_of(f):
    for l in f["lines"]:
        if l.startswith(b"+++ "):
            p = l[4:].split(b"\t")[0]
            return None if p == b"/dev/null" else p[2:].decode()
    return None

def apply(pre, lines):
    src = pre.split(b"\n"); out = []; i = 0; k = 0
    while k < len(lines):
        m = HUNK.match(lines[k])
        if not m:
            k += 1; continue
        start = int(m.group(1)) - 1
        if m.group(2) == b"0":
            start += 1
        out.extend(src[i:start]); i = start; k += 1
        while k < len(lines) and not lines[k].startswith(b"@@"):
            l = lines[k]
            if l.startswith(b"+"): out.append(l[1:])
            elif l.startswith(b"-"): i += 1
            elif l.startswith(b" "): out.append(l[1:]); i += 1
            elif l.startswith(b"\\"): pass
            k += 1
    out.extend(src[i:])
    return b"\n".join(out)

def main(sample, src):
    a = cpu(); tests = json.load(open(os.path.join(sample, "tests.json")))["tests"]; t_tests = cpu() - a
    pdir = os.path.join(sample, "commits")
    names = sorted(n for n in os.listdir(pdir) if n.endswith(".patch"))
    rows = []; tot = {"read_split": 0.0, "apply": 0.0, "parse": 0.0, "dump_eq": 0.0, "compile": 0.0}
    for n in names:
        a = cpu(); files = split_files(open(os.path.join(pdir, n), "rb").read()); tot["read_split"] += cpu() - a
        r = {"commit": n[:-6], "files": len(files), "py_files": 0, "ast_equal": [], "bytes_parsed": 0}
        for f in files:
            p = path_of(f)
            if not p or not p.endswith(".py") or not os.path.exists(os.path.join(src, p)):
                continue
            pre = open(os.path.join(src, p), "rb").read()
            a = cpu(); post = apply(pre, f["lines"]); tot["apply"] += cpu() - a
            try:
                a = cpu(); t1 = ast.parse(pre); t2 = ast.parse(post); tot["parse"] += cpu() - a
                a = cpu(); eq = ast.dump(t1) == ast.dump(t2); tot["dump_eq"] += cpu() - a
                a = cpu(); c1 = compile(t1, p, "exec"); c2 = compile(t2, p, "exec"); tot["compile"] += cpu() - a
            except SyntaxError:
                eq = "syntax_error"
            r["py_files"] += 1; r["ast_equal"].append(eq); r["bytes_parsed"] += len(pre) + len(post)
        rows.append(r)
    big = max(rows, key=lambda r: r["bytes_parsed"])
    out = {"python": sys.version.split()[0], "commits": len(rows), "tests": len(tests),
           "cpu_s_tests_json_load": round(t_tests, 4),
           "cpu_s_totals_30_commits": {k: round(v, 3) for k, v in tot.items()},
           "cpu_s_total_all_primitives": round(sum(tot.values()) + t_tests, 3),
           "max_bytes_parsed_one_commit": big["bytes_parsed"], "max_commit": big["commit"],
           "ast_equal_commits": sum(1 for r in rows if r["ast_equal"] and all(x is True for x in r["ast_equal"])),
           "syntax_error_files": sum(1 for r in rows for x in r["ast_equal"] if x == "syntax_error"),
           "note": "Sandbox CPU; post-image built by a minimal hunk applier (no fuzz/offset); not the product parser."}
    json.dump(out, sys.stdout, indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
