# Requirements Traceability Table (RWX Blast Radius)

| Req ID | Requirement | Target / Limit | Evidence Class | Source |
| --- | --- | --- | --- | --- |
| RWX-01 | Pinned `sqlglot` commit | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` | VERIFIED FACT | SRC-02 |
| RWX-02 | Worker & output format | `<= 8` workers, JSONL `stdout <= 2 MB` | VERIFIED FACT | SRC-02 |
| RWX-03 | Scoring formula | `busiest + 2*workers + 300*misses + cpu_s` | VERIFIED FACT | SRC-02 |
| RWX-04 | Runtime sandbox | 2 CPU, 4 GB, offline, `nobody`, RO disk, 64MB `/tmp` | VERIFIED FACT | SRC-02 |
| RWX-05 | Repo & build limits | `<= 20 MB` repo, 10m build, no submodules/LFS | VERIFIED FACT | SRC-02 |
| RWX-06 | Anti-memorization rule | No patch-to-failure lookup; `eb11aec` maps OK | VERIFIED FACT | SRC-02 |
| RWX-07 | Exact `tests.json` keys & `SCORING.md` rounding | Inspect in Phase 2 | UNRESOLVED | SRC-06, SRC-07 |
