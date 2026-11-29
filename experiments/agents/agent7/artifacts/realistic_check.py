import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

A = Path("/artifacts")
D = Path("/data")
tests = json.loads((A / "tests.json").read_text())["tests"]
id2num = {t["id"]: t["number"] for t in tests}
num2id = {t["number"]: t["id"] for t in tests}

D.mkdir(parents=True, exist_ok=True)
(D / "tests.json").write_text((A / "tests.json").read_text())
commits = D / "commits"

failing_by_mid = {}
for mid in ["M01", "M03", "M04", "M05", "M11", "M13", "M14"]:
    text = (A / "pytest" / f"{mid}.log").read_text(errors="replace")
    failing = set()
    for line in text.splitlines():
        m = re.match(r"^(FAILED|ERROR)\s+(\S+)\s*-", line)
        if m:
            node = m.group(2)
        else:
            s = re.match(r"^SUBFAILED\[.*\]\s+(\S+)\s*$", line)
            node = s.group(1) if s else None
        if node and node in id2num:
            failing.add(id2num[node])
    failing_by_mid[mid] = failing

print("source_root HEAD:", subprocess.run(["git", "-C", "/app/sqlglot", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip())
print("source_root dirty lines:", len(subprocess.run(["git", "-C", "/app/sqlglot", "status", "--porcelain"], capture_output=True, text=True).stdout.splitlines()))

for mid in ["M01", "M03", "M04", "M05", "M11", "M13", "M14"]:
    shutil.rmtree(commits, ignore_errors=True)
    commits.mkdir(parents=True)
    shutil.copy(A / "patches" / f"{mid}.patch", commits / f"{mid}.patch")
    env = dict(os.environ, PYTHONHASHSEED="31337")
    run = subprocess.run([sys.executable, "-m", "src.main"], cwd="/app", env=env, capture_output=True, text=True)
    selected = set()
    for line in run.stdout.splitlines():
        if line.strip():
            r = json.loads(line)
            if r["commit"] == mid:
                for w in r["workers"]:
                    selected.update(w)
    failing = failing_by_mid[mid]
    missed = sorted(failing - selected)
    print(f"{mid}: rc={run.returncode} selected={len(selected)} failing={len(failing)} missed={len(missed)}")
    if missed:
        print("   MISSED:", [num2id.get(n, str(n)) for n in missed])
