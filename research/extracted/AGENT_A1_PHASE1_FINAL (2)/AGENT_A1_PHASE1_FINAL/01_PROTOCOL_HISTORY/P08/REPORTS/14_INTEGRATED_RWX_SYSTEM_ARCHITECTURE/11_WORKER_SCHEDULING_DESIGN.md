# P08 — Virtual Worker Scheduling Design

## Separation

Selection determines the test set. Scheduling only partitions that fixed set into virtual workers; it cannot repair a missed failure. The scorer does not ask the product to launch pytest workers. Actual selector CPU is added once at whole-container level.

## Objective

For selected set `S` and test duration `d_t = round(seconds_t × 1000)` ms:

`score_k = max_j(sum_{t∈W_j} d_t)/1000 + 2k`

for `k` non-empty workers, `1 ≤ k ≤ min(8, |S|)`. Empty selection returns `[]` and zero virtual cost, but default no-candidate policy widens instead.

## Deterministic LPT sweep

For each candidate `k`:
1. Sort selected tests descending by integer duration; tie-break by ascending test number.
2. Initialize `k` loads to zero.
3. Use min-heap `(load_ms, worker_index)`.
4. Assign next test to lowest-load worker; tie-break by lower worker index.
5. Update heap.
6. Compute `max(loads) + 2000*k` in milliseconds.
7. Retain lowest objective. If equal, prefer fewer workers then lexicographically stable assignment.

One LPT run is `O(n log k)` after sorting; sorting once is `O(n log n)`. Sweeping at most eight k values is bounded and should be measured.

## Why not always eight?

An extra worker adds 2,000 ms fixed cost. The next worker is favorable only if makespan reduction exceeds 2,000 ms plus any attributable increase in selector CPU, expressed in score seconds. Small/balanced sets may prefer fewer workers; skewed sets may benefit from more.

## Alternatives for Phase 2

- Single worker.
- LPT sweep.
- Greedy list scheduling.
- Pairwise local rebalancing after LPT.
- Exact branch-and-bound only for very small sets and only if runtime benefit justifies it.

Every test appears exactly once across non-empty worker arrays; no more than eight arrays remain. Deterministic sort and tie breaks are mandatory. No OS process/thread creation is needed.
