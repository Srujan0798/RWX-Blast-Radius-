# 06 — Architecture E: Uncertainty-Aware Tiers (P07 v1.0)

**No probabilities in this file are estimates.** Every number is a break-even threshold computed from the official cost rules (E-P7-4), or a statement of what a validation set would have to show (Clopper–Pearson, from P05 file 09).

## 1. Idea (AH)
E is a decision policy over D's (or H's) evidence. Each test or commit is assigned a tier by *what kind of evidence* supports it, not by a learned score.

| Tier | Evidence | Action |
| --- | --- | --- |
| T1 static no-op | all changed `.py` AST- and bytecode-identical (parsed from bytes, so encoding cookies count); no other file changed; **no test opens the changed `.py` as data** (M_open, excluding import-loader reads; `tests/test_typing.py:56–60` reads `sqlglot/typing/*.py` source text, VF) | emit `[]` |
| T1x observed no-op (only with H) | all candidates run in-box with fidelity checks passed; all pass; no heavy candidate | emit `[]` |
| T2 direct evidence | coverage (R1), open-trace (R3), test-file edit (R4) | include |
| T3 indirect evidence | class-body/module users (R2), override/new code (R5), registry (R6) | include; if the set's load ≥ the fallback cost, use fallback |
| T4 no model | R8 cases, apply failure, unknown file type | FALLBACK |

### Mapping to the brief's tiers
| Brief tier | Ours |
| --- | --- |
| Tier 1, strong direct impact evidence | T2 (coverage of the changed lines, open-trace, edited test). We also add T1/T1x: strong evidence of **no** impact |
| Tier 2, indirect dependency evidence | T3 (module users, overrides, registry) |
| Tier 3, uncertain relationships | T3 entries with dynamic name reads → expanded to the module-user superset; slack fill (F) adds borderline tests at zero cost |
| Tier 4, conservative fallback | T4 |

**Empirical risk reduction vs formal guarantee.**
- Formal: relative to the dependency model, T2 ∪ T3 is safe under the B02 assumptions (deterministic tests, complete traces).
- Empirical only: zero misses on a validation corpus, reported with its exact Clopper–Pearson bound.
- No tier carries a guarantee for flaky tests or untraced execution.

## 1b. Official caveat (VF, track page, retrieved 2026-11-21T12:53:21Z)
"A change that only adds a comment is not promised to be harmless." T1 is therefore not "comments are harmless". It is a narrower, checkable claim: interpreter-visible code is identical, and no test reads the file's text. Line-number-sensitive behaviour is the residual risk: bytecode line tables change while the AST does not. For the strict variant, compare `co_code`/`co_consts`/`co_names` *excluding* positions, and record whether any test asserts on line numbers (X-06).

## 2. Why tiers instead of probabilities
- The thresholds for dropping a test are tiny for cheap tests (1.7e-5 for 5 ms) and at most 9.6% for the heaviest test (E-P7-4).
- Certifying even 3.33% needs ≥ 89 independent zero-miss validation commits (exact Clopper–Pearson bound, P05 09 §3). 0.667% needs ≥ 448.
- We have 30 labelled samples, and they are also the only practice data. Any per-test or per-kind probability fitted to them would be both uncalibrated and close to P3/P5 (prohibited lookup or patch→failure model).
- Therefore E never drops a test that has evidence. It only decides *between* safe options of different cost (include vs fallback vs `[]` with proof).

## 3. Inputs and outputs
- Inputs: D's rule hits per changed hunk, test durations, H's verdicts (optional).
- Output: final test set or FALLBACK, plus a reason code (written to stderr only during development; the product prints nothing extra).

## 4. Global constants (A7, allowed: one global value, not a per-edit table)
| Constant | Value | Source |
| --- | --- | --- |
| C_fallback | cost of run-all at the best k, computed at runtime from `tests.json` | E-P7-1 (36.817 s on the sample `tests.json`) |
| T3 cap | if T3 inclusion cost > C_fallback − 2 s → fallback | arithmetic |
| Heavy threshold τ | a test with d > τ is never run in-box (H) | X-03 sets τ (council suggested ≈0.5 s; UN) |

## 5. Calibration method (method, not result)
The only quantity validated is "misses = 0 on a blind held-out corpus", stratified by rule tier (R1–R8). For each stratum we report the zero-miss count n and the exact upper bound 1 − 0.05^{1/n}. We do not convert that into a selection probability.

## 6. Failure modes
- The tier assignment itself is wrong (an R2 edit classified as R1). This is a span-index bug, and X-02 tests it.
- The T3 cap triggers fallback too often, which makes it costly.

## 7. Generalization risk
Low for misses (unknown → T4). The cost risk is a high fallback rate on unseen change kinds.

## 8. Relevance to the score
E converts "uncertainty" into the cheaper of two safe answers. Its cost lever is the T1/T1x share. T1 alone covered 3/30 samples, and T1x (with H) is the only route to `[]` for the 9 harmless code edits.
