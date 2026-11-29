# Cross-Track Specification Matrix

**Evidence Type:** [VERIFIED FACT] (synthesized from official sources)
**Sources:** SRC-002, SRC-003, SRC-004, SRC-005
**Date:** 2026-11-21

---

## Unified Three-Track Comparison

| Category | RWX — Blast Radius | Databricks — Shopping Sessions | Builders — Mech Royale |
|---|---|---|---|
| **Problem Structure** | Static analysis + test selection | Data pipeline (ETL + aggregation) | Real-time game AI |
| **Core Computation** | Graph traversal + patch analysis | CSV parsing + sessionization + attribution | State evaluation + action selection |
| **Input** | Git patches + tests.json | CSV files (events, clicks, links, products, campaigns) | JSON observations on stdin |
| **Output** | JSON lines (worker assignments) | Parquet tables (user_daily, campaign_daily) | JSON actions on stdout |
| **Scoring Metric** | Simulated CI seconds (lower wins) | Container runtime seconds (lower wins) | Placement points mean (higher wins) |
| **Baseline** | 1614.1 s | 172.00 s | 1.15 placement points |
| **Best Practice** | 138.1 s | 0.48 s | 5.60 placement points |
| **Top-5 Gap** | 15.6 s | 0.16 s | 0.10 points |
| **Teams Competing** | 195 | 190 | 180 |
| **Differentiation Potential** | HIGH | VERY LOW | LOW |
| **Correctness Penalty** | 300s per missed commit | Binary (wrong table = 0) | None (scored regardless) |
| **Iteration Speed** | 1/hour (slowest) | 2/hour | 4/hour (fastest) |
| **First-Place Prize** | $5,000 | $5,000 | $5,000 |
| **Runtime CPU** | 2 cores | 8 vCPUs | 1 CPU |
| **Runtime RAM** | 4 GB | 24 GB | 512 MB |
| **Runtime Network** | None | None | None |
| **Runtime Disk** | Read-only + 64 MB /tmp | Read-only /data + writable /scratch + 64 MB /tmp | Read-only /arena + 64 MB /tmp |
| **Build CPU** | 4 cores | 4 cores | 4 cores |
| **Build RAM** | 8 GB | 8 GB | 8 GB |
| **Build Network** | Yes | Yes | Yes |
| **Build Time** | 10 minutes | 10 minutes | 10 minutes |
| **Architecture** | linux/amd64 | linux/amd64 | linux/amd64 |
| **Repo Size Limit** | 20 MB | 50 MB | 20 MB |
| **Image Size Limit** | Not specified (implied by repo) | 8 GB max | Not specified (implied by repo) |
| **Output Size Limit** | 2 MB stdout | 50 GB /output+/scratch | 64 KiB per stdout line |
| **Submission Frequency** | 1/hour | 2/hour | 4/hour |
| **Practice Evaluation** | 30 sample commits (local) | 1M dev set + hidden practice (~20M) | 48 matches vs house bots |
| **Final Evaluation** | Unseen commits (~1.5x sample) | ~60M events, 3 min cap | 64-match series vs qualifiers |
| **Final Rescoring** | Top 5: 5 runs each on idle machine | Top 10: 7 runs each on idle machine | Series mean alone decides |
| **Hidden Tests** | Unseen commit types | Hidden practice data + 36 fixtures | New seeds, real qualifier bots |
| **Tie-Breaking** | Earlier submission | Earlier submission | Earlier submission |
| **License Required** | MIT | MIT | MIT |
| **Repository** | Public GitHub + Dockerfile | Public GitHub + Dockerfile | Public GitHub + Dockerfile |
| **Pre-existing Code** | Allowed (name in README) | Allowed (name in README) | Allowed (name in README) |
| **AI Tools Allowed** | Yes | Yes | Yes |
| **Structural Risk** | Static analysis blind spots | Binary correctness + compressed field | Practice/final mismatch |

---

## Critical Constraint Comparison

### Most Constraining Runtime
1. **Mech Royale:** 1 CPU, 512 MB RAM, 50ms decision deadline — most restrictive
2. **Blast Radius:** 2 CPU, 4 GB RAM, 3 min batch — moderately restrictive
3. **Shopping Sessions:** 8 vCPU, 24 GB RAM — most generous

### Highest Correctness Stakes
1. **Shopping Sessions:** Binary correctness — wrong table scores 0
2. **Blast Radius:** 300s per miss — severe but survivable with 1 miss
3. **Mech Royale:** No correctness penalty — always scored

### Fastest Iteration
1. **Mech Royale:** 4/hour — fastest feedback loop
2. **Shopping Sessions:** 2/hour
3. **Blast Radius:** 1/hour — slowest feedback loop

### Greatest Differentiation Opportunity
1. **Blast Radius:** 15.6s top-5 gap with 10.7x baseline improvement — room to win
2. **Mech Royale:** 0.10pt gap but near ceiling — hard to differentiate
3. **Shopping Sessions:** 0.16s gap with 358x baseline improvement — field is saturated

### Strongest First-Place Path (Preliminary Assessment)
1. **Blast Radius:** High differentiation potential, manageable correctness risk, our graph engineering strengths apply
2. **Shopping Sessions:** Ultra-compressed field, binary correctness risk, but generous runtime resources
3. **Mech Royale:** Structural mismatch risk, near-ceiling scores, extremely constraining runtime
