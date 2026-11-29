# 07 — Architecture F: Score-Aware Worker Scheduling (P07 v1.0)

Scheduling is **separate from selection**: F receives a set S and returns workers, and it never removes a test.

## 1. Objective (VF, SCORING.md)
Minimise \( \max_w L_w + 2k \) over partitions of S into k ≤ 8 non-empty workers.

## 2. Exact facts (EV, arithmetic)
- Lower bound for k workers: \( \max(\max_i d_i, \sum d / k) + 2k \).
- Perfect balance: k → k+1 pays iff \( T > 2k(k+1) \). The thresholds are T > 4, 12, 24, 40, 60, 84, 112 s for k = 1→2 … 7→8 (E-P7-1).
- With the heaviest test d_max ≥ T/k, extra workers do not help. For example, `test_max_nodes` = 28.8 s alone already dominates a 2-worker split of run-all.
- Run-all on the sample `tests.json`: the best is k = 4 at 36.817 s (E-P7-1). k = 8 was never optimal in 2,400 random subsets (E-P5-5, P05). **The maximum worker count is not automatically optimal.**

## 3. Algorithm (AH)
1. If S = ∅, output `[]`.
2. T = Σd. If T ≤ 4 s, use k = 1. This covers almost every non-fallback commit (sample oracle loads are mostly 0.0–0.6 s, E-P7-2).
3. Otherwise, for k = 1..8: partition by LPT (sort descending, place each test on the least-loaded worker). This is ≤ 4/3 − 1/(3k) of optimal (Graham 1969, RR, B24). If |S| ≤ 20, do an exact branch-and-bound on the few large items, placing small ones by LPT. Keep the k with minimal cost.
4. **Slack fill** (council economics idea, AH): after packing, every worker's load is below the max. Adding *uncertain* tests into the slack costs 0 simulated seconds. Fill each non-max worker with T3/T4-borderline tests in descending duration until the slack is exhausted. This converts "free" capacity into safety, and E uses it to *raise* recall at zero cost.

## 3b. Physical effects the brief asks about (TI from the official text)
- **Workers are simulated.** The scorer computes cost from recorded durations; it does not execute our workers (VF, SCORING.md "A worker's load is the sum of its tests' durations"). Therefore:
  - CPU contention between workers, process start-up per worker, and execution-order effects have **no effect** on the simulated cost.
  - The only physical cost is our own selector's CPU, and the number of workers does not change it measurably (packing is ms).
- **When to use 1, 2, 4 or 8 workers** (perfect-balance arithmetic):
  - 1 if T ≤ 4 s;
  - 2 if 4 < T ≤ 12;
  - 3 if 12 < T ≤ 24;
  - 4 if 24 < T ≤ 40;
  - … 8 only if T > 112 s.
  - Indivisible items raise these thresholds: the k sweep with real packing decides.
  - Run-all on the sample `tests.json` (T = 103 s) is best at k = 4, not 8, because `test_max_nodes` alone is 28.8 s.
- **Greedy (first-fit, input order) vs LPT:** greedy has no 4/3 bound. X-08 compares them on the candidate sets, though for |S| small with one dominant test both are optimal.

## 4. Complexity
- LPT: O(n log n + n log k) per k, so O(8 n log n) total. For n = 1620 that is < 10 ms in CPython (TI; X-08 measures it).
- Exact B&B: bounded by a node budget.

## 5. Correctness
- Each test is assigned exactly once (rule 7 "repeated_test").
- At most 8 workers (rule 8).
- Integers only (rule 5).
- An output validator (algorithm R) checks these before printing.

## 6. Failure modes
- Durations differ between practice/final `tests.json` and the build copy. Always read `/data/tests.json` at runtime.
- Floating-point summation: compare costs with a 1e-9 tolerance; the scorer uses three-decimal durations.

## 7. Score relevance (TI)
- The value per non-fallback commit is mostly "use k = 1", and slack fill gives free safety.
- In fallback commits, choosing k = 4 over k = 8 saves 8 s per fallback on the sample `tests.json` (E-P5-5 / E-P7-1 sweep).

## 8. Generalization risk
None for misses; F is deterministic arithmetic.

## 9. Fallback behaviour
If the packer exceeds its node budget, use the LPT result. If validation fails, put everything in one worker (always valid).
