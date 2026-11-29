# Cross-Track Specification Matrix (P02)

| # | Category | RWX — Blast Radius | Databricks — Shopping Sessions | Builders — Mech Royale | Source | Critical Constraint | Failure Consequence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Problem structure | Batch regression test selection & worker packing | High-speed deterministic CSV-to-Parquet ETL | Real-time 10 Hz autonomous battle royale bot | SRC-02..04 | Exact domain rules | 0/penalty score | VERIFIED FACT |
| 2 | Inputs | `/data/commits/*.patch`, `/data/tests.json` | `/data` CSVs (`events`, `clicks`, `links`, etc.) | `stdin` JSONL observations + `/arena` map | SRC-02..04 | Input schemas | Rejected / crash | PARTIAL (`rules/protocol` UNRESOLVED) |
| 3 | Outputs | `stdout` JSONL `{commit, workers}` | `/output/user_daily/` & `campaign_daily/` Parquet | `stdout` JSONL action per tick | SRC-02..04 | Strict format | Run rejected / sitting target | VERIFIED FACT |
| 4 | Core computation | AST/coverage/import graph + LPT packing | SIMD CSV + DSU + sessionization + attribution | Utility/pathfinding/combat policy <50ms | SRC-02..04 | Offline execution | Timeout / OOM | VERIFIED FACT |
| 5 | Scoring metric | Simulated CI seconds (lower wins) | Container runtime seconds (lower wins) | Mean `16 - place` (higher wins) | SRC-02..04 | Exact formula | Ranked below | VERIFIED FACT |
| 6 | Baseline | `1614.1 s` (all tests, 3 workers) | `172.00 s` (PySpark local) | `1.15 pts` (Python starter) | SRC-02..04 | Beat baseline | Non-competitive | VERIFIED FACT |
| 7 | Runtime limit | 3m practice / 4.5m final | 2x base (<=5m) practice / 3m final | 50 ms per tick (~7m match) | SRC-02..04 | Hard timeout | No score / skipped tick | VERIFIED FACT |
| 8 | Memory | 4 GB RAM | 24 GB RAM (no swap) | 512 MB RAM | SRC-02..04 | No swap / OOM kill | Rejected / sitting target | VERIFIED FACT |
| 9 | CPU | 2 CPUs | 8 pinned vCPUs | 1 CPU | SRC-02..04 | Contention / ticks | Slower score / skipped tick | VERIFIED FACT |
| 10 | Storage | Read-only + 64 MB `/tmp` | `/scratch`+`/output` <= 50 GB, 64 MB `/tmp` | Read-only `/arena` + 64 MB `/tmp` | SRC-02..04 | Read-only root | Write error crash | VERIFIED FACT |
| 11 | Build conditions | 4 cores, 8 GB, 10m, network | 10m, network, `<=8 GB` image | 10m, network, pin versions | SRC-02..04 | Rebuilt at final | Build failure = 0 | VERIFIED FACT |
| 12 | Network | None at runtime | None at runtime | None at runtime | SRC-02..04 | Airgapped container | Runtime failure | VERIFIED FACT |
| 13 | Packaging | Public GitHub, Dockerfile, `<=20 MB` | Public GitHub, Dockerfile, `<=50 MB` | Public GitHub, Dockerfile, `<=20 MB` | SRC-02..04 | `linux/amd64` | Rejected | VERIFIED FACT |
| 14 | Practice eval | 30 sample commits; 3 runs (middle) | 1M dev + ~20M hidden; 1 or 3 runs | 48 matches vs 15 coordinated house bots | SRC-02..04 | Variance / hidden | Rejected / noisy | VERIFIED FACT |
| 15 | Final eval | Unseen commits; top 5+ rescored 5x idle | ~60M events 3x; top 10+ retimed 7x idle | Top 32 -> 16-match qual -> top 16 64-match FFA | SRC-02..04 | Unseen shift | Disqualification / loss | VERIFIED FACT |
| 16 | Hidden tests | Unseen `sqlglot` patches & edit types | 3x scale new seed events | New seeds + finalist bots | SRC-02..04 | Generalization | 300s penalty / no score | VERIFIED FACT |
| 17 | Sub frequency | 1 / hr | 2 / hr | 4 / hr | SRC-02..04 | Rejected counts | Burned slot | VERIFIED FACT |
| 18 | Restrictions | No patch-to-failure lookup | Exact row match required | `uid 65534`, `check.py` pass | SRC-02..04 | Compliance | Disqualification | VERIFIED FACT |
| 19 | Tie-breaking | Earlier sub; final `<=1.0 s` ties | Earlier submission | Earlier submission | SRC-01..04 | Timestamp | Lower rank | VERIFIED FACT |
| 20 | Eligibility/Lic | Current student, 1–2ppl, MIT License | Current student, 1–2ppl, MIT License | Current student, 1–2ppl, MIT License | SRC-01 | MIT + school email | Ineligible | VERIFIED FACT |
