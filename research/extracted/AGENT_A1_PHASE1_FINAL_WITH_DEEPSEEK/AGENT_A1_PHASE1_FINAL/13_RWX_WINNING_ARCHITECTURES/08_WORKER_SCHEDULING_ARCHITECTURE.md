# 08 — Architecture F: Score-Aware Worker Scheduling

## Separation

Selection decides *which* tests are in `S`. Scheduling decides how to partition that fixed set into up to eight virtual worker lists. It does not change which tests are selected, and it does not detect failures.

## Objective

For fixed selected tests with rounded durations `d_t` milliseconds:

`min_{k, partition} [ max_j Σ_{t∈W_j} d_t / 1000 + 2k ]`

where `1 ≤ k ≤ min(8, |S|)`. For empty `S`, return no workers and zero simulated worker cost.

Add the actual CPU consumed by the selector program at batch level. Do not confuse simulated test duration with actual selector CPU.

## LPT baseline

```text
schedule_LPT(S):
    if S is empty:
        return []

    for k from 1 to min(8, len(S)):
        workers = k empty lists
        loads = k zeros
        for test in sort(S, key=(-duration_ms[test], test_number)):
            j = argmin(loads, tie_break_lowest_worker_index)
            workers[j].append(test)
            loads[j] += duration_ms[test]
        drop empty workers
        cost[k] = max(loads)/1000 + 2*number_nonempty(workers)
    return schedule with minimum cost
```

## Optional refinements

- Greedy list scheduling with deterministic tie breaks.
- Best-fit decreasing.
- Pairwise swap/local-search after LPT.
- Branch-and-bound for very small selected sets only if CPU benefit is measured.
- Evaluate all `k=1..8`; do not hardcode eight.

## Lower bound

For any `k`-worker schedule:

`B_k ≥ max(max_t d_t, ceil(Σ_t d_t / k))`

This lower bound can indicate whether a candidate schedule is already close to an ideal makespan, but it does not include worker surcharge.

## Worker count threshold

In milliseconds, increasing worker count from `k` to `k+1` is worthwhile only if:

`B_k - B_(k+1) > 2000`

plus any extra selector CPU attributable to calculating the new schedule (convert seconds to milliseconds for comparison). In practice the scheduler may compute all k candidates; the actual CPU overhead should be measured once at batch level.

## Example (illustrative, not benchmark data)

Suppose a selected test set can be partitioned with:
- k=3: busiest load 30 s → objective 30+6=36 s.
- k=4: busiest load 25 s → objective 25+8=33 s.
The fourth worker improves objective by 3 s, exceeding its 2 s surcharge. By contrast, if k=4 reduced makespan only from 30 s to 29 s, its objective would be 37 s and lose to 36 s.

These figures are arithmetic examples only, not observed RWX measurements.

## Pseudocode

```text
choose_partition(selected, durations):
    if not selected:
        return []

    best = None
    for k in 1..min(8, len(selected)):
        candidate = LPT(selected, k, durations)
        score_ms = max_worker_load_ms(candidate) + 2000 * k
        if best is None or score_ms < best.score_ms:
            best = (candidate, score_ms)
    return best.workers
```

## Product implementation note

The returned workers are virtual partitions. Do not spawn processes to run tests at runtime merely to realize the schedule. The scorer computes the worker load from the numbers and durations. Selector runtime CPU is measured independently.

## Phase 2 experiment

For the same fixed selected test sets, compare:
1. k=1;
2. fixed k=2,4,8;
3. LPT sweep k=1..8;
4. LPT plus local swap refinement.

Measure simulated makespan+worker surcharge, selector CPU, total score impact, determinism and output validity. Use the official scorer for all comparisons.
