# P02 Executive Summary: Official Competition Intelligence

**Protocol:** P02 — Official Competition Intelligence
**Agent:** NAMAZU_RESEARCH_01
**Status:** COMPLETE
**Date:** 2026-11-21

## Key Findings

### 1. Competition-Wide Rules
- Eligibility: Any current student, any school, any country. School email required.
- Team size: Up to 2 people, or solo. One person = one team only.
- Tracks: One team can enter multiple tracks. One team can win multiple tracks.
- Tools: Any tools allowed, AI included, unless track says otherwise.
- License: MIT License required for all submissions.
- Pre-existing code: Allowed. Must be named in README.
- Remote participation: Fully permitted.
- Final deadline: Sun 11:00 AM EST (Nov 22, 2026).

### 2. Blast Radius (RWX) — Critical Spec
- 195 teams competing (as of fetch time)
- Baseline: 1614.1s (run all tests, 3 workers)
- Best practice: 138.1s (team "fortnite pirate token")
- Top 5 spread: 138.1s to 153.7s (15.6-second gap)
- Scoring: busiest_worker_seconds + 2*num_workers + 300*misses + CPU_seconds; middle of 3 runs
- Runtime: 2 CPU, 4 GB RAM, no network, 3 min batch (4.5 min final)
- Repo limit: 20 MB. No submodules, no LFS.
- Build: 4 CPU, 8 GB RAM, 10 min, network ON
- Key restriction: NO patch-to-failing-test lookup tables. Coverage/import/fixture maps allowed.
- Final: unseen commits, ~1.5x sample size, top 5 rescored 5x each on idle machine

### 3. Shopping Sessions (Databricks) — Critical Spec
- 190 teams competing
- Baseline: 172.00s (PySpark starter)
- Best practice: 0.48s (team "67")
- Top 5 spread: 0.48s to 0.64s (0.16-second gap)
- Scoring: container runtime in seconds, lower wins; median of 3 if under 20s
- Runtime: 8 vCPU, 24 GB RAM, no network, /scratch writable
- Repo limit: 50 MB. No data checked in.
- Build: network ON, 10 min, linux/amd64, max 8 GB image
- Correctness is BINARY: wrong table = 0 points
- Final: ~60M events, 3 min cap per run, top 10 retimed 7x on idle machine
- 36 edge-case fixtures for local validation

### 4. Mech Royale (Builders) — Critical Spec
- 180 teams competing
- Baseline: 1.15 placement points (starter bot)
- Best practice: 5.60 (team "2696")
- Top 5 spread: 5.50 to 5.60 (0.10-point gap)
- Scoring: mean of (16 - place) across matches, higher wins
- Runtime: 1 CPU, 512 MB RAM, no network, read-only /arena, 64 MB /tmp
- Repo limit: 20 MB
- Decision deadline: 50 ms per tick (10 ticks/sec)
- Practice: 48 matches vs 15 coordinated house bots (4 easy, 4 medium, 4 hard, 3 expert)
- Final: top 32 qualify, top 16 advance to 64-match series on NEW seeds
- CRITICAL: Practice bots are coordinated (share vision, never fight each other, hunt player). Final bots are real qualifier bots. Structural mismatch.

### 5. Cross-Track Comparative Insight

| Dimension | Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| Differentiation potential | HIGH (15s top-5 gap) | VERY LOW (0.16s gap) | LOW (0.10pt gap) |
| Correctness penalty | 300s per miss | Binary (all or nothing) | None (scored regardless) |
| Iteration speed | 1/hour (slowest) | 2/hour | 4/hour (fastest) |
| First-place prize | $5,000 | $5,000 | $5,000 |
| Structural risk | Static analysis blind spots | Binary correctness failure | Practice/final mismatch |

### 6. Updated Risk Assessment
- Blast Radius: Static analysis blind spots in sqlglot dynamic dispatch remain the #1 risk. Coverage map safety net is essential.
- Shopping Sessions: Binary correctness + ultra-compressed field means winning requires near-perfect implementation with engine-specific micro-optimization.
- Mech Royale: Practice/final mismatch is a disqualifier-level risk for first place. The 50ms deadline on 1 CPU/512MB is extremely constraining.

### 7. Source Verification Status
- All official track pages: VERIFIED (direct fetch)
- Shopping Sessions rules.md: VERIFIED (direct fetch, complete)
- Mech Royale protocol.md: PARTIALLY VERIFIED (direct fetch, truncated mid-document; key sections 1-5 captured)
- Main buildathon rules: VERIFIED (direct fetch)
- Leaderboard: VERIFIED (direct fetch, live snapshot)
- Status page: VERIFIED (direct fetch, live snapshot)
