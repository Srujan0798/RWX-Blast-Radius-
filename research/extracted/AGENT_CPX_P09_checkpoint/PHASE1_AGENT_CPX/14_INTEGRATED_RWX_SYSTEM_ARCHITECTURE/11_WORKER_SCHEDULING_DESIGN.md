# 11 — Worker Scheduling Design (M8)
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. The objective, exactly as scored [VF]
For one commit with non-empty workers \(W_1..W_k\), where \(k \le 8\) after empty workers are dropped and \(d_t = \text{round}(1000 \cdot \text{seconds}_t)\) ms:
\[ \text{cost} = \max_i \sum_{t \in W_i} d_t + 2000 \cdot k \quad (\text{ms}), \qquad \text{cost} = 0 \text{ if } k = 0 \]
plus 300,000 ms if a failing test is missing, plus the CPU of our process, which is charged for the whole batch (SCORING.md, S-173; kit README, S-186). The scorer's busiest-worker term counts **recorded** seconds, not real execution, so packing quality matters only through `max load + 2 s·k`.

## 2. Algorithm [AD D-28 refined]
```
schedule(S, catalog, fill_pool, zero_fill, runall):
  if S is empty: return EMPTY (workers = [], cost 0)
  D = sorted(((d_t, t) for t in S), reverse=True)        # ties by test number
  best = None
  for k in 1..min(8, |S|):
      LB_k = max(D[0].d, ceil(sum(d)/k)) + 2000*k
      if best and LB_k >= best.cost: continue             # prune; LB is valid for any packing
      P = exact_bb(D, k) if |S| <= 12 else lpt(D, k)       # LPT: heaviest first onto the least-loaded worker
      if best is None or cost(P) < best.cost: best = P     # tie -> smaller k (deterministic)
  if zero_fill: add every zero-ms test not in S to the least-loaded worker      # cost unchanged (0 ms)
  if fill_pool: slack_fill(best, fill_pool)               # never raises max load, never adds a worker
  if runall and cost(best) >= runall.cost: return runall  # superset at <= cost (guard)
  return best
```
- **LPT** is within 4/3 − 1/(3k) of the optimum makespan, per Graham 1969 (S-022, S-112) [RS]. The k-sweep then handles the 2 s per-worker term, which Graham's bound does not include.
- **Exact branch-and-bound for n ≤ 12** removes the LPT gap where it matters most: small sets, where 2 s per worker is a large share. X-08 checks it against brute force.
- **Lower-bound pruning** keeps the sweep cheap. If one test dominates (for example `test_max_nodes` 28,817 ms), large k values are pruned at once.

## 3. Why not maximum parallelism [VF arithmetic]
- On the sample `tests.json`, run-all is cheapest at **k = 4: 36,817 ms** (E-P7-1, reproduced in E-P8-3).
- Adding a worker helps only if it cuts the max load by more than 2,000 ms. P05 experiment E-P5-5 found k = 8 optimal in 0 of 2,400 cases (D-28).
- The heaviest single test bounds the max load from below. 28,817 + 2,000 = 30,817 ms is the floor of every commit whose selection contains it.

## 4. Free additions (cost unchanged by construction)
| Addition | Rule | Why it is free | Evidence |
| --- | --- | --- | --- |
| **zero-ms fill** | every catalog test with d = 0, added to a non-empty assignment | it adds 0 ms to some worker and no worker | 94 zero-ms tests on the sample (E-P8-3) [VF] |
| **slack fill** | from `fill_pool` (next widening level minus S, in deterministic order), place t on a worker w with load(w) + d_t ≤ current max, first-fit by decreasing d_t | the max load and k are unchanged | slack is 0 in ≥ 50% of random subsets and up to 14,178 ms at the 95th percentile (E-P8-3). The benefit depends on the real candidate sets [HY, X-08]. |
| **unmapped tests** (M6) | added to S | not free (0.494 s total on the sample); inserted before packing | E-P8-1 / 04 §4 |

Slack fill is insurance at zero simulated cost and at the CPU cost of the fill loop only. It cannot replace a required test.

## 5. Superset guard
LPT is not guaranteed monotone: a subset could, in principle, pack worse than the full set. Every non-empty result is therefore compared with the precomputed run-all packing, and the cheaper superset wins. E-P8-3 observed **0 anomalies in 2,000 random subsets** on the sample. The guard is kept because it costs one integer comparison [AD].

## 6. CPU of scheduling
- The run-all packing (1,620 tests × up to 8 k values) is computed **once per batch** (DS-12).
- Per-commit packing is O(8 · n log n). In the E-P8-3 probe, 2,000 random subsets plus the run-all sweeps took 2.16 s user CPU in the sandbox, about 1 ms per subset including the k-sweep. Real candidate sets are mostly small.
- The packer never forks, never reads the clock, and has no time budget (D-13).

## 7. Comparison of scheduling methods (for X-08)
| Method | Optimal? | CPU | Status |
| --- | --- | --- | --- |
| fixed k = 8 round-robin | no | trivial | REJECTED (E-P5-5: never optimal) |
| starter LPT, fixed k = 3 (kit `selector.py`, S-188) | no | trivial | baseline only |
| LPT + k-sweep | ≤ 4/3 − 1/(3k) on makespan per k [RS] | ~1 ms | **SELECTED (n > 12)** |
| exact B&B + k-sweep | yes | exponential, bounded n ≤ 12 | **SELECTED (n ≤ 12)** |
| ILP / CP solver | yes | needs a non-stdlib dependency | REJECTED (D-19) |
