"""Create isolated per-mutation source copies (APFS clones of the pinned
sqlglot repo), apply one generic mutation each, and emit a real unified patch
via git diff against the pinned commit.

The pinned repo is never modified: clones are made with cp -c (copy-on-write).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

V29 = Path(__file__).resolve().parent.parent
PINNED = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
PINNED_COMMIT = "eb11aec4be8cb2122afe713a4816662c3f0fb2fa"
WORKTREES = V29 / "worktrees"
EVIDENCE = V29 / "evidence"


def sh(*args: str, cwd: Path | None = None) -> str:
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{' '.join(args)} failed: {r.stderr.strip()[:400]}")
    return r.stdout


def main() -> int:
    specs = json.loads((V29 / "scripts" / "mutations.json").read_text())

    # Guard: pinned repo must be at the expected commit and clean.
    head = sh("git", "rev-parse", "HEAD", cwd=PINNED).strip()
    dirty = sh("git", "status", "--porcelain", cwd=PINNED).strip()
    assert head == PINNED_COMMIT, f"pinned HEAD {head} != {PINNED_COMMIT}"
    assert not dirty, f"pinned repo dirty before battery:\n{dirty}"

    results = []
    for spec in specs:
        mid = spec["id"]
        dest = WORKTREES / mid
        if dest.exists():
            subprocess.run(["rm", "-rf", dest], check=True)
        cp = subprocess.run(["cp", "-cR", str(PINNED), str(dest)])
        if cp.returncode != 0:
            subprocess.run(["cp", "-R", str(PINNED), str(dest)], check=True)

        target = dest / spec["file"]
        text = target.read_text()
        assert text.count(spec["old"]) == 1, f"{mid}: old string not unique in {spec['file']}"
        target.write_text(text.replace(spec["old"], spec["new"], 1))

        # Real unified patch against the pinned commit.
        diff = sh("git", "diff", "--", spec["file"], cwd=dest)
        assert diff.startswith("diff --git"), f"{mid}: git diff empty"
        status = sh("git", "status", "--porcelain", cwd=dest).splitlines()
        assert status == [f" M {spec['file']}"], f"{mid}: unexpected dirty state {status}"

        ev = EVIDENCE / mid
        ev.mkdir(parents=True, exist_ok=True)
        (ev / "mutation.patch").write_text(diff)

        meta = {
            "id": mid,
            "kind": spec["kind"],
            "symbol": spec["symbol"],
            "file": spec["file"],
            "rationale": spec["rationale"],
            "pinned_commit": PINNED_COMMIT,
            "worktree": str(dest),
            "patch_path": str(ev / "mutation.patch"),
            "patch_sha256": __import__("hashlib").sha256(diff.encode()).hexdigest(),
            "git_status": status,
        }
        (ev / "mutation_meta.json").write_text(json.dumps(meta, indent=2))
        results.append(meta)
        print(f"[ok] {mid}: 1 file modified, patch {len(diff)} bytes")

    dirty_after = sh("git", "status", "--porcelain", cwd=PINNED).strip()
    assert not dirty_after, "pinned repo dirty after battery build!"
    print("pinned repo still clean after build")
    return 0


if __name__ == "__main__":
    sys.exit(main())
