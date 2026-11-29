"""Ground-truth comparison for the v29 independent mutation battery.

For each mutation:
  1. Parse the full-suite pytest log -> failed/errored node IDs (ground truth).
  2. Map node IDs -> catalog test numbers using ONLY evaluation/sample/tests.json.
  3. Run the FROZEN v26 selector (experiments/candidates/v26-narrow-astdialect,
     imported read-only) on the generated patch.
  4. Compare selected numbers vs actual failing catalog numbers (recall).

No patch IDs, test-number hardcoding, sample answers, or expected outcomes are
used anywhere in selection: the selector input is only the generated patch.
"""

from __future__ import annotations

import ast
import hashlib
import importlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RWX = Path("/Users/srujansai/Desktop/RWX - Blast Radius")
V29 = Path(__file__).resolve().parent.parent
CANDIDATE = RWX / "experiments" / "candidates" / "v26-narrow-astdialect"
SAMPLE = RWX / "evaluation" / "sample"
PINNED = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
EVIDENCE = V29 / "evidence"

FAILED_RE = re.compile(r"^(FAILED|ERROR)\s+(\S+)")


def load_candidate_modules():
    for name in list(sys.modules):
        if name == "src" or name.startswith("src."):
            del sys.modules[name]
    sys.path.insert(0, str(CANDIDATE))
    mods = {
        "coverage_selector": importlib.import_module("src.coverage_selector"),
        "test_selector": importlib.import_module("src.test_selector"),
        "worker_scheduler": importlib.import_module("src.worker_scheduler"),
        "patch_parser": importlib.import_module("src.patch_parser"),
        "changeset": importlib.import_module("src.changeset"),
        "input_validator": importlib.import_module("src.input_validator"),
    }
    return mods


def parse_pytest_log(log_path: Path) -> dict:
    text = log_path.read_text(errors="replace")
    lines = text.splitlines()
    failed_ids, error_ids = [], []
    counts_line = ""
    for ln in lines:
        m = FAILED_RE.match(ln.strip())
        if m:
            (failed_ids if m.group(1) == "FAILED" else error_ids).append(m.group(2))
        if re.search(r"\d+ failed|\d+ passed|\d+ error", ln) and (" in " in ln and ("passed" in ln or "failed" in ln or "error" in ln)):
            counts_line = ln.strip()
    # short summary dedup, keep order
    seen, failed_unique = set(), []
    for nid in failed_ids + error_ids:
        if nid not in seen:
            seen.add(nid)
            failed_unique.append(nid)
    return {
        "counts_line": counts_line,
        "failed_node_ids": failed_unique,
        "n_failed_lines": len(failed_ids),
        "n_error_lines": len(error_ids),
    }


def run_frozen_selector(mods, patch_path: Path, commit_id: str, file_rel: str):
    raw = json.loads((SAMPLE / "tests.json").read_text())["tests"]
    tests = [mods["input_validator"].TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"]) for t in raw]

    with tempfile.TemporaryDirectory() as td:
        (Path(td) / f"{commit_id}.patch").write_text(patch_path.read_text())
        patches = mods["patch_parser"].parse_all_patches(Path(td))
    changesets = mods["changeset"].build_all_changesets(patches)
    selector = mods["CoverageSelector"](tests, CANDIDATE / "maps" / "maps.json.z", PINNED)
    cs = changesets[commit_id]
    decision = selector.select_tests(cs)

    tid = selector.test_ids
    selected_numbers = list(decision.selected_test_numbers)
    selected_ids = sorted(tid[n] for n in selected_numbers)

    # Gate observation for the mutated dialect stem.
    stem = Path(file_rel).stem
    dialect_idx = set(selector.dialect_tests.get(stem, []))
    ast_idx = set(selector.ast_dialect_tests.get(stem, []))
    sel_idx = set(selected_numbers)
    ast_only_excluded = sorted(ast_idx - sel_idx)
    gate = {
        "stem": stem,
        "dialect_tests_n": len(dialect_idx),
        "ast_dialect_tests_n": len(ast_idx),
        "selected_in_dialect_tests": len(dialect_idx & sel_idx),
        "selected_in_ast_dialect_tests": len(ast_idx & sel_idx),
        "ast_dialect_tests_excluded": [tid[i] for i in ast_only_excluded],
        "gate_fired_observed": (not ast_only_excluded) if ast_idx else None,
        "full_fallback": decision.fallback_level is not None and getattr(decision.fallback_level, "name", "") == "FULL",
    }
    return decision, selected_numbers, selected_ids, gate


def gate_expectation(mods, patch_path: Path, file_rel: str):
    """Replicate the gate predicate on pre/post sources for reporting only."""
    cs_mod = mods["changeset"]
    pp_mod = mods["patch_parser"]
    ca_mod = importlib.import_module("src.change_analysis")
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / "m.patch").write_text(patch_path.read_text())
        patches = pp_mod.parse_all_patches(Path(td))
    analysis = ca_mod.analyze_change(patches["m"], PINNED)
    item = next(i for i in analysis.file_analyses if i.path == file_rel)
    cls = mods["coverage_selector"]
    pre = cls._class_literal_constants(item.pre_ast) if item.pre_ast else {}
    post = cls._class_literal_constants(item.post_ast) if item.post_ast else {}
    return pre != post


def main() -> int:
    mods = load_candidate_modules()
    catalog_raw = json.loads((SAMPLE / "tests.json").read_text())["tests"]
    id_to_number = {t["id"]: t["number"] for t in catalog_raw}
    catalog_ids = set(id_to_number)

    specs = json.loads((V29 / "scripts" / "mutations.json").read_text())
    run_ids = ["baseline"] + [s["id"] for s in specs]

    master = {"pinned_commit": "eb11aec4be8cb2122afe713a4816662c3f0fb2fa",
              "candidate": str(CANDIDATE), "catalog": str(SAMPLE / "tests.json"),
              "mutations": []}

    for rid in run_ids:
        log = EVIDENCE / rid / "pytest.log"
        if not log.exists():
            print(f"[skip] {rid}: no pytest.log")
            continue
        parsed = parse_pytest_log(log)
        failing = parsed["failed_node_ids"]
        mapped = sorted({id_to_number[n] for n in failing if n in id_to_number})
        unmapped = sorted(n for n in failing if n not in catalog_ids)

        entry = {
            "id": rid,
            "pytest_log": str(log),
            "counts_line": parsed["counts_line"],
            "failing_node_ids": failing,
            "failing_catalog_numbers": mapped,
            "unmapped_node_ids": unmapped,
        }

        if rid != "baseline":
            spec = next(s for s in specs if s["id"] == rid)
            patch = EVIDENCE / rid / "mutation.patch"
            decision, selected_numbers, selected_ids, gate = run_frozen_selector(mods, patch, rid, spec["file"])
            expected = gate_expectation(mods, patch, spec["file"])
            missing = sorted(set(mapped) - set(selected_numbers))
            if missing:
                verdict = "MISS"
            elif not mapped:
                verdict = "NO_CATALOG_FAILURE"
            else:
                verdict = "PASS"
            entry.update({
                "kind": spec["kind"],
                "symbol": spec["symbol"],
                "file": spec["file"],
                "patch_sha256": hashlib.sha256(patch.read_bytes()).hexdigest(),
                "selection": {
                    "analysis_status": decision.analysis_status,
                    "uncertainty": getattr(decision.uncertainty_level, "name", None),
                    "fallback": getattr(decision.fallback_level, "name", None),
                    "selected_count": len(selected_numbers),
                    "selected_numbers": selected_numbers,
                    "selected_ids": selected_ids,
                },
                "gate_observed": gate,
                "gate_literal_map_changed": expected,
                "missing_catalog_numbers": missing,
                "verdict": verdict,
            })
        (EVIDENCE / rid / "analysis.json").write_text(json.dumps(entry, indent=2))
        master["mutations"].append(entry)
        miss = entry.get("missing_catalog_numbers")
        print(f"[{rid}] {entry['counts_line']} | mapped={len(mapped)} unmapped={len(unmapped)}"
              + (f" verdict={entry['verdict']} missing={miss}" if rid != "baseline" else ""))

    (EVIDENCE / "evidence.json").write_text(json.dumps(master, indent=2))
    print("wrote", EVIDENCE / "evidence.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
