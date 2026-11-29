# Scoring Optimization — Exact Objective and Decision Economics

## 1. Per-test duration

The official input gives a `seconds` value with three decimal places. The scorer converts each duration to whole milliseconds:

`d_i_ms = round(seconds_i × 1000)`.

All worker load arithmetic is in integer milliseconds.

## 2. Per-commit worker cost

Let `W_cj` be the tests assigned to worker j for commit c, and `L_cj = Σ_{i∈W_cj} d_i_ms`. Empty workers are dropped. Let `k_c` be the remaining number of workers.

`C_c_ms = 0` if `k_c=0`; else `C_c_ms = max_j(L_cj) + 2000k_c`.

The two-second charge is per nonempty worker, not per test. Empty lists do not count. There may be at most eight nonempty workers.

## 3. Miss penalty

Let `S_c = union_j W_cj` and `F_c` be the actual failing test-number set known to the evaluator.

`m_c = 1[F_c \not⊆ S_c]`.

`MissCost_c = 300,000 m_c` milliseconds. This is one penalty per missed commit, regardless of whether one or many failing tests are omitted. The commit's selected-test cost still counts.

## 4. Whole-run cost

`SimulatedSeconds = Σ_c(C_c_ms / 1000) + 300 Σ_c m_c`.

`CPUSeconds = container_user_and_system_CPU_microseconds / 1,000,000`.

`RunTotal = SimulatedSeconds + CPUSeconds`.

CPU is summed across all processes in the container from start to exit. Build time is not charged. CPU cost is a whole-run term, so worker and preprocessing decisions can influence it even when their simulated test cost looks favorable.

## 5. Submission score

The image is run three times and all three runs must be valid. Sort the three run totals; take the middle result. Round to one decimal with halves rounded up according to the official formula. Lower is better; equal scores rank the earlier submission first.

## 6. Selection vs scheduling

**Selection** changes `S_c`, which controls both test-load cost and miss risk.  
**Scheduling** changes the partition of a fixed `S_c` into worker lists, affecting makespan and worker fee; it should not change safety.

A selector must optimize total score, not merely selected test count or test runtime. A scheduler must optimize `max load + 2k + measured CPU impact`, not merely `max load`.

## 7. Risk-adjusted trade-off

For a more aggressive policy, suppose measured test/CPU savings are `Δsave` seconds and the increase in miss probability is `Δp` per commit. The approximate expected benefit condition is:

`Δsave > 300 × Δp + any additional_CPU_seconds`.

This is an analysis identity, not permission to invent `Δp`. Only estimate miss rates from labelled held-out sample commits, report uncertainty and sample size, and avoid overfitting. With a small sample, zero observed misses does not establish zero true risk.

## 8. Worker-count intuition

For total selected duration D, perfectly balanced divisible tests and no CPU overhead, `f(k)=D/k+2k`; derivative gives `k*=sqrt(D/2)`. This is only a lower-bound heuristic. Actual tests are indivisible, there are at most eight workers, and measured CPU changes with k. Evaluate k=1..8 with official scorer.

## 9. Practical consequence

A single 300-second miss penalty is large compared with the best visible P03 practice score snapshot (136.1 seconds); therefore a selective policy that saves some seconds but adds even one miss can lose decisively. That leaderboard value is a historical visible-snapshot observation, not a current final score.

## 10. Compliance checks

Use the official sample answers only in the evaluation harness to compute missed failing tests. Do not ship answers, commit-specific expected failures, patch-to-test maps or edit-kind lookup tables. Use only general baseline-derived artifacts allowed by the rules.
