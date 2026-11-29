"""Compare two output JSONL files: exact bytes and per-commit test multiset."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def load(path: Path):
    out = {}
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        tests = sorted(n for w in obj["workers"] for n in w)
        out[obj["commit"]] = tests
    return out


def main():
    a, b = Path(sys.argv[1]), Path(sys.argv[2])
    same_bytes = a.read_bytes() == b.read_bytes()
    A, B = load(a), load(b)
    same_commits = set(A) == set(B)
    diffs = []
    for cid in sorted(set(A) | set(B)):
        if A.get(cid) != B.get(cid):
            diffs.append(cid)
    print(f"files: {a.name} vs {b.name}")
    print(f"byte_identical={same_bytes}")
    print(f"same_commit_set={same_commits} commits={len(A)}/{len(B)}")
    print(f"multiset_diff_commits={len(diffs)}")
    if diffs:
        print("  " + ", ".join(diffs[:30]))
    return 0 if (same_bytes and not diffs) else 1


if __name__ == "__main__":
    sys.exit(main())
