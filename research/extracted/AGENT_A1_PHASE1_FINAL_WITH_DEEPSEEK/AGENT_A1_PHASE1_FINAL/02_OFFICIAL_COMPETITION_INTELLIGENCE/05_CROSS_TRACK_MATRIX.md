# Cross-track technical specification matrix

**Purpose:** technical comparison only. This is not a track scorecard or recommendation. All values come from official text sources; source IDs are in `SOURCE_REGISTER.csv` and detailed traceability in `10_SOURCE_TRACEABILITY.csv`.

| Category | RWX — Blast Radius | Shopping Sessions | Mech Royale | Critical constraint / failure consequence |
|---|---|---|---|---|
| Problem | Patch-to-test selection + worker partitioning | Exact event cleanup, identity join, sessionization, attribution, daily Parquet | Real-time autonomous bot for one mech | Different domains; not interchangeable implementation work |
| Core input | Unified diffs against pinned sqlglot + tests.json | Variable partitioned CSVs, products/campaigns, manifest | `hello` plus partial `obs` messages and static map | Data/model context differs per track |
| Output | One JSON line per commit; `workers` lists | Two Parquet table directories | `ready` then one JSON action per obs and `end` handling | Strict contracts reject invalid output |
| Core correctness | Include every failing test; no patch lookup | All rows and aggregation exactly match rules | Valid protocol, sensible actions; no deterministic target answer | RWX miss +300s; Shopping wrong table no score; Mech late/crash degrades or sits idle |
| Score direction | Lower seconds | Lower seconds | Higher placement points | Do not compare absolute values across tracks |
| Metric | Sum of commit worker-cost + miss penalties + process CPU; median of 3 | Container wall-clock runtime; median under threshold conditions | Mean of 16-place across matches | Metric semantics materially differ |
| Baseline | 1614.1 simulated seconds | 172.00 sec | 1.15 points | Baselines are references, not competitor scores |
| Practice evidence | Local 30-commit sample kit; server feedback gives totals/misses only | Public 1M dev check; hidden ~20M practice | 48 matches vs 15 coordinated house bots | Feedback granularity differs |
| Final dataset / seeds | Unseen commits incl. unseen change kinds, ~1.5× commit count | ~60M newly made events | New seeds in qualification/final | Need generalization, not sample memorization |
| Final repeat | At least top 5 run 5 times on idle machine; median replaces initial | All final 3 runs; fastest 10 retimed 7 times alone | 16 teams in shared 64-match series | Evaluation stability must be considered |
| Tie | Equal practice: earlier; final ≤1 sec behind best grouped and ordered by submit time | Earlier submission | Earlier submission | Early submission time can matter; keep this in mind once correctness/score plateau reached |
| Practice submissions | 1/hour at start (may increase) | 2/hour | 4/hour | Rejected submissions consume hourly quota |
| CPU | 2 cores runtime; 4 cores build | 8 pinned vCPU (hyperthreads) | 1 CPU | Local M4 performance not directly predictive |
| RAM | 4 GB runtime; 8 GB build | 24 GB, no swap | 512 MB | Mech has tightest memory budget |
| Runtime limit | 3 min practice batch; 4.5 min final batch | 5 min practice max (and ≤2× baseline); 3 min each final run | 50 ms per observation; 20s hello budget | Different time scales and scoring clocks |
| Network | Build allowed under constrained download sources; runtime none | Build up to 10 min network; runtime none | Build up to 10 min network; runtime none | Final product cannot depend on online models/APIs |
| Filesystem | Read-only; 64MB /tmp; user nobody | `/data` RO; `/scratch` writable; output+scratch ≤50GB; root RO except 64MB /tmp | Read-only; only 64MB /tmp; map read-only `/arena` | Runtime storage architecture is critical |
| Processes | ≤256 | ≤4,096 processes/threads | ≤128 processes/threads | No uncontrolled local concurrency |
| Image / architecture | Dockerfile; no stated image size in page; repo ≤20MB | linux/amd64; image ≤8GB; repo ≤50MB | linux/amd64; repo ≤20MB | Apple Silicon local environment requires compatible packaging/testing |
| Public repository | Yes; root Dockerfile; keep public and submitted commits available | Same; no data checked in | Same | Public source/commit reproducibility required |
| AI allowed | Any amount | Any amount | Any | Use AI development-time; submitted runtime stays offline |
| Code/license | Pre-existing code and open-source libs allowed, name in README; new build MIT | Same global rule | Same global rule | Check dependencies and pre-existing modules for MIT compatibility |
| Unique fairness rule | No patch-to-failure lookup; baseline coverage/import/fixture maps allowed; no sharing between teams | Rules file supersedes starter where conflict | Bot must use official protocol, checker and runtime | RWX has explicit memorization ban; Shopping has exact algorithmic semantics; Mech protocol is formal |
| Final format | Public GitHub repo + Dockerfile, chosen commit | Public GitHub repo + Dockerfile, chosen commit | Public GitHub repo + Dockerfile, chosen commit | Must keep exact commit fetchable/buildable |
| Listed team count at snapshot | 195 | 189 | 183 | Snapshot only, timestamp 2026-11-21; volatile. Deep leader/score analysis belongs P03. |

## Selection-relevant structural distinction (not a recommendation)

- RWX is a conservative recall-sensitive optimization: a missed failing test has a fixed 300-second penalty, while more tests and workers consume test time and worker startup cost. False negatives and cost of broad selection must be handled explicitly.
- Shopping Sessions is an exactness-gated performance problem: any wrong table, crash or exceeded resource/time limit stops scoring. A pipeline must satisfy complicated data semantics before performance matters.
- Mech Royale is a stochastic competitive-control problem: the product is a single autonomous policy under a hard 50 ms loop. Conformance only proves protocol/timing behavior; match results are the strategic metric.

No candidate is scored or selected in P02.
