# Architecture F — Score-Aware Worker Scheduling

## Separate problem

Selection decides **which** tests run. Scheduling decides **which worker** receives each selected test. Scheduling must preserve the exact selected test set and never duplicate/drop a test.

## Official per-commit cost

For selected tests with rounded millisecond durations `d_i = round(seconds_i × 1000)`, worker `j` has load `L_j = Σ d_i`. After empty worker lists are dropped, let `k` be the number of nonempty workers, `k ≤ 8`.

`C_commit_ms = 0` if `k=0`; otherwise `max_j L_j + 2000k`.

The batch additionally pays total container CPU time across all processes. The worker lists are scoring assignments (virtual bins), not instructions for the submission to launch real test-execution processes. The selector should ordinarily compute these lists without running the assigned test suite. The container CPU term measures the selector program and any child processes it actually launches; build time is not charged.

## Candidate algorithm

For each feasible `k=1..min(8,n_tests)`:
1. Sort tests by descending rounded duration (stable tie break by test number).
2. Assign each test to the currently least-loaded worker (LPT).
3. Compute exact simulated commit cost `max(loads)+2000k`.
4. Also evaluate a simple deterministic greedy/list-order baseline and any low-cost local swaps only if measured.
5. During calibration, measure the selector’s whole-container CPU and validity for each k across the same sample batch. The scoring workers themselves are virtual; do not spawn test-runner processes merely to model the worker lists. Select a policy based on complete score, not makespan alone.

Because CPU is measured for the whole container, `CPU(k)` is an empirical batch-level term, not a per-commit value that can be exactly allocated without a measurement design.

## Continuous lower-bound intuition

If total selected duration is `D` seconds and tests could be split perfectly evenly, ignoring indivisible jobs and CPU, the approximation is `f(k)=D/k+2k`. Its continuous minimum is at `k*=sqrt(D/2)`, clamped to `[1,8]`. This is only a starting heuristic. Actual jobs are indivisible, max load differs from `D/k`, and CPU varies with concurrency.

Approximate adjacent worker-count thresholds under perfectly equal loads and zero extra CPU:

| Choose more workers when D exceeds | Transition |
|---:|---|
| 4 s | 1 → 2 |
| 12 s | 2 → 3 |
| 24 s | 3 → 4 |
| 40 s | 4 → 5 |
| 60 s | 5 → 6 |
| 84 s | 6 → 7 |
| 112 s | 7 → 8 |

These thresholds are algebraic intuition, not a final policy.

## LPT caveat

Classical LPT targets makespan on identical parallel machines. RWX's objective adds a fixed fee per nonempty worker and total container CPU, so “use eight workers” and “LPT is optimal” are both unsupported. Sweep `k=1..8` on the official scorer.
