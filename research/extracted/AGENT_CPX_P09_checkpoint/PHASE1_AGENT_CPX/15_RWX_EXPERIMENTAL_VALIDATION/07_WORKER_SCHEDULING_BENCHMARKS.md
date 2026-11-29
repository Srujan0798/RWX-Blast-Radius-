# 07 — Worker Scheduling Benchmarks (Stage G)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

Scheduling is evaluated **independently of selection**: for a fixed selected set, only the packing changes the cost.

**Status:**
- **E-P9-3:** COMPLETED as a Phase 1 probe (own code, sample `tests.json` durations, sandbox CPU).
- **Phase 2 re-run on real candidate sets from SYN (X-08):** PLANNED.

## 1. Cost model (official, SCORING.md)
\[\text{cost}(S,\pi) = \max_{w\in\pi} \sum_{t\in w} d(t) + 2000\cdot k_{\text{non-empty}}, \qquad k_{\text{non-empty}} \le 8,\qquad \text{cost}(\emptyset)=0\]

More workers lower the max load but add 2 s each. **The best k depends on the duration distribution**, not only on the set size.

**A valid lower bound** for any partition into k workers:

\[LB(S) = \min_{k=1..8} \Big[\max\big(\max_{t\in S} d(t),\ \lceil \textstyle\sum_S d / k\rceil\big) + 2000k\Big]\]

A packer that reaches LB is optimal for that set.

## 2. Policies compared
| Policy | Definition |
| --- | --- |
| k1, k2, k3_starter, k4, k8 | LPT with a fixed worker count (k3 = the starter's packer) |
| greedy_listorder_sweep | tests in number order onto the least-loaded worker, best k in 1..8 |
| lpt_sweep | LPT for each k in 1..8, keep the cheapest (P08 M8 core) |
| exact | brute force over canonical assignments, for sets with ≤ 9 tests |

## 3. Results (E-P9-3, VERIFIED in the sandbox; synthetic selection families)
Families:
- **O_oracle30:** the 30 sample failing sets (12 empty), aggregate only.
- **F_m:** all tests of m random test files; 200 sets per m; seed 20261121.

These are structural stand-ins for real selections, **not** our selector's output.

Mean cost in ms:

| family | sets (empty) | median tests | k1 | k2 | k3_starter | k4 | k8 | greedy_listorder_sweep | lpt_sweep | LPT-sweep gap to LB (mean / max) | exact check n ≤ 9 | best k distribution | LPT-sweep CPU ms/set |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O_oracle30 | 30 (12) | 1.0 | 3,573 | 3,238 | 3,505 | 3,705 | 4,505 | 3,146 | 3,145 | 0 / 0 | 16 sets, max diff 0 ms | k1:16, k2:2 | 0.039 |
| F_1 | 200 (0) | 18.0 | 3,671 | 4,879 | 6,230 | 7,500 | 12,466 | 3,418 | 3,406 | 0 / 0 | 73 sets, max diff 0 ms | k1:194, k2:2, k3:4 | 0.087 |
| F_2 | 200 (0) | 43.0 | 5,680 | 6,817 | 8,628 | 10,457 | 17,487 | 5,197 | 5,170 | 0 / 0 | 23 sets, max diff 0 ms | k1:188, k2:9, k3:3 | 0.21 |
| F_4 | 200 (0) | 109.5 | 9,318 | 9,012 | 10,578 | 12,390 | 20,113 | 7,848 | 7,719 | 0 / 0 | 2 sets, max diff 0 ms | k1:169, k2:13, k3:17, k4:1 | 0.342 |
| F_8 | 200 (0) | 209.5 | 14,801 | 12,074 | 13,307 | 14,984 | 22,624 | 11,648 | 11,162 | 0 / 0 | — | k1:121, k2:50, k3:24, k4:5 | 0.656 |
| F_16 | 200 (0) | 447.0 | 30,382 | 20,525 | 20,848 | 22,475 | 30,078 | 21,426 | 19,533 | 0 / 0 | — | k1:18, k2:135, k3:35, k4:12 | 1.429 |
| F_32 | 200 (0) | 912.0 | 57,807 | 33,162 | 29,476 | 30,781 | 38,390 | 33,888 | 28,786 | 0 / 0 | — | k2:66, k3:93, k4:41 | 2.942 |
**Findings:**
1. **LPT + k-sweep reached the lower bound on all 1,230 sets.** It is therefore optimal on them: on every set, no packer can do better. It also matched brute force on all 114 small sets.
2. **Fixed k = 8 is never optimal** in any family, and **k = 1 is optimal for most small selections** (194/200 single-file sets; 16 of the 18 non-empty oracle sets). "More workers is better" is false under the 2 s worker cost.
3. The starter's fixed k = 3 costs 360–3,459 ms more per commit than the k-sweep across these families (mean per family). For example, on single-file sets it is 6,230 vs 3,406 ms.
4. Ordering matters for large sets: list-order greedy is 1,893 ms worse than LPT on F_16 and 5,102 ms worse on F_32.
5. LPT-sweep CPU is 0.04–2.9 ms per set (sandbox, Python 3.14). Over ≈ 60 commits that is < 0.2 s, but not zero: X-04 must measure it in the image.

**Limits (UA):**
- The families are not real selector outputs.
- Durations are the recorded `seconds`, which is what the scorer uses, so this is exact for scoring.
- The CPU numbers are sandbox-only.

## 4. Phase 2 scheduling experiments (PLANNED)
| ID | Question | Input | Procedure | Metrics | Acceptance | Failure → action |
| --- | --- | --- | --- | --- | --- | --- |
| SG-01 (= X-08) | is M8 optimal on **real** candidate sets? | the selections of F/G1 on SYN-dev | M8 vs LB vs exact (n ≤ 12) | gap to LB; CPU | gap = 0 on ≥ 99% of sets; max gap ≤ 100 ms | add exact B&B for the top-n heavy items |
| SG-02 | adaptive k vs fixed k | the same | k-sweep vs fixed 1/2/4/8 | Δcost | k-sweep ≤ every fixed k on every set (true by construction; a test of the implementation) | bug |
| SG-03 | does slack fill / zero-ms fill change cost? | the same | M8 with and without fills | cost delta must be 0; added tests count | Δcost = 0 exactly | fill bug → disable the fill |
| SG-04 | superset monotonicity | random S ⊂ S′ | cost(S) ≤ cost(S′) under M8 | violations | 0 (the guard enforces it) | guard bug |
| SG-05 | scheduling CPU | 90-commit batch | time M8 alone in the image | CPU ms | ≤ 5 ms/commit p95 (P07 X-08 target) | cap the k range or cache sorted orders |
| SG-06 | load imbalance reporting | the same | max − min load per commit | ms | descriptive only | — |
| SG-07 | 8-worker boundary | sets where k = 8 might win (many equal heavy tests, synthetic) | M8 never emits > 8 non-empty workers | count | 0 violations | M10 guard rejects → RUN_ALL line |

**Metrics recorded per set:** max worker load, total simulated (cost), worker overhead (2,000 × k), load imbalance, scheduling CPU. The end-to-end CPU of the whole product is in Stage H.
