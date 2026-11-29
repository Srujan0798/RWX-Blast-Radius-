# 01 — Official Optimization Problem Formalization

## 1. Inputs and sets

For each independent patch/commit `i`:

- `T = {0, ..., n-1}`: valid numbered tests from `/data/tests.json`.
- `d_t`: test `t`'s duration in integer milliseconds, `round(seconds_t × 1000)`.
- `x_i`: unified diff for commit `i` against the pinned sqlglot base.
- `F_i ⊆ T`: tests that fail on commit `i` (unknown for unseen final commits).
- `W_i = (W_i1, ..., W_ik)`: ordered list of nonempty worker test sets, after empty workers are dropped.
- `k_i`: number of nonempty workers, `0 ≤ k_i ≤ 8`.
- `L_ij = Σ_{t∈W_ij} d_t`: integer-millisecond load of worker `j`.
- `B_i = max_j L_ij` when `k_i>0`, otherwise `0`.
- `m_i = 1` if at least one failing test is absent from the selected union; otherwise `0`.

Selected set: `S_i = ⋃_j W_ij`. Every selected test must appear exactly once across the workers.

## 2. Exact official score

The official specification defines:

`C_i = B_i / 1000 + 2 k_i + 300 m_i`

where the first term is 0 when no workers are returned.

Across all commits:

`SIMULATED = Σ_i C_i`

`TOTAL_RUN = SIMULATED + CPU_SECONDS`

`CPU_SECONDS = (user CPU microseconds + system CPU microseconds) / 1,000,000`

CPU is measured for every process in the submitted container from start to exit. It is a whole-run cost, not a separate per-worker runtime charge. The build is not charged as run CPU.

The image is executed three times; all three must be valid. The submitted score is the middle of the three totals, rounded to a tenth of a second with halves rounded up. Lower is better.

Sources: official challenge and SCORING.md:
- https://www.joinbuilders.org/buildathon/tracks/blast-radius
- https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1

## 3. Selection problem

A selector maps a patch and permitted baseline-derived metadata to a selected set:

`S_i = Select(x_i, M_base, tests.json)`

For hidden commits, `F_i` is not available to the program. The runtime must not look up answers based on patch ID or edit kind.

A perfect safety condition for a change distribution would be:

`F_i ⊆ S_i`

for every evaluated commit. A selector that returns all valid tests satisfies this inclusion condition, but may have a high simulated test cost. A selective selector must approximate the affected/failing set while avoiding false negatives.

A useful expected-cost model for reasoning—not a measured probability—is:

`E[C_i] = E[B_i/1000 + 2 k_i] + 300 P(F_i ⊄ S_i)`

The whole-container CPU term is added once to the batch. Do not invent `P(F_i ⊄ S_i)`; estimate only through properly separated validation experiments, and retain uncertainty about distribution shift.

## 4. Marginal inclusion reasoning

Suppose adding a test or test group changes the worker makespan by `ΔB/1000`, worker count by `Δk`, and the selector's batch CPU by `ΔCPU`. If the additional evidence is believed to reduce commit miss probability by `Δp`, then the expected benefit condition is:

`300 × Δp > ΔB/1000 + 2Δk + ΔCPU_attributable`

This is a decision identity, not a calibrated model. Because the 300-second penalty is per commit, not per missed test, reducing the probability of *any* miss matters; test-level probabilities cannot simply be summed without modelling their dependence.

A single omitted failing test incurs the same miss penalty as several omitted failing tests on that commit. This makes commit-level miss risk discontinuous.

## 5. Selection, assignment, worker count, and CPU

These are separate but coupled decisions:

1. **Selection:** choose `S_i` to control miss risk and test load.
2. **Assignment:** partition fixed `S_i` across workers to minimize maximum load.
3. **Worker count:** compare `k=1..min(8, |S_i|)`; more workers reduce possible makespan but add 2 seconds each.
4. **Selector CPU:** reduce preprocessing/parsing/graph/query work; this is actual container CPU, not a virtual worker cost.
5. **Miss-risk control:** broaden selection when evidence is incomplete or unsupported.
6. **Aggregate optimization:** sum per-commit costs plus whole-run CPU.

The exact scheduling subproblem is identical parallel-machine makespan minimization with an additional fixed charge of 2 seconds per nonempty worker. It is NP-hard in general; deterministic heuristics can be evaluated.

## 6. Worker-count comparison

For a fixed selected set and candidate partition into `k` workers:

`Objective_k = B_k/1000 + 2k`

plus any attributable change in selector CPU needed to compute that partition.

Moving from `k` to `k+1` is beneficial only when:

`B_k - B_(k+1) > 2000 ms + 1000 × ΔCPU_seconds`

when expressing CPU delta in seconds. If the scheduling calculation's extra CPU is negligible and similar across alternatives, the practical threshold is a makespan reduction greater than 2 seconds.

The eight-worker maximum is a cap, not a target. For small sets, one worker can be best. For long/skewed sets, additional workers may reduce the busiest load enough to offset the fixed charge.

## 7. LPT scheduling

For a fixed test set:

1. Sort tests by descending `d_t`.
2. Assign each next test to the currently least-loaded worker.
3. Break ties deterministically by worker index.
4. Repeat for every feasible `k` from 1 to 8.
5. Compute `B_k/1000 + 2k`.
6. Choose the lowest objective.

LPT is a practical approximation for identical-machine makespan. Its classical approximation guarantees apply to makespan, not automatically to the complete RWX objective with worker fixed charges and CPU.

## 8. Important scoring interpretation

The `workers` returned in JSON are **virtual scoring assignments**. The program does not need to launch eight OS worker processes to execute pytest. It reports which tests would be assigned to which worker; the scorer uses the recorded test durations to compute simulated makespan. Launching actual test processes to mimic those workers would add actual selector CPU and risk runtime limits without being required by the contract.

## 9. No-test selection

`workers: []` has zero simulated worker cost. It is safe only if no failing test exists for that patch. The selector cannot infer that from a patch ID or kind lookup. A comment-only change is explicitly not guaranteed harmless by the challenge description; do not automatically skip all tests based on a comment-only classification.

## 10. Output invariants

- Exactly one JSON line per input commit.
- Top-level object has exactly `commit` and `workers`.
- Commit ID must exist and occur once.
- `workers` is a list of lists of valid whole test numbers.
- No duplicates within or across workers for a commit.
- Empty workers are dropped; maximum 8 nonempty workers.
- Lines may occur in any order.
- Standard UTF-8 JSON only; no NaN/Infinity/BOM.
- No other stdout content; logs to stderr; stdout ≤2 MB.
- Every input commit must have one output line.

The validator should be independent from selector logic and run before serialization.
