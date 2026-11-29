# P03 — Score Economics Reconstruction

**Authority:** Official `SCORING.md` and RWX challenge page.

## Per-commit variables

- `F_i`: set of failing test numbers for commit `i` (known to the local sample answer, unknown for final unseen commits).
- `W_ij`: tests assigned to nonempty worker `j` for commit `i`.
- `d_t`: test duration rounded to an integer millisecond: `round(seconds_t × 1000)`.
- `k_i`: number of nonempty workers after empty workers are dropped; `0 ≤ k_i ≤ 8`.
- `L_ij`: sum of integer-millisecond durations assigned to worker `j`.
- `M_i`: maximum worker load, or 0 when there are no workers.
- `miss_i`: 1 if any failing test is absent from all workers; otherwise 0.
- `CPU`: total user + system CPU time used by every process in the container from start to exit.

## Formula

For a nonempty worker assignment:

`M_i = max_j ( Σ_{t ∈ W_ij} d_t )`

For no workers: `M_i = 0`.

`commit_cost_i_seconds = M_i / 1000 + 2 × k_i + 300 × miss_i`

`simulated_seconds = Σ_i (M_i / 1000 + 2 × k_i) + 300 × Σ_i miss_i`

`run_total = simulated_seconds + CPU_seconds`

The image is executed three times; all three must be valid. The submission score is the middle of the three totals, rounded to a tenth of a second, with the specified half-up rounding formula. The build itself is not charged as CPU time; running sqlglot tests during the submitted program's runtime is charged.

## Consequences

1. **Miss cost dominates:** one commit with one or more omitted failing tests adds 300 seconds once for that commit. Multiple missed tests on the same commit do not multiply this stated penalty, but the selected worker/test cost remains.
2. **False positives still cost:** an unnecessary test raises worker load and therefore may raise the makespan.
3. **Worker count is a trade-off:** adding a nonempty worker costs 2 seconds. It is useful only if the reduced maximum worker load exceeds the worker overhead (and any extra CPU cost), for the affected commit.
4. **Eight workers are a cap, not a target:** over-parallelizing can add 2-second costs and CPU overhead without reducing the longest worker enough.
5. **Empty selection is valid:** `workers: []` costs 0 simulated worker seconds, but a missed failure adds 300 seconds. It is safe only when no tests fail.
6. **CPU is global to the submitted container run:** concurrency can reduce wall-clock makespan while increasing aggregate CPU. The total includes all processes' user and system CPU time.
7. **Integer-millisecond scoring:** do not use floating point seconds in a way that changes rounded test durations or partitions.
8. **Robustness matters:** median-of-three practice scoring is not a mean; a high-variance policy can still have an unfavorable middle run and must keep all three executions valid.

## Small numerical illustrations (derived directly from official formula)

- One worker with 8.000 s of selected tests: 8.000 + 2.000 = 10.000 simulated seconds for that commit, before CPU share.
- Two workers with loads 4.000 s and 4.000 s: 4.000 + 4.000 worker costs = 8.000 simulated seconds; the second worker reduces makespan by 4 s at 2 s overhead.
- Eight workers each with a 1.000 s test: 1.000 + 16.000 = 17.000 simulated seconds. If one worker could instead carry all 8 tests and its load were 8.000 s, that one-worker assignment would cost 10.000 seconds; eight workers would be worse in this simplified example.
- Leaving out a failing test adds 300 s to that commit. A missed commit's penalty can exceed many seconds of scheduling optimization.

These examples are arithmetic illustrations, not benchmark results or recommended algorithms.
