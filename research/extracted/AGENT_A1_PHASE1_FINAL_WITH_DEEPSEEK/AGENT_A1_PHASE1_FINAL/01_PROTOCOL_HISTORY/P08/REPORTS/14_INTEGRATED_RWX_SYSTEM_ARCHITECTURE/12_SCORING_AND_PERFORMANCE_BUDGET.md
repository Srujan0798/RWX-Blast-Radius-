# P08 — Scoring and Performance Budget

## Exact score

For commit `i`:

`C_i = B_i / 1000 + 2 k_i + 300 m_i`

`B_i` is busiest virtual worker load in integer ms (zero if no workers), `k_i` is non-empty worker count, and `m_i=1` if at least one failing test is omitted. A miss is per commit, not per omitted test.

`SIMULATED = Σ_i C_i`  
`TOTAL = SIMULATED + CPU_SECONDS`

`CPU_SECONDS = (user_cpu_microseconds + system_cpu_microseconds)/1e6` across every process from start to exit. Build time is not charged. All three runs must be valid; score is their middle total rounded to one decimal, halves up.

## Optimization interaction

- More selected tests can raise makespan but reduce miss risk.
- A miss adds a discontinuous 300s per commit, so selection safety dominates tiny per-test savings.
- More workers can lower makespan but adds 2s per active worker.
- More analysis may reduce selected tests but its own CPU is included across the run.
- A sophisticated graph helps only if simulated savings/robustness outweigh CPU and implementation risk.

Expected-cost reasoning:

`E[C_i] = E[B_i/1000 + 2k_i] + 300 P(m_i=1)`

This is not an empirical model until probabilities are properly calibrated. Do not invent miss probabilities or sum dependent per-test risks naively.

## Official hard limits

| Resource | Build | Runtime |
|---|---:|---:|
| CPU | 4 cores | 2 cores |
| RAM | 8 GB | 4 GB |
| Time | 10 minutes | 3 minutes practice; 4.5 minutes final |
| Network | Allowed only from documented public sources | None |
| Filesystem | Build environment | user `nobody`, `HOME=/tmp`, read-only disk, empty 64 MB `/tmp` |
| Processes | — | ≤256 |
| Repository | — | ≤20 MB |
| Stdout | — | ≤2 MB; strict JSON only |

## Provisional engineering budgets (targets, not observations)

- **Wall time:** target ≤60% of hard cap: ≤108s practice and ≤162s final, reserving 40% headroom.
- **Peak RSS:** provisional target ≤2 GB under official-like runtime.
- **Repository:** target ≤16 MB, leaving 4 MB headroom.
- **Temporary storage:** target zero runtime writes; if needed, ≤8 MB of 64 MB.
- **Processes:** one selector process; no virtual-worker subprocesses.
- **CPU profile allocation target:** startup/map validation 10%; parsing/input binding 15%; impact queries/selection 40%; scheduler 5%; output validation/serialization 5%; reserve 25%. These are profile targets to revise after measurement, not predicted timings.

## Measurements

Per run record simulated seconds, misses, selector CPU, wall time, peak RSS, process count, stdout bytes, repo/image size, map-load, parse, impact, scheduling and validation times. Compare total score after CPU is included.

## Kill condition

Remove/disable any layer that increases total median score, creates an unexplained held-out miss, violates policy, exceeds caps or makes rebuild non-deterministic.
