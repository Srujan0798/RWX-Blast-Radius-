# 10 — Test Scheduling Research (P05 v1.0)

## 1. The RWX scheduling problem is exact and offline (VERIFIED from 08/02)
- Worker load = the sum of the **recorded** durations \(d_t = \mathrm{round}(1000 s_t)\) ms from `tests.json`. Tests are not timed per worker.
- Cost per commit = \(\max_w L_w + 2000\,|W|\) ms, with at most 8 non-empty workers. Empty workers are dropped.
- Order inside a worker has no effect.

So, given a selection S, RWX scheduling is deterministic \(P_k \| C_{\max}\) plus a linear worker charge, solved for k ∈ {1..8}. It needs no run-time measurement, and the 2-core run box does not affect it. Only the selector's own CPU is charged.

## 2. Theory used (VERIFIED, B24 Graham 1969, Theorem 2)
- LPT (longest processing time first, list scheduling) satisfies \(C_{LPT} \le (4/3 - 1/(3m))\,C_{OPT}\), and the bound is tight.
- Lower bounds used here (standard): \(C_{OPT}(k) \ge \max(p_{\max}, \lceil T/k \rceil, p_{(k)} + p_{(k+1)})\).
- \(P\|C_{\max}\) is NP-hard in general, but with these bounds LPT is often provably optimal. When LPT = LB, the instance is solved.

## 3. Is eight workers always optimal? No (formal + measured)
- **Relaxation argument (formal, under perfect balance):** cost(k) ≈ T/k + 2k. Then k+1 beats k iff \(T > 2k(k+1)\). The thresholds are T > 4, 12, 24, 40, 60, 84, 112 s for k = 1→2, …, 7→8.
  - The *whole* sample suite has T = 103.047 s < 112 s, so even with perfect balance 8 workers never beats 7 for any subset of this suite.
  - With \(p_{\max}\) = 28.817 s (`test_max_nodes`) the makespan cannot fall below 28.817 s, so k > ⌈T/p_max⌉ = 4 only adds 2 s per worker.
- **Measured run-all profile (E-P5-5; LPT = lower bound at every k, i.e. optimal):**

| k | 1 | 2 | 3 | **4** | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cost (s) | 105.047 | 55.524 | 40.349 | **36.817** | 38.817 | 40.817 | 42.817 | 44.817 |

- **Measured on random selections** (200 per cell, seed 20261121), counting how often each k is optimal:

| fraction of suite selected | all tests | excluding tests ≥ 5 s |
| --- | --- | --- |
| 1% | k=1: 198, k=2: 2 | k=1: 200 |
| 5% | k=1: 177, k=2: 23 | k=1: 188, k=2: 12 |
| 10% | k=1: 73, k=2: 127 | k=1: 105, k=2: 95 |
| 25% | k=2: 128, k=3: 71, k=4: 1 | k=2: 114, k=3: 86 |
| 50% | k=2: 65, k=3: 104, k=4: 31 | k=3: 130, k=4: 70 |
| 100% | k=4: 200 | k=5: 200 |

  **k = 8 was optimal in 0 of 2,400 cases.** The best k depends on S, so it must be computed per commit.
- LPT vs brute-force optimum on 300 random 9-test instances with k ∈ {2, 3}: worst makespan ratio 1.0556, well inside Graham's 1.1667/1.2222.

## 4. The four decisions the P05 brief asked to separate
| Decision | Affects score? | Method |
| --- | --- | --- |
| Selecting (which tests) | yes: misses (300 s) and loads | file 08/09 |
| Prioritising (ranking) | only indirectly, as an input to selection under a budget | file 11 |
| Assigning to a worker | yes: makespan | LPT + bounds, k chosen per commit |
| Ordering within a worker | **no** (score uses summed recorded durations) | none needed |

## 5. Recommended algorithm (INFERENCE; validated by E-P5-5 on the public durations)
1. For k = 1..8: run LPT and compute LB(k). Cost(k) = LPT(k) + 2k.
2. Pick the k with the minimal cost.
3. If LPT(k) > LB(k) for the chosen k, optionally try a cheap improvement (pairwise swap / Karmarkar–Karp differencing). Accept only if it lowers cost.
4. Empty selection → emit zero workers (cost 0; allowed per 08/02 when S = ∅).

Selector CPU for this is O(8 · n log n) on at most 1,620 integers, negligible (unmeasured on amd64; E-P5-Q4).

## 6. Scheduling-aware selection (HYPOTHESIS)
Because cost is a max, adding a test to a non-critical worker is free while it fits under the current makespan. Including "cheap uncertain" tests in idle capacity reduces miss risk at zero score cost. This is the only place where a prioritisation-like ranking helps: fill slack with the highest-risk excluded tests. Experiment E-P5-Q3.
