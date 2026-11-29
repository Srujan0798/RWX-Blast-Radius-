"""E-P7-2: anatomy of the 30 sample patches + aggregate structure of the sample answers.

Part A (patches + pinned source, no answers): for every changed pre-image line, classify the
enclosing Python scope at eb11aec with the stdlib `ast` module:
  function_body | class_body (non-def statements: tables, attributes) | module_level |
  docstring | comment_or_blank | non_python (fixtures, other files).
Pure insertions are anchored to the pre-image line the hunk inserts after.
Part B (answers, AGGREGATE ONLY): failing-set sizes, oracle cost, heavy-test participation,
whole-file failures. No per-commit failing list is written (the dossier must not contain a
patch -> failing-tests table, D-08 / 08/06 P1-P3).

Usage: python3 e_p7_2_patch_anatomy.py /tmp/br/kit/sample /tmp/br/sq > ../evidence/E-P7-2_patch_anatomy.json
Read-only (`git show` only). Deterministic. stdlib only.
"""
import ast, json, os, re, subprocess, sys, heapq
from collections import Counter, defaultdict

PIN = "eb11aec4be8cb2122afe713a4816662c3f0fb2fa"
HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def parse_patch(text):
    files, cur = [], None
    old = None
    for line in text.splitlines():
        if line.startswith("diff --git "):
            cur = {"path": line.split(" b/", 1)[1], "old_lines": [], "anchors": [], "added": 0, "removed": 0,
                   "new_file": False, "deleted_file": False, "hunks": 0}
            files.append(cur)
        elif cur is None:
            continue
        elif line.startswith("new file mode"):
            cur["new_file"] = True
        elif line.startswith("deleted file mode"):
            cur["deleted_file"] = True
        elif line.startswith("@@"):
            m = HUNK.match(line)
            old = int(m.group(1))
            cur["hunks"] += 1
            pending_anchor = True
        elif line.startswith("---") or line.startswith("+++") or line.startswith("index "):
            continue
        elif old is not None and line.startswith("-"):
            cur["old_lines"].append(old); cur["removed"] += 1; old += 1
        elif old is not None and line.startswith("+"):
            body = line[1:].strip()
            if body == "" or body.startswith("#"):
                cur.setdefault("added_comment_or_blank", 0)
                cur["added_comment_or_blank"] = cur["added_comment_or_blank"] + 1
            else:
                cur["anchors"].append(max(old - 1, 1))
            cur["added"] += 1
        elif old is not None and (line.startswith(" ") or line == ""):
            old += 1
    return files


def scope_map(src):
    """line -> category for the pinned file."""
    tree = ast.parse(src)
    n = len(src.splitlines())
    cat = ["module_level"] * (n + 2)
    lines = src.splitlines()
    for i, l in enumerate(lines, 1):
        s = l.strip()
        if not s or s.startswith("#"):
            cat[i] = "comment_or_blank"

    def mark(node, label):
        for i in range(node.lineno, (node.end_lineno or node.lineno) + 1):
            if cat[i] != "comment_or_blank":
                cat[i] = label

    def doc(body):
        if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                and isinstance(body[0].value.value, str):
            mark(body[0], "docstring")

    def visit(node, in_class):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef)):
                mark(ch, "function_body")
                doc(ch.body)
            elif isinstance(ch, ast.ClassDef):
                mark(ch, "class_body")
                doc(ch.body)
                visit(ch, True)
            elif isinstance(ch, ast.stmt):
                if in_class:
                    pass  # stays class_body
                visit(ch, in_class) if isinstance(ch, (ast.If, ast.Try, ast.With)) else None
    doc(tree.body)
    visit(tree, False)
    return cat


def classify(path, file_rec, sq):
    if not path.endswith(".py"):
        return Counter({"non_python": len(file_rec["old_lines"]) + len(file_rec["anchors"])})
    if file_rec["new_file"]:
        return Counter({"new_python_file": 1})
    src = subprocess.run(["git", "-C", sq, "show", f"{PIN}:{path}"], capture_output=True, text=True, check=True).stdout
    cat = scope_map(src)
    c = Counter()
    if file_rec.get("added_comment_or_blank"):
        c["comment_or_blank"] += file_rec["added_comment_or_blank"]
    for ln in file_rec["old_lines"] + file_rec["anchors"]:
        c[cat[ln] if ln < len(cat) else "module_level"] += 1
    return c


def ast_identical(sq, patch_path, files):
    """Apply the patch to temp copies of the touched .py files (pure-python hunk replay) and compare ast.dump."""
    res = {}
    text = open(patch_path).read().splitlines()
    i = 0
    cur = None
    hunks = {}
    while i < len(text):
        line = text[i]
        if line.startswith("diff --git "):
            cur = line.split(" b/", 1)[1]; hunks[cur] = []
        elif line.startswith("@@") and cur:
            m = HUNK.match(line); hunks[cur].append([int(m.group(1)), []])
        elif cur and hunks[cur] and (line[:1] in "+- " or line == "") and not line.startswith(("---", "+++")):
            hunks[cur][-1][1].append(line)
        i += 1
    for path, hs in hunks.items():
        if not path.endswith(".py"):
            continue
        try:
            old = subprocess.run(["git", "-C", sq, "show", f"{PIN}:{path}"], capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError:
            res[path] = "new_file"; continue
        ol = old.splitlines()
        new, pos = [], 0
        for start, body in hs:
            new.extend(ol[pos:start - 1]); pos = start - 1
            for b in body:
                tag, content = (b[:1], b[1:]) if b else (" ", "")
                if tag == " ":
                    new.append(ol[pos]); pos += 1
                elif tag == "-":
                    pos += 1
                elif tag == "+":
                    new.append(content)
        new.extend(ol[pos:])
        try:
            res[path] = "AST_IDENTICAL" if ast.dump(ast.parse(old)) == ast.dump(ast.parse("\n".join(new) + "\n")) else "AST_DIFFERENT"
        except SyntaxError:
            res[path] = "NEW_TEXT_SYNTAX_ERROR"
    return res


def area(path):
    if path.startswith("tests/fixtures/"):
        return "test_fixture"
    if path.startswith("tests/"):
        return "test_code"
    if path.startswith("sqlglot/dialects/") or path.startswith("sqlglot/generators/") or path.startswith("sqlglot/parsers/"):
        return "sqlglot_dialect_layer"
    if path.startswith("sqlglot/"):
        return "sqlglot_core"
    return "other"


def lpt_best(durs):
    if not durs:
        return 0
    best = None
    for k in range(1, min(8, len(durs)) + 1):
        loads = [0] * k
        for d in sorted(durs, reverse=True):
            heapq.heapreplace(loads, loads[0] + d)
        c = max(loads) + 2000 * k
        best = c if best is None or c < best else best
    return best


def main(sample, sq):
    commits = sorted(f[:-6] for f in os.listdir(os.path.join(sample, "commits")) if f.endswith(".patch"))
    per = []
    tot_scope, tot_area = Counter(), Counter()
    for cid in commits:
        files = parse_patch(open(os.path.join(sample, "commits", cid + ".patch")).read())
        sc = Counter()
        for f in files:
            sc += classify(f["path"], f, sq)
            tot_area[area(f["path"])] += 1
        tot_scope += sc
        astres = ast_identical(sq, os.path.join(sample, "commits", cid + ".patch"), files)
        has_non_py = any(not f["path"].endswith(".py") for f in files)
        pa = "no_python" if not astres else ("all_identical" if set(astres.values()) == {"AST_IDENTICAL"} else ("some_identical" if "AST_IDENTICAL" in astres.values() else "all_different"))
        per.append({"python_ast": pa, "also_non_python_files": has_non_py,
                    "only_ast_identical_python": pa == "all_identical" and not has_non_py,"files": len(files), "areas": sorted({area(f["path"]) for f in files}),
                    "hunks": sum(f["hunks"] for f in files),
                    "added": sum(f["added"] for f in files), "removed": sum(f["removed"] for f in files),
                    "scopes": dict(sorted(sc.items()))})
    # Part B aggregate answers
    tj = json.load(open(os.path.join(sample, "tests.json")))
    ms = {t["number"]: round(t["seconds"] * 1000) for t in tj["tests"]}
    fileof = {t["number"]: t["file"] for t in tj["tests"]}
    files_n = Counter(fileof.values())
    ans = json.load(open(os.path.join(sample, "answers.json")))["commits"]
    heavy = sorted(ms, key=lambda n: -ms[n])[:5]
    sizes, oracle, kinds = [], [], Counter()
    heavy_hits = Counter()
    whole_file_fail = 0
    fail_files_per_commit = []
    for cid in commits:
        fl = ans[cid]["failing"]
        kinds[ans[cid]["kind"]] += 1
        sizes.append(len(fl))
        oracle.append(lpt_best([ms[n] for n in fl]))
        for h in heavy:
            heavy_hits[h] += h in fl
        ff = Counter(fileof[n] for n in fl)
        fail_files_per_commit.append(len(ff))
        if any(cnt == files_n[f] and cnt > 1 for f, cnt in ff.items()):
            whole_file_fail += 1
    only_ident = [cid for cid, p in zip(commits, per) if p["only_ast_identical_python"]]
    by_profile = defaultdict(lambda: [0, 0])
    for cid, p in zip(commits, per):
        prof = "+".join(sorted(set(p["scopes"]) - {"comment_or_blank"}) or ["comment_or_blank_only"])
        if p["only_ast_identical_python"]:
            prof = "ast_identical_python_only"
        by_profile[prof][0] += 1
        by_profile[prof][1] += bool(ans[cid]["failing"])
    out = {
        "commits": len(commits),
        "part_A_patch_anatomy": {
            "changed_file_areas": dict(sorted(tot_area.items())),
            "changed_line_scopes_total": dict(sorted(tot_scope.items())),
            "commits_touching_class_body": sum("class_body" in p["scopes"] for p in per),
            "commits_touching_module_level": sum("module_level" in p["scopes"] for p in per),
            "commits_touching_only_comment_blank_or_docstring": sum(
                bool(p["scopes"]) and set(p["scopes"]) <= {"comment_or_blank", "docstring"} for p in per),
            "commits_python_ast_all_identical": sum(p["python_ast"] == "all_identical" for p in per),
            "commits_only_ast_identical_python_no_other_files": sum(p["only_ast_identical_python"] for p in per),
            "commits_python_ast_some_identical": sum(p["python_ast"] == "some_identical" for p in per),
            "commits_with_python_change": sum(p["python_ast"] != "no_python" for p in per),
            "commits_with_multiple_files": sum(p["files"] > 1 for p in per),
            "commits_touching_tests_or_fixtures": sum(bool({"test_code", "test_fixture"} & set(p["areas"])) for p in per),
            "per_commit_anatomy_anonymised_sorted": sorted(per, key=lambda p: json.dumps(p, sort_keys=True)),
        },
        "part_B_answers_aggregate_only": {
            "kind_counts": dict(sorted(kinds.items())),
            "empty_failing_sets": sizes.count(0),
            "failing_set_size_sorted": sorted(sizes),
            "failing_test_files_per_commit_sorted": sorted(fail_files_per_commit),
            "oracle_cost_total_s": sum(oracle) / 1000,
            "oracle_cost_per_commit_sorted_s": sorted(o / 1000 for o in oracle),
            "heaviest5_times_in_a_failing_set": {str(h): heavy_hits[h] for h in heavy},
            "commits_where_a_whole_multi_test_file_fails": whole_file_fail,
            "only_ast_identical_python_commits_with_failing_tests": sum(bool(ans[c]["failing"]) for c in only_ident),
            "only_ast_identical_python_commits": len(only_ident),
            "commits_and_breaking_commits_by_changed_scope_profile": {k: {"commits": v[0], "with_failing_tests": v[1]} for k, v in sorted(by_profile.items())},
            "note": "evaluation statistic only; no rule is learned from it (AST identity is computed semantics, R-37/U-P5-07)",
        },
    }
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
