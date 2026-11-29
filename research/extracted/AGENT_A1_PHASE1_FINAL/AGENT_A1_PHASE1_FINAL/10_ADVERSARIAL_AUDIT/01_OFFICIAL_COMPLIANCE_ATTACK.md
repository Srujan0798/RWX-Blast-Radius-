# Official Competition Compliance Attack Matrix

Audited against [RWX — Blast Radius](https://www.joinbuilders.org/buildathon/tracks/blast-radius) and [Buildathon Hub](https://www.joinbuilders.org/buildathon) (`SCORING.md` remains `UNKNOWN` until Phase 2).

| Component | Permitted? | Required? | Build-Time? | Runtime? | Network? | Unavailable Pkgs? | Prohibited Info? | Disqualification Risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`eb11aec` Coverage Maps** | Yes (`VERIFIED`) | No | Yes | Read-only | No | Needs `coverage`/`pytest` at build | No | Low (explicitly allowed) |
| **Clean-Room MIT NameRTS** | Yes (`MIT`) | No | Yes | Read-only | No | Stdlib `ast`/`dis` only | No | **HIGH if Apache-2.0 code copied** (`SPECIFICATION VIOLATION`) |
| **Pure-Python `sqlglot` Build** | Yes (`VERIFIED`) | For AST | Yes | No | Build only | No | No | Low (official spec notes `[c]` disables dialect subclassing) |
| **4-Tier Uncertainty Guard** | Yes | Safety | No | Yes | No | Stdlib only | No | **HIGH if Tier 1 skips comment-reading test** |
| **$k^*$ LPT+1-Swap Scheduler** | Yes | For score | No | Yes | No | Stdlib `heapq` | No | **HIGH if `>8` workers or empty `[]` inside `workers`** |
| **JSONL `stdout` Serializer** | Yes | Yes | No | Yes | No | Stdlib `json` | No | **CRITICAL if any log leaks to `stdout` or `>2 MB`** |
| **Patch-to-Failure Lookup** | **NO** | **FORBIDDEN** | **FORBIDDEN** | **FORBIDDEN** | — | — | **YES** | **IMMEDIATE DISQUALIFICATION (`SPECIFICATION VIOLATION`)** |
| **Repo Assets (`<20 MB`)** | Yes | Yes | Yes | Yes | No | No submodules/LFS | No | **HIGH if `cov_bitsets.bin` + git history > 20 MB** |
