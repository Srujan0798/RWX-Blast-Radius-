import json
import re
from pathlib import Path

A = Path("/artifacts")
tests = json.loads((A / "tests.json").read_text())["tests"]
id2num = {t["id"]: t["number"] for t in tests}
num2id = {t["number"]: t["id"] for t in tests}
print("catalog_total_tests", len(tests))
for mid in ["M01", "M03", "M04", "M05", "M11", "M13", "M14"]:
    text = (A / "pytest" / f"{mid}.log").read_text(errors="replace")
    failing, unknown = set(), []
    for line in text.splitlines():
        m = re.match(r"^(FAILED|ERROR)\s+(\S+)\s*-", line)
        if m:
            node = m.group(2)
        else:
            s = re.match(r"^SUBFAILED\[.*\]\s+(\S+)\s*$", line)
            node = s.group(1) if s else None
        if not node:
            continue
        if node in id2num:
            failing.add(id2num[node])
        else:
            unknown.append(node)
    sel = set()
    for line in (A / "selection" / f"{mid}.jsonl").read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            if r["commit"] == mid:
                for w in r["workers"]:
                    sel.update(w)
    ids = sorted(num2id.get(n, str(n)) for n in failing)
    print(f"{mid}: catalog_failing={len(failing)} selected={len(sel)} unknown={sorted(set(unknown))}")
    print(f"  ids={ids}")
