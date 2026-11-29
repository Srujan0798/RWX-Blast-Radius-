#!/usr/bin/env python3
"""A7 independent red-team validation runner.

Read-only on the repo: writes only under /tmp/a7-validation/ and
experiments/agents/a7-h4/. Runs candidate CoverageSelector against the CLEAN
pinned source root; mutation patches are parsed only as /data/commits-style
changesets (in-memory post-image reconstruction by change_analysis), no Docker.
"""

from __future__ import annotations

import argparse
import difflib
import importlib
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

REPO = Path("/Users/srujansai/Desktop/RWX - Blast Radius")
SOURCE_ROOT = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
WORK = Path("/tmp/a7-validation")
DATA = WORK / "a7_data"
COMMITS = DATA / "commits"
OUT = REPO / "experiments/agents/a7-h4"
AGENT7 = REPO / "experiments/agents/agent7/artifacts"
TESTS_JSON = REPO / "tests.json"
MUTS = ["M01", "M03", "M04", "M05", "M11", "M13", "M14"]

CANDIDATES = {
    "v22": {
        "root": WORK / "v22base",
        "map": WORK / "v22base/maps/maps.json.z",
    },
    "v24": {
        "root": REPO / "experiments/candidates/v24-m01-fix",
        "map": REPO / "experiments/candidates/v24-m01-fix/maps/maps.json.z",
    },
}

OWN_MUTATIONS = [
    {
        "id": "A7C1",
        "category": "class_constant_dialect_clickhouse",
        "path": "sqlglot/dialects/clickhouse.py",
        "old": "    INDEX_OFFSET = 1",
        "new": "    INDEX_OFFSET = 0",
        "hypothesis": "clickhouse array indexing changes; likely failures among clickhouse dialect array/index tests",
    },
    {
        "id": "A7C2",
        "category": "class_constant_dialect_presto",
        "path": "sqlglot/dialects/presto.py",
        "old": "    INDEX_OFFSET = 1",
        "new": "    INDEX_OFFSET = 0",
        "hypothesis": "presto array indexing changes; likely failures include test_presto broad dialect test",
    },
    {
        "id": "A7C3",
        "category": "class_constant_dialect_mysql",
        "path": "sqlglot/dialects/mysql.py",
        "old": "    SAFE_DIVISION = True",
        "new": "    SAFE_DIVISION = False",
        "hypothesis": "mysql safe-division semantics change; targeted pytest confirmed test_safe_div failure on a disposable source copy",
    },
]


def load_candidate(name: str, root: Path):
    src = root / "src"
    spec = importlib.util.spec_from_file_location(
        name, src / "__init__.py", submodule_search_locations=[str(src)]
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def parse_failing_tests(log: Path, id2num: dict[str, int]) -> tuple[set[int], list[str]]:
    """Real failing node IDs from recorded pytest logs.

    Greedy SUBFAILED[...] pattern is required: log labels such as
    'SUBFAILED[SELECT col[1] -> presto]' contain nested brackets and are
    mis-parsed by the non-greedy pattern in failing_ids.py.
    """
    failing: set[int] = set()
    unknown: list[str] = []
    for line in log.read_text(errors="replace").splitlines():
        match = re.match(r"^(FAILED|ERROR)\s+(\S+)\s*-", line)
        if match:
            node = match.group(2)
        else:
            sub = re.match(r"^SUBFAILED\[.*\]\s+(\S+)", line)
            node = sub.group(1) if sub else None
        if not node:
            continue
        if node in id2num:
            failing.add(id2num[node])
        else:
            unknown.append(node)
    return failing, sorted(set(unknown))


def stage_single_patch(patch: Path) -> None:
    if COMMITS.exists():
        shutil.rmtree(COMMITS)
    COMMITS.mkdir(parents=True)
    shutil.copy(patch, COMMITS / patch.name)


def make_patch(spec: dict, patch_dir: Path) -> Path:
    path = SOURCE_ROOT / spec["path"]
    original = path.read_text(encoding="utf-8")
    if original.count(spec["old"]) != 1:
        raise ValueError(f"{spec['id']}: anchor not unique in {spec['path']}")
    modified = original.replace(spec["old"], spec["new"])
    diff = "".join(
        difflib.unified_diff(
            original.splitlines(keepends=True),
            modified.splitlines(keepends=True),
            fromfile=f"a/{spec['path']}",
            tofile=f"b/{spec['path']}",
            n=3,
        )
    )
    patch_dir.mkdir(parents=True, exist_ok=True)
    out = patch_dir / f"{spec['id']}.patch"
    out.write_text(f"diff --git a/{spec['path']} b/{spec['path']}\n" + diff, encoding="utf-8")
    return out


def evaluate(candidate: str, patch: Path, mid: str, selector, modules, id2num, num2id) -> dict:
    stage_single_patch(patch)
    patches = modules["patch_parser"].parse_all_patches(COMMITS)
    changesets = modules["changeset"].build_all_changesets(patches)
    cs = changesets[mid]
    decision = selector.select_tests(cs)
    selected = set(decision.selected_test_numbers)

    patch_obj = patches[mid]
    analysis = modules["change_analysis"].analyze_change(patch_obj, SOURCE_ROOT)
    file_info = [
        {
            "path": fa.path,
            "operation": fa.operation.value,
            "apply_status": fa.apply_status.value,
            "ast_identical": fa.ast_identical,
            "structural_changes": fa.structural_changes,
            "apply_errors": fa.apply_errors,
            "parse_errors": fa.parse_errors,
        }
        for fa in analysis.file_analyses
    ]
    return {
        "candidate": candidate,
        "mutation": mid,
        "changed_paths": sorted(cs.get_all_changed_paths()),
        "parse_status": cs.parse_status,
        "analysis_status": decision.analysis_status,
        "fallback_level": str(decision.fallback_level),
        "uncertainty_level": str(decision.uncertainty_level),
        "file_analysis": file_info,
        "selected_count": len(selected),
        "selected_numbers": sorted(selected),
    }


def initialize_data() -> tuple[dict[str, int], dict[int, str]]:
    DATA.mkdir(parents=True, exist_ok=True)
    COMMITS.mkdir(parents=True, exist_ok=True)
    shutil.copy(TESTS_JSON, DATA / "tests.json")
    tests = json.loads(TESTS_JSON.read_text())["tests"]
    return ({t["id"]: t["number"] for t in tests},
            {t["number"]: t["id"] for t in tests})


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidates", nargs="+", choices=sorted(CANDIDATES), default=sorted(CANDIDATES))
    ap.add_argument("--phase", choices=["known", "own", "all"], default="all")
    args = ap.parse_args()

    id2num, num2id = initialize_data()
    stage_single_patch(AGENT7 / "patches" / "M01.patch")
    results: list[dict] = []

    for cand in args.candidates:
        spec = CANDIDATES[cand]
        pkg = load_candidate(f"a7_{cand}", spec["root"])
        mod_names = [
            "input_validator", "patch_parser", "changeset", "change_analysis",
            "coverage_selector", "test_selector",
        ]
        modules = {m: importlib.import_module(f"{pkg.__name__}.{m}") for m in mod_names}
        iv = modules["input_validator"].InputValidator()
        iv.DATA_DIR = DATA
        iv.TESTS_FILE = DATA / "tests.json"
        iv.COMMITS_DIR = COMMITS
        validation = iv.validate_all()
        if not validation.success:
            raise RuntimeError(f"{cand} validation failed: {validation.errors}")
        selector = modules["coverage_selector"].CoverageSelector(
            iv.tests, map_path=spec["map"], source_root=SOURCE_ROOT
        )

        if args.phase in ("known", "all"):
            for mid in MUTS:
                patch = AGENT7 / "patches" / f"{mid}.patch"
                rec = evaluate(cand, patch, mid, selector, modules, id2num, num2id)
                failing, unknown = parse_failing_tests(AGENT7 / "pytest" / f"{mid}.log", id2num)
                missed = sorted(failing - set(rec["selected_numbers"]))
                rec.update({
                    "kind": "known",
                    "real_failing_count": len(failing),
                    "real_failing_ids": [num2id[n] for n in sorted(failing)],
                    "unknown_failing_node_ids": unknown,
                    "selected_failing_count": len(failing & set(rec["selected_numbers"])),
                    "missed_count": len(missed),
                    "missed_numbers": missed,
                    "missed_test_ids": [num2id[n] for n in missed],
                })
                results.append(rec)

        if args.phase in ("own", "all"):
            own_dir = OUT / "own_patches"
            for om in OWN_MUTATIONS:
                patch = make_patch(om, own_dir)
                rec = evaluate(cand, patch, om["id"], selector, modules, id2num, num2id)
                rec.update({
                    "kind": "own_hypothesis",
                    "hypothesis": om["hypothesis"],
                    "patch_path": str(patch),
                    "old": om["old"],
                    "new": om["new"],
                })
                results.append(rec)

    OUT.mkdir(parents=True, exist_ok=True)
    outfile = OUT / f"runner_results_{args.phase}_{'_'.join(args.candidates)}.json"
    outfile.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    for r in results:
        if r["kind"] == "known":
            print(f"{r['candidate']} {r['mutation']}: selected={r['selected_count']} "
                  f"failing={r['real_failing_count']} missed={r['missed_count']} "
                  f"status={r['analysis_status']}")
            for tid in r["missed_test_ids"]:
                print(f"   MISSED {tid}")
        else:
            print(f"{r['candidate']} {r['mutation']}: selected={r['selected_count']} "
                  f"status={r['analysis_status']} changed={r['changed_paths']}")
    print(f"results: {outfile}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
