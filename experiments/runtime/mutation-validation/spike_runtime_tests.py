#!/usr/bin/env python3
"""Spike: measure CPU cost of running candidate tests at decision time."""

from __future__ import annotations

import json
import os
import re
import resource
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, "/app")
from src.coverage_selector import CoverageSelector
from src.patch_parser import PatchParser
from src.changeset import build_changeset
from src.input_validator import TestMetadata

ART = Path("/artifacts")
SAMPLE = Path("/artifacts/sample")
TESTS = json.loads((ART / "tests.json").read_text())["tests"]
ID_TO_NUM = {test["id"]: test["number"] for test in TESTS}
NUM_TO_ID = {test["number"]: test["id"] for test in TESTS}
DURATION = {test["number"]: int(test["seconds"] * 1000 + 0.5) for test in TESTS}


def fresh_workspace() -> Path:
    work = Path("/tmp/spike")
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    subprocess.run(
        ["tar", "--exclude=.git", "-cf", "-", "."],
        cwd="/app/sqlglot", check=True, stdout=subprocess.PIPE,
    ).stdout
    tar = subprocess.Popen(["tar", "-xf", "-"], cwd=work, stdin=subprocess.PIPE)
    tar.communicate(subprocess.run(
        ["tar", "--exclude=.git", "-cf", "-", "."], cwd="/app/sqlglot", check=True, stdout=subprocess.PIPE
    ).stdout)
    return work


def score_of(numbers: set[int]) -> float:
    if not numbers:
        return 0.0
    durations = sorted((DURATION[n] for n in numbers), reverse=True)
    k = min(8, len(numbers))
    loads = [0] * k
    for duration in durations:
        loads[loads.index(min(loads))] += duration
    return (max(loads) + 2000 * k) / 1000


def main() -> None:
    tests = [TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"]) for t in TESTS]
    selector = CoverageSelector(tests, map_path=Path("/app/maps/maps.json.z"), source_root=Path("/app/sqlglot"))
    results = []
    for commit in sys.argv[1:]:
        patch = SAMPLE / "commits" / f"{commit}.patch"
        changeset = build_changeset(PatchParser().parse_patch_file(patch))
        decision = selector.select_tests(changeset)
        selected = set(decision.selected_test_numbers)
        work = fresh_workspace()
        subprocess.run(["git", "apply", "--unsafe-paths", "-p1", str(patch)], cwd=work, check=True)
        node_ids = [NUM_TO_ID[n] for n in sorted(selected)]
        before = resource.getrusage(resource.RUSAGE_CHILDREN)
        started = time.monotonic()
        env = dict(os.environ, SKIP_INTEGRATION="0", PYTHONHASHSEED="31337", PYTHONPATH=str(work))
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "--tb=no", "-rf", "-p", "no:cacheprovider", *node_ids],
            cwd=work, env=env, capture_output=True, text=True,
        )
        wall = time.monotonic() - started
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
        cpu = (after.ru_utime + after.ru_stime) - (before.ru_utime + before.ru_stime)
        failing = set()
        for line in proc.stdout.splitlines():
            match = re.match(r"^(FAILED|ERROR)\s+(\S+)\s*-", line)
            if match and match.group(2) in ID_TO_NUM:
                failing.add(ID_TO_NUM[match.group(2)])
            subtest = re.match(r"^SUBFAILED\[.*\]\s+(\S+)\s*$", line)
            if subtest and subtest.group(1) in ID_TO_NUM:
                failing.add(ID_TO_NUM[subtest.group(1)])
        result = {
            "commit": commit,
            "candidate_count": len(selected),
            "candidate_simulated_seconds": score_of(selected),
            "failing_ids": sorted(failing),
            "narrowed_simulated_seconds": score_of(failing),
            "cpu_seconds": round(cpu, 3),
            "wall_seconds": round(wall, 2),
            "pytest_returncode": proc.returncode,
        }
        results.append(result)
        print(json.dumps(result), flush=True)
    (ART / "spike_results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
