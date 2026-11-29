#!/usr/bin/env python3
"""Targeted pytest probes on a disposable COPY of the pinned source.

Never mutates the pinned source. Logs land under experiments/agents/a7-h4/pytest/.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

SOURCE = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
WORK = Path("/tmp/a7-validation")
PROBE = WORK / "probe-src"
A7 = Path("/Users/srujansai/Desktop/RWX - Blast Radius/experiments/agents/a7-h4")
PATCHES = A7 / "own_patches"
LOGDIR = A7 / "pytest"

TARGETS = {
    "A7C1": [
        "tests/dialects/test_clickhouse.py::TestClickhouse::test_array_offset",
        "tests/dialects/test_clickhouse.py::TestClickhouse::test_clickhouse",
    ],
    "A7C2": [
        "tests/dialects/test_presto.py::TestPresto::test_presto",
        "tests/dialects/test_postgres.py::TestPostgres::test_array_offset",
        "tests/test_transpile.py::TestTranspile::test_index_offset",
    ],
    "A7C3": [
        "tests/dialects/test_mysql.py::TestMySQL::test_safe_div",
    ],
}
ALL_TARGETS = sorted({t for targets in TARGETS.values() for t in targets})


def run(label: str, targets: list[str]) -> dict:
    env = dict(os.environ, PYTHONHASHSEED="31337", SKIP_INTEGRATION="0")
    cmd = [sys.executable, "-m", "pytest", "-q", "--tb=no", "-rf", "-p", "no:cacheprovider", *targets]
    result = subprocess.run(cmd, cwd=PROBE, env=env, capture_output=True, text=True)
    LOGDIR.mkdir(parents=True, exist_ok=True)
    log = LOGDIR / f"{label}.log"
    log.write_text(f"$ {' '.join(cmd)}\n(rc={result.returncode})\n{result.stdout}\n--- STDERR ---\n{result.stderr}", encoding="utf-8")
    print(f"{label}: rc={result.returncode} log={log}")
    print("  " + " | ".join(line for line in result.stdout.splitlines() if " failed" in line or " passed" in line))
    return {"label": label, "targets": targets, "rc": result.returncode, "log": str(log)}


def main() -> int:
    if not PROBE.exists():
        shutil.copytree(SOURCE, PROBE)
    results = [run("A7_CONTROL_CLEAN", ALL_TARGETS)]
    for mid in sorted(TARGETS):
        subprocess.run(["git", "-C", str(PROBE), "checkout", "--", "."], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(PROBE), "clean", "-fdq"], check=True, capture_output=True)
        patch = PATCHES / f"{mid}.patch"
        applied = subprocess.run(["git", "-C", str(PROBE), "apply", str(patch)], capture_output=True, text=True)
        if applied.returncode != 0:
            raise RuntimeError(f"git apply failed for {mid}: {applied.stderr}")
        results.append(run(mid, TARGETS[mid]))
    subprocess.run(["git", "-C", str(PROBE), "checkout", "--", "."], check=True, capture_output=True)
    (A7 / "probe_pytest_results.json").write_text(__import__("json").dumps(results, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
