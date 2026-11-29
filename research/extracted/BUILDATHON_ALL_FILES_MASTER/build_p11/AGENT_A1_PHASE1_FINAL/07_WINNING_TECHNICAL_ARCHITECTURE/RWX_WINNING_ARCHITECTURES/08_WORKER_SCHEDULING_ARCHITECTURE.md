# 08 — ARCHITECTURE F: PIVOT (SCORE-AWARE WORKER SCHEDULING)

P07 FILE 08 | AGENT A1 | 2026-11-21 | Family F (first list §4-F; refined §9). Requirement honored:
scheduling optimized INDEPENDENTLY from selection; "do not assume the maximum worker count is
automatically optimal" — kit data refutes it outright. PIVOT is also a mandatory layer of every
INTEGRAL configuration; it is scored standalone in file 11 per protocol §9 (first list).

---

## 1. The scheduling problem, isolated

Given: selected set S with EXACT durations d(n) (ms integers from tests.json — no estimation error,
no drift: "the simulated seconds you compute locally are the simulated seconds the server computes").
Choose: partition of S into ≤8 non-empty workers minimizing `max_w load(w) + 2000·w`.
Constraints: deterministic output; negligible CPU; ≤256 processes (we spawn none — assignment is
data, not processes); any order inside workers is legal; empty workers dropped by scorer (we never
emit them anyway).

## 2. What the official cost does to the textbook problem (protocol §9 variables, mapped)

- Makespan minimization (P||Cmax, strongly NP-complete — Williamson–Shmoys Thm; R039) is MODIFIED by
  a per-machine fee: cost = makespan + 2 s × machines. This is a NONSTANDARD objective (no published
  approximation bound found — P05 CQ-03). Consequences:
  - Adding a machine costs a flat 2 s and helps only if it removes >2 s from the busiest machine.
  - The optimum machine count is a FUNCTION OF THE LOAD PROFILE: w* ≈ √(L_ms/2000) with corrections
    for the max test (floor) and integer effects. L=8 s → w*=2; L=32 s → w*=4; L≈103 s suite → w*=4.
- LPT (Graham 1969, RESEARCH RESULT S039) gives a 4/3−1/(3w) makespan bound and, with exact durations
  and tiny n, is near-exact in practice; we do not rely on the bound — we EVALUATE.

## 3. Exact per-commit worker-count decision (the algorithm)

```
cost(W) for W in 1..8:  LPT-assign S into W workers (durations sorted desc, tie by number asc,
                        always onto least-loaded worker, tie lowest index) → makespan(W) → cost(W)
best_cost = min cost(W); W* = smallest argmin (tie → fewer workers)
then: two alternate deterministic heuristics (critical-first worst-fit; LPT + bounded pairwise
      swap improvement, ≤2 passes) evaluated the same way; final = best of the three, tie → LPT.
empty S → workers = [] (cost 0; the right answer for no-impact changes)
```

Complexity: O(8 · n log n + passes·n²/small) — microseconds-to-ms per commit; pure integer
arithmetic; zero randomness. Correctness criterion (E-07): emitted cost ≤ LPT bound on synthetic
workloads; kit full-suite optimum reproduced (W=4, 36.817 s).

## 4. Verified kit-data scheduling tables (VERIFIED FACT — scripts/p07_math_check.py)

### 4.1 Full suite (L=103.047 s)

| W | 1 | 2 | 3 | 4 | 5–7 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| cost (s) | 105.0 | 55.5 | **40.349** (starter) | **36.817 ← optimum** | rising | 44.817 |

The 28.817 s monster (#1490 test_max_nodes) pins the makespan floor at W≥4; workers 5–8 only add fees.

### 4.2 Single heavy test-file selections (what file-granularity commits pay)

| Selection | tests | total | best cost | W* |
| --- | --- | --- | --- | --- |
| test_executor.py | 60 | 31.6 s | 25.5 s | 2 |
| test_parser.py | 81 | 29.1 s | 31.1 s | **1** (LPT ≈ whole-file-on-one-worker; splitting adds fees) |
| test_optimizer.py | 167 | 19.8 s | 12.6 s | 3 |
| test_generator.py | 10 | 6.8 s | 8.8 s | 1 |

Teaching point: the parser file's internal giant (28.817 s) makes splitting WORTHLESS there — one
worker carries the monster; more workers only add 2 s each. The optimizer file (no giant) splits 3-way
profitably. **Worker count must be computed per commit from the actual selected duration vector.**

### 4.3 Small-selection regime (the common case after good selection)

Selections of ≤ ~30 tiny tests (L ≤ 0.5 s): w*=1 — cost = L + 2 s. Over-splitting tiny selections is
score-negative (0.5 s on 3 workers = 6.2 s vs 2.5 s on one; P02 consequence 4). Typical oracle-shaped
fixture commits (one 0.01–1 s failing test): w*=1, cost ≈ 2.0–3.0 s.

## 5. Alternatives considered and rejected (refined §9 list)

| Alternative | Verdict | Reason |
| --- | --- | --- |
| A. one worker always | inferior on big loads | 105 s vs 36.8 s on full suite |
| B. fixed worker count (3 = starter) | inferior | never optimal across the L range |
| C. adaptive worker count | **ADOPTED** | exact evaluation per commit is cheap |
| D. cost-aware allocation (fee in objective) | **ADOPTED** | that IS the official objective |
| E. greedy load balancing | subsumed | LPT is the greedy family; evaluated explicitly |
| F. duration-aware improvement (best-of-3 + bounded swaps) | **ADOPTED** | hedges LPT tail cases |
| Bin packing (L1/FFD) | rejected | FFD minimizes bin COUNT, not makespan+fee |
| SPT / earliest-deadline | rejected | no deadlines; makespan objective only |
| Exact DP / branch-and-bound | rejected | NP-hard worst case; CPU budget; heuristics already near-exact at n ≤ 1,620 with durations this skewed |

## 6. Interaction with selection and CPU (joint-optimization boundary from file 01 §5)

PIVOT is downstream of S — but selection quality changes the DURATION SHAPE (intra-file precision
removes giants from small commits), so PIVOT automatically adapts (W* drops as precision rises).
CPU cost of scheduling is negligible (no subprocesses; integer math). Determinism is structural:
sorted inputs, stable tie-breaks → identical output across the 3 scoring runs (middle-of-3 safety).

## 7. Self-challenge and rejection conditions

Strongest counterargument: LPT's 4/3 worst case could bind on adversarial duration vectors (e.g.,
{2,2,2,2,2,2} s exactly between machine counts); the best-of-3 + swap pass narrows but does not
eliminate the gap, and an exact solver is CPU-infeasible at suite scale. Mitigation: the fee makes
the gap economically tiny (a 1-s makespan gap vs a 2-s machine fee threshold), and E-15 measures the
realized gap on kit-shaped loads — if it exceeds 0.5 s on any replay commit, upgrade to bounded
branch-and-bound for n ≤ 40 heavy tests (duration distribution concentrates; light tests pack
freely). Rejection conditions: none — a component this cheap is never rejected, only upgraded.
Phase 2 validation: E-07 (correctness vs bound), E-15 (sweep vs baselines), E-16 (CPU share).
