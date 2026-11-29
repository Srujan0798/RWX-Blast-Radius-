# Worker Scheduling Benchmark Plan

## Objective

Optimize virtual worker assignments after the selected test set is fixed. Worker assignment does not require launching actual test processes inside the selector.

For each selected test `t`, use the official integer-millisecond duration `d_t = round(seconds_t * 1000)`. For `k` non-empty workers, the per-commit scheduling component is:

`max_j(load_j) / 1000 + 2*k` seconds.

If no tests are selected, `workers=[]` and worker cost is zero.

## Algorithms to compare

1. **Input-order least-loaded greedy:** consume tests in stable test-number order, assign each to the currently least-loaded worker.
2. **LPT:** sort by descending integer-millisecond duration, tie-break by ascending test number, then assign to the least-loaded worker, tie-break by worker index.
3. **Round-robin:** diagnostic baseline only; likely weak for skewed durations.
4. **LPT + deterministic local improvement:** after initial placement, consider deterministic single-test moves or swaps only if they strictly lower max load and remain valid.
5. **Exact/near-exact offline oracle:** optional only for small selected sets to estimate scheduler gap; never a runtime dependency unless tiny and beneficial.

## Worker-count sweep

For each commit evaluate every `k` from 1 through `min(8, number_of_selected_tests)`. Run LPT for each `k`; choose the assignment with minimum `max_load_ms + 2000*k`. For ties, prefer fewer workers, then lexicographically stable assignment. Do not create empty workers.

The marginal rule is direct: adding one worker is beneficial to the simulated commit cost only when it reduces the maximum worker load by **more than 2,000 ms**. Equal reduction ties on the smaller worker count under this policy.

## Complexity

For `n` selected tests and `k ≤ 8`, heap-based LPT is `O(n log n + n log k)` time and `O(n+k)` memory (or `O(k)` additional memory if sorted references are reused). Since `k` is capped at eight, evaluating all worker counts remains bounded by a small multiplier. Measure actual selector CPU rather than infer it from asymptotics.

## Experiments

- SCH-01: fixed selected sets from every sample commit; compare LPT vs input-order greedy vs round-robin.
- SCH-02: sweep `k=1..8` and compare against fixed k=1,2,4,8.
- SCH-03: include worker surcharge and integer-millisecond rounding exactly.
- SCH-04: skewed durations (one long test, many short tests), equal durations, fewer tests than workers, one test, zero tests.
- SCH-05: deterministic tie-breaking and stable output across repeated executions.
- SCH-06: compare optional local-improvement pass; retain only if total official score declines after CPU cost.

## Metrics

Per commit: selected count, k, all worker loads, max load, worker surcharge, simulated cost. Batch: sum simulated, selector CPU, total. Also record scheduler CPU and wall time separately for diagnosis.

## Guardrails

- No actual test workers launched by scheduler.
- No worker count >8.
- Remove empty workers before counting.
- No duplicate or unknown test numbers.
- Scheduling does not change selected set.
- A scheduler regression must not be mistaken for selection safety regression.
