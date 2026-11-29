# SCORING MODEL — EXACT MATH, KIT-VERIFIED ARITHMETIC, AND DERIVED LEVERS

Rules quoted in `COMPETITION_SOURCEBOOK.md` §4–§6 are VERIFIED FACT (S005/S009, kit files
shipped in this archive; cross-checked live 2026-11-21). The numbers below marked **[KIT]** are
VERIFIED ARITHMETIC — deterministic computation from the shipped kit data by
`scripts/p09_kit_arithmetic.py` and `scripts/p10_desk_arithmetic.py` (reproducible; desk
arithmetic, not experiments). Derived levers are tagged INFERENCE.

## 1. Formal model

For commit c with selected set S(c) in non-empty workers W1..Wk (k ≤ 8):

```
dur(t)      = floor(seconds_t * 1000 + 0.5)            # ms, halves-up (score.py)
load(Wi)    = Σ dur(t), t ∈ Wi
cost(c)     = 0                                   if k = 0
            = max_i load(Wi) + 2000 * k           otherwise
miss(c)     = 1 if ∃ failing f(c) ∉ S(c) else 0
simulated   = Σ_c cost(c) + 300000 * Σ_c miss(c)   # ms
total       = simulated*1000 + CPU_us  (µs)
score       = median of 3 valid runs, floor((µs + 50000)/100000)/10  → 0.1 s
```

## 2. Suite ground truth and baseline decomposition [KIT]

- **Suite: 1,620 tests (+1 skipped, no number), 58 test files, total 103,047 ms = 103.047 s.**
- Duration shape: p50 = 3 ms, p90 = 25 ms, p99 = 686 ms, **max = 28.817 s** (test #1490,
  `test_max_nodes`); 14 tests > 1 s hold 78.5 s (76.2% of the suite); the four heavy files
  (executor 31.6 s, parser 29.1 s, optimizer 19.8 s, generator 6.8 s) hold **84.7%** of suite
  time.
- Starter policy (shipped selector.py): every test, longest-first LPT across **3 workers**
  → **40.349 s per commit** [KIT].
- **Baseline identity:** 40.349 × 40 = 1,613.96 s ≈ board 1,614.1 s (residual ≈ +0.1 s CPU,
  inside the 0.1 s rounding) → **the practice board ran the starter on ≈ 40 commits** (H-B1;
  INFERENCE with strong arithmetic). Sample set ships 30 commits (with answers); final ≈ 1.5×
  practice [official] ≈ 60 commits, 4.5-minute limit.
- Consequence: the baseline is NOT 30 × 53.8 s of test time — the suite is only 103 s; the
  baseline's bulk is 2 s × 3 workers × 40 + test seconds. Selection, not scheduling alone,
  is where the competitive money is.

## 3. Lever L1 — worker-count selection (mandatory per-commit sweep) [KIT]

Full-suite per-commit costs by worker count (LPT, ms arithmetic):

| W | makespan | cost = makespan + 2000·W |
| --- | --- | --- |
| 1 | 103.047 s | 105.047 s |
| 2 | 51.524 s | 55.524 s |
| 3 | 34.349 s | 40.349 s |
| **4** | **28.817 s** | **36.817 s (best)** |
| 8 | 28.817 s | 44.817 s |

- For W ≥ 4 the makespan is pinned by the single 28.817 s test, so every extra worker only
  adds 2 s — **"always 8 workers" is arithmetically false**; W=8 costs 44.817 s vs W=4's
  36.817 s. The W-sweep is per commit and fee-aware [KIT: 21 W-flips observed across 65
  realistic selections].
- Rule: `k* = argmin_{1..8} (makespan(S, k) + 2000k)` computed per commit; never a constant.

## 4. Lever L2 — asymmetric loss (zero-miss supremacy)

One miss = +300,000 ms = **8.15× a full-suite commit (36.817 s)** ≈ 24× an optimizer-file
commit [KIT]. Miss avoidance dominates everything, but so does not running whole heavy files:
the competitive frontier (practice board best 131.5 s) sits far below the select-all floor,
which proves the field is selecting, not merely scheduling.

## 5. Lever L3 — CPU is charged 1:1; build is free

- CPU seconds add 1:1 to the total [official]. Every runtime operation must justify its CPU.
- Build stage: uncharged, 4 cores/8 GB/10 min, may run sqlglot's tests for coverage maps
  [official README]. All heavy computation goes to build; runtime = parse + lookup + arithmetic.

## 6. Lever L4 — zero-cost commits (empty plans) — compliance-scoped

k = 0 → cost 0. **12 of 30 sample commits break nothing** (9 code, 3 comment); fixture commits
all break exactly one optimizer test [KIT]. Correct empty plans are the single biggest lever —
but (a) "a change that only adds a comment is not promised to be harmless" [official], and
(b) **lookup tables from patch or edit-kind to tests are banned** [official]; the empty-plan
decision must come from permitted pinned-commit maps + measured evidence, never from a
kind→tests table. The empty-plan gate (θ0) is default-OFF and must be re-derived from the
actual defensive-plan cost (COR-03: break-even band 0.33–1.67%, not the 6.15% derived from the
full-suite constant).

## 7. Lever L5 — slack-aware hedging (INFERENCE, with a heavy-test caveat)

cost = max load + 2 s×k ⇒ a test added inside a worker's slack below the current maximum adds
zero cost. With one 28.817 s test in play, slack exists only above 28.817 s on W≥4 plans —
hedging is powerful for small/medium plans and bounded for select-all. Use free slack for
miss-risk-ranked hedge tests; never let hedging raise the makespan (invariant checked by the
replica).

## 8. Lever L6 — the safety floor (corrected) [KIT]

Select-all at the fee-aware best W: **36.817 s/commit (W=4)**; over a 40-commit batch ≈
1,472.7 s + CPU — only ~8.8% below the 1,614.1 s baseline. The floor is safe but NOT
competitive by itself: the practice frontier is 131.5 s (225-team snapshot), the median
225.4 s. Competitive estimates [KIT-derived INFERENCE]:
- Test-level oracle (perfect selection, sample mix): ≈ 94.4 s/30 → **~125.8 s/40**.
- File-granularity oracle: ≈ 256.5 s/30 → ~342 s/40.
- **Intra-file (function-level) precision is worth ≈ 216 simulated seconds per 40-commit
  batch — the competitive differentiator**, provided zero misses and CPU thrift.

## 9. Sequencing and determinism

Test/worker order does not affect the score (loads are sums). Keep deterministic ordering for
reproducibility. Median-of-3 rewards CPU-light, deterministic, low-variance programs.

## 10. Scheduling exactness (COR-02) [KIT]

"LPT solves the assignment exactly" is false: counterexample [5,5,4,4,4]/W=2 gives 13 vs 12 ms;
across 65 realistic kit-data selections, 25 had a positive exact-vs-LPT gap, max 2,000 ms/commit,
summed ≈ 18.4 s per 40-commit batch upper bound. Correction: exact assignment for W ≤ 2
(ms-bitset subset-sum), LPT + pass-bounded local search for W ≥ 3, fee-aware argmin over all W,
CPU < 5 ms/commit budget.
