# 10 — TEST SCHEDULING RESEARCH (RESEARCH AREA H)

P05 FILE 10 | AGENT A1 | 2026-11-21 | Verified constants: 1620 tests, T = 103.047 s, Lmax = 28.817 s (28.0% of suite), fee c = 2 s per nonempty worker, ≤ 8 workers, miss = 300 s. Arithmetic code-verified: scripts/p05_math_check.py (values reproduced below). Theory records: R034–R039.

## 1. The RWX scheduling problem, stated exactly

Minimize per commit: C(k, assignment) = max_k load_k + c·k, where loads are sums of RECORDED per-test durations (tests.json), k ≤ 8 nonempty workers, every test assigned at most once, empty workers dropped. CPU of our own planning process adds to the run total separately (charged per µs). Key semantic fact resolving an open question from R4: **worker startup is NOT charged into load** — loads are pure sums of recorded durations; the 2 s fee is flat; there is no real process spawning at scoring time (the plan is simulated). [kit SCORING.md verbatim]

Four distinct optimization decisions (protocol §10's required distinction):
1. SELECTION — which tests run (affects cost AND miss risk; file 09).
2. PRIORITIZATION — execution ORDER (affects NEITHER in RWX's simulation; see file 11).
3. ASSIGNMENT — which worker gets which test (affects makespan and fee count).
4. ORDERING within a worker — affects nothing in the score (sum invariance); only relevant if we later re-use the plan in a real harness.

## 2. Theory base (verified records)

- **P||Cmax** (identical parallel machines, makespan) is **strongly NP-complete** [Williamson & Shmoys Thm statement, FULL TEXT book; Garey & Johnson 1979 as canonical reference [SECONDARY via W&S bibliography]]; hence no FPTAS (W&S Ex. 3.9 attribution). P2||Cmax NP-hardness via PARTITION is the standard attribution [UNVERIFIED wording in accessible sources — flagged].
- **List scheduling** (arbitrary order): 2 − 1/m worst-case vs OPT — Graham 1966, Bell System Technical Journal 45:1563–1581 [SECONDARY: verified in W&S bibliography [142]; no DOI exists pre-digital].
- **LPT rule**: 4/3 − 1/(3m) worst-case — Graham 1969, "Bounds on Multiprocessing Timing Anomalies", SIAM J. Appl. Math. 17(2):416–429, DOI 10.1137/0117039 [METADATA verified + W&S Thm 2.7]. (P04's pairing "BSTJ 1966 list scheduling; SIAM 1969 LPT" confirmed; an internal 10.1137/0117029 pointer was WRONG — resolves to an unrelated paper; corrected.)
- **SPT/WSPT** optimize MEAN completion time, not makespan (Smith 1956, NRLQ 3(1-2):59–66, DOI 10.1002/nav.3800030106) — the wrong objective for our score.
- **Bin packing**: FFD ≤ 11/9 OPT + 6/9 (Dósa, DOI 10.1007/978-3-540-74450-4_1 [METADATA; ISAAC-2007 venue attribution UNVERIFIED]) — relevant when packing tests into fixed-capacity workers.
- **Our objective (makespan + per-machine fixed fee) is NONSTANDARD**: machine-activation-cost literature exists (Panwalkar & Liman 2002, DOI 10.1080/07408170208928887; Lin et al. 2015, DOI 10.1016/j.tcs.2015.05.035) but NO Graham-style bound for min(Cmax + c·k) on identical machines was found — flagged UNVERIFIED-or-nonexistent; treated as an open combinatorial object. Structural fact: fixing a makespan target M and minimizing k is bin-packing at capacity M (NP-hard), so our combined objective is at least P||Cmax-hard. [R4 investigation]

## 3. The verified arithmetic (why "always use 8 workers" is false)

With the giant test Lmax = 28.817 s, makespan ≥ Lmax for ANY k ≥ 1 once that test is selected. Divisible-ideal cost table (LPT makespan idealized as max(T/k, Lmax)):

| k | ideal makespan | fee | cost(k) |
| --- | --- | --- | --- |
| 1 | 103.05 | 2 | 105.05 |
| 2 | 51.52 | 4 | 55.52 |
| 3 | 34.35 | 6 | 40.35 |
| **4** | **28.82 (floor)** | **8** | **36.82 ← optimum** |
| 5 | 28.82 | 10 | 38.82 |
| 6 | 28.82 | 12 | 40.82 |
| 7 | 28.82 | 14 | 42.82 |
| 8 | 28.82 | 16 | 44.82 |

Correction to the P05 prompt's illustration: "8 workers → 12.9 s + 16 s ≈ 28.9 s" is IMPOSSIBLE — makespan ≥ largest single test; the floor is 28.8 + 2k = 44.8 s at k=8. [p05_math_check.py]

Marginal-gain rule (divisible regime): worker k+1 pays iff T/(k(k+1)) > c. Balanced counterfactual (no giant): k* = 7 (T/c = 51.52; 6·7 = 42 < 51.52 ≤ 7·8 = 56). With the giant: k* = min(⌈T/Lmax⌉, balanced-cap) = min(4, 7) = **4**. Compact rule for a selected workload T' with largest selected test L': **k* = min(⌈T'/L'⌉, k_balanced)** where k_balanced solves k(k+1) ≈ T'/c; verify by explicit search k = 1..8 (costs nothing). [p05_math_check.py]

Per-patch behavior: T' = 5 s → k=1, cost 7 s (saves 29.8 s vs full plan); T' = 10 s → k=1, cost 12 s; T' = 20 s → k=1, cost 22 s; T' ≈ 103 s → k=4, cost 36.8 s. Small patches — the common case for dependency-targeted selection — are ONE-worker commits.

## 4. Worker economics nuances

1. The 2 s fee makes worker count a first-class cost: 8 workers = 16 s of fees on every commit. On the optimal full-suite plan (36.8 s), fees are 43% of cost. Fee-minimal plans for small workloads dominate.
2. But selection interacts: if a miss costs 300 s, spreading a defensively expanded selection over more workers only adds fees (makespan already bounded by tests themselves). Fee-optimal k from §3 always applies to the SELECTED set.
3. CPU contention: our planning process runs on 2 CPUs; scheduling math is ms-scale — no contention risk. Do NOT spawn processes for planning (CPU is score; 06 §5).
4. Test duration prediction: NOT NEEDED at runtime — durations are provided in tests.json (recorded, 3 decimals). Any "duration prediction" research is irrelevant to RWX runtime; duration-aware ASSIGNMENT uses the given values directly. [kit SCORING.md]
5. Adaptivity is per-commit and cheap: computing k* and LPT assignment per commit is microseconds — implement per-commit, never global.

## 5. Assignment procedure (hypothesis M4)

1. Collect selected tests with recorded durations (ms integers).
2. Sort descending (LPT). LPT bound: ≤ 4/3 − 1/(3k) × OPT in the worst case; empirically near-optimal on skewed distributions because the giant test pins the floor.
3. For k = 1..8 (only up to the §3 cap): assign LPT greedily, compute cost(k) = makespan + 2k; keep the best.
4. Emit workers as lists of test numbers (order within worker irrelevant; choose natural order).
5. Edge cases: empty selection → emit zero workers (cost 0, per verified rule); single test → k=1; k never exceeds nonempty-worker count.

Worst-case slack vs OPT: ≤ 4/3 − 1/(3k) on makespan from LPT; the fee term is exact. Optional refinement (E-07): exhaustive LPT-variant search (LPT + pairwise swaps) is affordable at build time on synthetic patches; adopt only if measured gain > fee noise.

## 6. Conclusion list

1. RWX scheduling = makespan + machine-fee — nonstandard, at least P||Cmax-hard; no published bound; LPT + explicit k-search is the defensible heuristic. [R034–R039 + R4]
2. Optimal full-suite k* = 4, not 8; small patches want k=1; "always 8" is arithmetically false. [p05_math_check.py]
3. Durations are given at runtime — no prediction needed; assignment is per-commit and microsecond-cheap. [kit]
4. Selection, prioritization, assignment, ordering are four different problems; RWX scores two of them (selection, assignment) and ignores the other two. [kit semantics]
5. Fee share of optimal cost (43% at k=4) makes worker-count discipline worth as much as moderate selection gains. [arithmetic]
