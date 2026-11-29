"""Evaluate ast_dialect_tests narrowing hypotheses for the v26 candidate.

Read-only against the repo root and pinned source. Loads the candidate's own
src package and map, then for each hypothesis:
  1. computes the local sample simulated seconds (score.py-equivalent),
  2. checks M01 (#563, #617) and A7C1/C2/C3 required failing-test selection.

Usage:
  python3 build/eval_hypotheses.py [--json /tmp/v26-eval.json]
"""

from __future__ import annotations

import argparse
import ast
import collections
import importlib
import json
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAND = HERE.parent
ROOT = CAND.parent.parent.parent
SOURCE = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")

sys.path.insert(0, str(CAND))
for _name in list(sys.modules):
    if _name == "src" or _name.startswith("src."):
        del sys.modules[_name]

from src.coverage_selector import CoverageSelector
from src.input_validator import TestMetadata
from src.patch_parser import parse_all_patches
from src.changeset import build_all_changesets

DOCS = json.loads((CAND / "tests.json").read_text())["tests"]
TESTS = [
    TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"])
    for t in DOCS
]
DURATION = {t["number"]: round(t["seconds"] * 1000) for t in DOCS}
BY_NUMBER = {t.number: t for t in TESTS}
BY_ID = {t.id: t.number for t in TESTS}
MAPDOC = json.loads(zlib.decompress((CAND / "maps" / "maps.json.z").read_bytes()))
TEST_IDS = MAPDOC["test_ids"]
IDX_TO_NUM = {i: BY_ID[tid] for i, tid in enumerate(TEST_IDS) if tid in BY_ID}

FULL_AST = MAPDOC["ast_dialect_tests"]

DIALECTS = {
    p.stem
    for d in ("dialects", "parsers", "generators")
    for p in (SOURCE / "sqlglot" / d).glob("*.py")
    if p.stem != "__init__"
}


def literal_only_map() -> dict[str, list[int]]:
    usage: dict[str, set[int]] = collections.defaultdict(set)
    test_index = {tid: i for i, tid in enumerate(TEST_IDS)}
    tests_by_file: dict[str, list[str]] = collections.defaultdict(list)
    for tid in TEST_IDS:
        tests_by_file[tid.split("::", 1)[0]].append(tid)
    for rel, file_tids in sorted(tests_by_file.items()):
        try:
            tree = ast.parse((SOURCE / rel).read_bytes(), filename=rel)
        except (OSError, SyntaxError, UnicodeDecodeError):
            continue

        class Visitor(ast.NodeVisitor):
            def __init__(self) -> None:
                self.stack: list[str] = []

            def visit_ClassDef(self, node: ast.ClassDef) -> None:
                self.stack.append(node.name)
                self.generic_visit(node)
                self.stack.pop()

            def _fn(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
                tid = f"{rel}::{'::'.join([*self.stack, node.name])}"
                index = test_index.get(tid)
                if index is not None:
                    for child in ast.walk(node):
                        if (
                            isinstance(child, ast.Constant)
                            and isinstance(child.value, str)
                            and child.value.lower() in DIALECTS
                        ):
                            usage[child.value.lower()].add(index)
                self.stack.append(node.name)
                self.generic_visit(node)
                self.stack.pop()

            visit_FunctionDef = _fn
            visit_AsyncFunctionDef = _fn

        Visitor().visit(tree)
    return {k: sorted(v) for k, v in sorted(usage.items())}


LIT_ONLY = literal_only_map()

HYPOTHESES = ("H0", "H1", "H1b", "H2", "H3", "H3b", "H4", "H1b_H2", "H1b_H2_H3b")


def transform_map(hyp: str, ast_map: dict[str, list[int]]) -> dict[str, list[int]]:
    def numbers(stem: str) -> list[int]:
        return [IDX_TO_NUM[i] for i in ast_map.get(stem, []) if i in IDX_TO_NUM]

    def keep(stem: str, pred) -> list[int]:
        kept_nums = [n for n in numbers(stem) if pred(BY_NUMBER[n])]
        kept_set = set(kept_nums)
        return [i for i in ast_map.get(stem, []) if i in IDX_TO_NUM and IDX_TO_NUM[i] in kept_set]

    if hyp in ("H0", "H3", "H3b"):
        return ast_map
    if hyp == "H1":
        return {s: keep(s, lambda t: t.file.startswith("tests/dialects/")) for s in ast_map}
    if hyp in ("H1b", "H1b_H2", "H1b_H2_H3b"):
        allowed = lambda t: t.file.startswith("tests/dialects/") or t.file == "tests/test_transpile.py"
        base = LIT_ONLY if "H2" in hyp else ast_map
        return {
            s: [i for i in base.get(s, []) if i in IDX_TO_NUM and allowed(BY_NUMBER[IDX_TO_NUM[i]])]
            for s in base
        }
    if hyp == "H2":
        return LIT_ONLY
    if hyp == "H4":
        contract = {
            "tests/test_transpile.py",
            "tests/dialects/test_dialect.py",
            "tests/test_expressions.py",
        }
        return {
            s: keep(s, lambda t: t.file.split("/")[-1] == f"test_{s}.py" or t.file in contract)
            for s in ast_map
        }
    raise ValueError(hyp)


NON_LITERAL_NODES = (
    ast.Call, ast.Lambda, ast.ListComp, ast.DictComp, ast.SetComp,
    ast.GeneratorExp, ast.Subscript, ast.Await, ast.Yield, ast.YieldFrom,
    ast.IfExp, ast.NamedExpr, ast.BoolOp, ast.Compare, ast.JoinedStr,
)


def is_literal_value(value: ast.AST | None) -> bool:
    if value is None:
        return False
    return not any(isinstance(node, NON_LITERAL_NODES) for node in ast.walk(value))


def class_constant_changed(analysis, literal_only: bool = False) -> bool:
    if analysis is None or analysis.pre_ast is None or analysis.post_ast is None:
        return False

    def class_assigns(tree: ast.AST) -> dict[tuple[str, ...], str]:
        found: dict[tuple[str, ...], str] = {}

        def walk(node: ast.AST, classes: tuple[str, ...]) -> None:
            for child in ast.iter_child_nodes(node):
                if isinstance(child, ast.ClassDef):
                    walk(child, (*classes, child.name))
                elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                else:
                    if isinstance(child, ast.Assign):
                        for target in child.targets:
                            if isinstance(target, ast.Name) and (
                                not literal_only or is_literal_value(child.value)
                            ):
                                found[(*classes, target.id)] = ast.dump(child.value)
                    elif isinstance(child, ast.AnnAssign) and isinstance(child.target, ast.Name):
                        if not literal_only or is_literal_value(child.value):
                            found[(*classes, child.target.id)] = (
                                ast.dump(child.value) if child.value else ""
                            )
                    walk(child, classes)

        walk(tree, ())
        return found

    pre = class_assigns(analysis.pre_ast)
    post = class_assigns(analysis.post_ast)
    return pre != post


def make_selector(hyp: str) -> CoverageSelector:
    selector = CoverageSelector(TESTS, CAND / "maps" / "maps.json.z", SOURCE)
    selector.ast_dialect_tests = transform_map(hyp, FULL_AST)
    if hyp.endswith("H3") or hyp.endswith("H3b"):
        literal_only = hyp.endswith("H3b")
        original_select = selector.select_tests

        def gated_select(changeset):
            from src.change_analysis import analyze_change
            from src.patch_parser import FileOperation, Patch

            patch = Patch(
                commit_id=changeset.commit_id,
                file_changes=[changeset.file_changes[p] for p in sorted(changeset.file_changes)],
                parse_errors=list(changeset.parse_errors),
            )
            analysis = analyze_change(patch, SOURCE)
            analyses = {item.path: item for item in analysis.file_analyses}
            suppressed = {}
            for path, change in changeset.file_changes.items():
                parts = Path(path).parts
                dialectish = (
                    change.operation == FileOperation.MODIFIED
                    and len(parts) == 3
                    and parts[0] == "sqlglot"
                    and parts[1] in {"dialects", "parsers", "generators"}
                )
                if dialectish and not class_constant_changed(analyses.get(path), literal_only):
                    stem = Path(path).stem
                    suppressed[stem] = selector.ast_dialect_tests.get(stem, [])
            for stem in suppressed:
                selector.ast_dialect_tests[stem] = []
            try:
                return original_select(changeset)
            finally:
                for stem, value in suppressed.items():
                    selector.ast_dialect_tests[stem] = value

        selector.select_tests = gated_select
    return selector


def local_score(hyp: str):
    from src.worker_scheduler import WorkerScheduler

    selector = make_selector(hyp)
    scheduler = WorkerScheduler(TESTS)
    cs = build_all_changesets(parse_all_patches(ROOT / "evaluation" / "sample" / "commits"))
    total = 0
    per_commit = {}
    for cid in sorted(cs):
        decision = selector.select_tests(cs[cid])
        assignment = scheduler.schedule(decision.selected_test_numbers)
        workers = [w for w in assignment.workers if w]
        loads = [sum(DURATION[n] for n in w) for w in workers]
        cost = (max(loads) if loads else 0) + 2000 * len(workers)
        total += cost
        per_commit[cid] = cost
    return total / 1000, per_commit


MUT_REQUIRED = {
    "M01": {563, 617},
    "A7C1": {91},
    "A7C2": {563, 1601},
    "A7C3": {476},
}
PATCHES = {
    "M01": ROOT / "experiments/agents/agent7/artifacts/patches/M01.patch",
    "A7C1": ROOT / "experiments/agents/a7-h4/own_patches/A7C1.patch",
    "A7C2": ROOT / "experiments/agents/a7-h4/own_patches/A7C2.patch",
    "A7C3": ROOT / "experiments/agents/a7-h4/own_patches/A7C3.patch",
}


def mutation_checks(hyp: str):
    selector = make_selector(hyp)
    results = {}
    patch_dir = Path("/tmp/v26-mutation-patches")
    patch_dir.mkdir(parents=True, exist_ok=True)
    for name, path in PATCHES.items():
        (patch_dir / f"{name}.patch").write_bytes(path.read_bytes())
    cs = build_all_changesets(parse_all_patches(patch_dir))
    for name in PATCHES:
        decision = selector.select_tests(cs[name])
        selected = set(decision.selected_test_numbers)
        required = MUT_REQUIRED[name]
        missing = sorted(required - selected)
        results[name] = {
            "required": sorted(required),
            "selected_count": len(selected),
            "missing": missing,
            "ok": not missing,
        }
    return results


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="/tmp/v26-eval.json")
    args = ap.parse_args()
    report = {}
    for hyp in HYPOTHESES:
        score, per_commit = local_score(hyp)
        muts = mutation_checks(hyp)
        ok = all(m["ok"] for m in muts.values())
        report[hyp] = {
            "score_seconds": round(score, 3),
            "selected_savings_seconds": round(129.178 - score, 3),
            "mutations": muts,
            "all_mutations_ok": ok,
            "verdict": "PASS" if ok and score < 129.178 else "REJECT",
            "sample_dialect_commits": {k: per_commit[k] for k in ("4d63", "535z", "6ze8", "gbav")},
        }
        print(f"{hyp:10s} score={score:8.3f}s savings={129.178 - score:7.3f}s muts_ok={ok} verdict={report[hyp]['verdict']}")
        for name, m in muts.items():
            print(f"    {name:5} sel={m['selected_count']:4} missing={m['missing']}")
    Path(args.json).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("json:", args.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
