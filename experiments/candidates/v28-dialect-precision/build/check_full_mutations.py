"""Check v28 HG against all recorded real-failing mutations (M01/M03-M14 + A7 probes).

Read-only on root and pinned source. Usage: python3 build/check_full_mutations.py
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAND = HERE.parent
ROOT = CAND.parent.parent.parent
SOURCE = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
sys.path.insert(0, str(CAND))

from src.coverage_selector import CoverageSelector
from src.input_validator import TestMetadata
from src.patch_parser import parse_all_patches
from src.changeset import build_all_changesets

DOCS = json.loads((ROOT / "tests.json").read_text())["tests"]
TESTS = [
    TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"])
    for t in DOCS
]
ID_TO_NUMBER = {t.id: t.number for t in TESTS}

KNOWN = {
    "M01": {563, 617},
    "A7C1": {91},
    "A7C2": {563, 1601},
    "A7C3": {476},
}
PATCHES = {
    "M01": ROOT / "experiments/agents/agent7/artifacts/patches/M01.patch",
    "M03": ROOT / "experiments/agents/agent7/artifacts/patches/M03.patch",
    "M04": ROOT / "experiments/agents/agent7/artifacts/patches/M04.patch",
    "M05": ROOT / "experiments/agents/agent7/artifacts/patches/M05.patch",
    "M11": ROOT / "experiments/agents/agent7/artifacts/patches/M11.patch",
    "M13": ROOT / "experiments/agents/agent7/artifacts/patches/M13.patch",
    "M14": ROOT / "experiments/agents/agent7/artifacts/patches/M14.patch",
    "A7C1": ROOT / "experiments/agents/a7-h4/own_patches/A7C1.patch",
    "A7C2": ROOT / "experiments/agents/a7-h4/own_patches/A7C2.patch",
    "A7C3": ROOT / "experiments/agents/a7-h4/own_patches/A7C3.patch",
}


def main() -> None:
    selector = CoverageSelector(TESTS, CAND / "maps" / "maps.json.z", SOURCE)
    patch_dir = Path("/tmp/v28-full-mutation-patches")
    patch_dir.mkdir(parents=True, exist_ok=True)
    for name, path in PATCHES.items():
        shutil.copy(path, patch_dir / f"{name}.patch")
    changesets = build_all_changesets(parse_all_patches(patch_dir))

    report = {"all_ok": True, "mutations": {}}
    for name in sorted(PATCHES):
        selected = set(selector.select_tests(changesets[name]).selected_test_numbers)
        if name in KNOWN:
            required = KNOWN[name]
            source = "M01/A7 required-test list"
        else:
            record = next(
                r
                for r in json.loads(
                    (ROOT / "experiments/agents/a7-h4/runner_results_all_v22_v24.json").read_text()
                )
                if r["candidate"] == "v24" and r["mutation"] == name
            )
            required = {ID_TO_NUMBER[i] for i in record["real_failing_ids"] if i in ID_TO_NUMBER}
            source = "A7 recorded real pytest failing IDs"
        missing = sorted(required - selected)
        ok = not missing
        report["all_ok"] &= ok
        report["mutations"][name] = {
            "required": sorted(required),
            "required_count": len(required),
            "selected_count": len(selected),
            "missing": missing,
            "ok": ok,
            "source": source,
        }
    (CAND / "evidence/known_mutation_check.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    for name, value in report["mutations"].items():
        print(
            f"{name:5} required={value['required_count']:3} selected={value['selected_count']:4} "
            f"missing={value['missing']} {'OK' if value['ok'] else 'MISS'}"
        )
    print("ALL_OK", report["all_ok"])


if __name__ == "__main__":
    main()
