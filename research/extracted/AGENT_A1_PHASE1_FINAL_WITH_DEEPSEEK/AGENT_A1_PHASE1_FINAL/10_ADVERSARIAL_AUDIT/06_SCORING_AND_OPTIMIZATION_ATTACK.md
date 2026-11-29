# P10 — Scoring and Mathematical Optimization Attack

## Exact scoring model

For test `t`, `d_t = round(seconds_t * 1000)` integer milliseconds. For commit `i`, worker `j` load is `L_ij = sum(d_t)`; `k_i` is count of non-empty workers:

- no workers: cost = 0;
- otherwise: `cost_i = max_j(L_ij)/1000 + 2*k_i` seconds;
- `miss_i=1` iff at least one failing test is omitted;
- `simulated = sum(cost_i) + 300*sum(miss_i)`;
- `total = simulated + container_user_cpu_seconds + container_system_cpu_seconds`.

All three runs must be valid; middle total is rounded to 0.1 seconds, halves up. Build time is excluded. The public page lists 1,614.1 simulated seconds for starter run-all-tests/three workers; do not claim it includes selector CPU.

## Selection attack

Narrow selection saves test cost but creates a discontinuous miss risk. The 300-second charge is per commit, not per omitted test. Expected cost `E[makespan + 2k] + 300*P(commit miss)` is a conceptual model only; `P(commit miss)` is unknown. Do not invent probabilities or treat per-test misses as independent.

## Scheduling attack

For a fixed selected set, evaluate `k=1..min(8,n)`. LPT sorts descending duration and assigns the next test to the lightest worker. Classical LPT bounds concern makespan, not the complete RWX `makespan + 2k + CPU` objective. Very small sets may not amortize extra workers; skewed durations may reward them; eight workers are not always best. Real processes spawned by the selector increase charged CPU even though workers are virtual output assignments.

## Required benchmark

Freeze the selected set; compare LPT, stable input-order greedy and round-robin across each k. Record per-worker integer-ms loads, `max(load)+2000*k`, determinism and whole-container CPU. For small cases compare against exact partitioning. Do not call LPT globally optimal.

## Common mathematical errors

- Round each duration to integer ms before summation.
- Empty workers are dropped before worker counting.
- One +300-second penalty per missed commit, not per failing test.
- Build CPU is not charged; runtime CPU is.
- Recorded test seconds are not selector CPU.
- Wall time is a hard runtime check, not a substitute for official CPU accounting.
