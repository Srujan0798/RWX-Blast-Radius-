# BENCHMARK_LEDGER — RWX Blast Radius Sprint

Rule: an experiment's result is trusted only when recorded here with configuration, environment and numbers. No code merges without a justifying entry.

**Environment codes:** MBP = MacBook Pro M4 Pro (drafting only) · PAR = linux/amd64 parity container (2 cores, 4 GB, user nobody, 64 MB /tmp — all scoring measurements must use PAR) · OSL = official leaderboard snapshot.

**Score definition (verified):** total = Σ per commit [busiest worker test seconds + 2·workers] + selector CPU seconds + 300·misses ; middle of 3 runs.

## Entries

| ID | Experiment | Env | Config | Result | Verdict | Evidence |
|---|---|---|---|---|---|---|
| B-000 | E0 scorer parity | PAR | Starter-kit selector, full batch | PENDING | — | target: 1614.1 s ± 2% |
| B-001 | E1 full-suite per-commit cost | PAR | Run all tests per commit, 8 workers | PENDING | — | per-commit table; resolves OV-1 |
| B-002 | E2 coverage map build | PAR | Build-time tracer run, compressed map | PENDING | — | targets: build ≤10 min, repo ≤20 MB, map load <3 s |
| B-003 | E3 selector v1 (T1+T2) | PAR | Budget 6.0 s/commit, k* balancer | PENDING | — | targets: ≤250 s, 0 misses on 30 commits |
| B-004 | E4 selector + T3 on synthetic set | PAR | ≥50 mutation commits | PENDING | — | target: miss rate ≤5% at budget |
| B-005 | E5 batch wall-clock compliance | PAR | Final-like: 4.5-min budget, ~45-commit extrapolation | PENDING | — | targets: <3 min with ≥20% headroom, CPU ≤15 s |
| B-006 | Leaderboard snapshots | OSL | Hourly during sprint | PENDING | — | record score + rank each submission |

## Leaderboard log (OSL)

| Time (UTC) | Best ours (s) | Best field (s) | Notes |
|---|---|---|---|
| (retrieval) 2026-11-21 07:04 | — | 24.7 (field), baseline 1614.1 | 164 teams; practice board |

## Acceptance thresholds (decided in advance — do not move mid-sprint)

- E0: parity within 2% of 1614.1 s.
- E2: build ≤10 min; committed repo ≤20 MB.
- E3: ≤250 s total, 0 misses.
- E4: miss rate ≤5% at budget across ≥50 synthetic commits; per-change-type table recorded.
- E5: batch wall <3 min with ≥20% headroom; selector CPU ≤15 s.

## Gate records

| Gate | Time (IST) | Decision | Evidence |
|---|---|---|---|
| G0 | Sat 14:40 | PENDING | first valid submission |
| G1 | Sat 18:40 | PENDING | B-000, B-001 |
| G2 | Sun 10:40 | PENDING | B-004, council memo #1 |
| G3 | Sun 16:40 | PENDING | B-005, adversarial suite, council memo #2 |
