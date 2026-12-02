# `release/` — what is authoritative

Three things live here. Only the first is the current artifact; the other two are frozen
snapshots kept as history and must not be treated as current.

| Path | What it is | Authoritative? |
|---|---|---|
| `RWX_BLAST_RADIUS_FINAL.zip` | the submission artifact: `src/`, `maps/`, `build/`, `tests/`, `docs/`, `protocols/`, `Dockerfile`, `Makefile`, `score.py`, `tests.json`, `requirements.lock` | **yes** |
| `RWX_BLAST_RADIUS_FINAL.SHA256.txt` | SHA-256 of that zip: `28165a840163d263505f8e00c7927eccccd4fead262930c33a4e12ded3dac3dc` | **yes** |
| `github-v26.pUeCeh/` | frozen checkout of this repository at commit `aa70ec4` ("RWX Blast Radius v26"), kept as the v26 staging copy | no — historical |
| `remote-verify.thimpD/repo/` | frozen checkout of this repository at commit `aa70ec4`, used for a remote-verify run | no — historical |

The two frozen copies still carry the **v26-era** sidecar hash
(`b1a00b5fa9c7f5997f96cd0641e88c7ee10696a8ed56615d3247b30f85c6312d`), which referred to the
v26 zip that has since been replaced by the final artifact above. They are left untouched on
purpose: they are exact copies of a historical commit, and rewriting them would make them
disagree with `aa70ec4`. The current hash lives in the root
`RWX_BLAST_RADIUS_FINAL.SHA256.txt` and in `release/RWX_BLAST_RADIUS_FINAL.SHA256.txt`.

## Verify the current artifact

```sh
cd release
shasum -a 256 -c RWX_BLAST_RADIUS_FINAL.SHA256.txt
unzip -q RWX_BLAST_RADIUS_FINAL.zip -d /tmp/verify
cd /tmp/verify && python3 -m unittest discover -s tests -v   # 95 tests
```

The zip is 1.5 MB, inside the 20 MB repository limit the challenge sets. The full working tree
with all experiments is mirrored byte-for-byte in the release assets of
[`backup-full-2026-11-29`](https://github.com/Srujan0798/RWX-Blast-Radius-/releases/tag/backup-full-2026-11-29)
— see `BACKUP/RESTORE.md`.
