# 09 — Risk and Safety Models (P05 v1.0)

No probabilities in this file are invented. Every number is either a formal consequence of the scoring rules (08/02), a measured value, or an explicitly symbolic quantity that must be estimated in Phase 2.

## 1. Formal guarantees vs statistical estimates
| Kind | Example | What it promises | What it does not |
| --- | --- | --- | --- |
| Formal (theorem) | B02: selecting all modification-traversing tests is safe under controlled regression testing | zero misses *if the assumptions hold* (deterministic tests, complete traces, change confined to analysed code) | nothing when an assumption breaks (flaky tests, unanalysed files, run-time code generation) |
| Formal (construction) | "selected ⊇ every test whose baseline execution reaches a changed element, plus every test reached through the registry/import-time rules" | safety relative to the dependency model | correctness of the model itself (E-P5-2b shows a static model can be incomplete) |
| Statistical | "0 misses in n validation commits" | an upper confidence bound on the per-commit miss rate | anything about commits unlike the validation set |

## 2. The RWX cost cliff (formal, from 08/02)
Per commit, the selection S costs \( \max_w L_w + 2|W| \) seconds, plus a 300 s penalty if \(F \not\subseteq S\).
- Run-all costs 36.817 s on the sample `tests.json` (k = 4, E-P5-5).
- Dropping a set D from a safe selection saves at most Δ(D) seconds, with Δ ≤ 36.817 s.
- Expected change in cost: \( -\Delta(D) + 300 \cdot \Pr[F \cap D \ne \varnothing] \).
- **Break-even:** dropping D is worthwhile only if \( \Pr[F\cap D \neq \varnothing] < \Delta(D)/300 \).
  - At Δ = 36.8 s (the whole run-all) that bound is 12.3%. At Δ = 10 s it is 3.3%. At Δ = 2 s (one worker less) it is 0.67%.
  - These thresholds are exact arithmetic, not estimates.

## 3. How a statistical claim would be calibrated (method, not a result)
- Validation unit: a commit (the miss indicator is per commit).
- With n independent validation commits and 0 observed misses, the exact one-sided 95% Clopper–Pearson upper bound on the miss rate is \(1 - 0.05^{1/n}\) (≈ 3/n, the "rule of three").
  - To certify a rate below 10/300 = 3.33% (the Δ = 10 s break-even) requires n ≥ 89 zero-miss commits (bound 3.31%).
  - To certify 2/300 = 0.667%, n ≥ 448 (bound 0.666%). Computed exactly with `1-0.05**(1/n)`.
- **Validation set requirements**
  - Patches must be independent of anything used to tune parameters: a blind held-out split, owned by A6 per D-25.
  - They must be generated from the public baseline only: synthetic edits, plus public history commits after eb11aec only if the rules permit (U-P5-08).
  - The labels (failing tests) must be produced by actually running the suite on the patched tree.
- **Distribution shift is the main threat.** Hidden final commits may differ from our generated edits. The bound holds only for the generating distribution. Mitigation: stratify by file area and change type, and report per-stratum bounds (each stratum has a smaller n, so the bounds are wider).
- **Rule check:** using the corpus to tune a *global* threshold or weight is A7, allowed (08/06). Shipping a per-edit-kind table learned from labels is P3, prohibited. Shipping a model trained on patch→failing pairs is P5, treated as prohibited. The calibration therefore only sets a handful of global constants (U-P5-07).

## 4. Candidate uncertainty models (each with calibration and validation)
| Model | Form | Inputs (all code-location keyed) | Calibration | Validation | Compliance |
| --- | --- | --- | --- | --- | --- |
| U0 safe set only | no prediction; select the full dependency closure | coverage + import + registry maps | none | count misses on the held-out set; must be 0 by construction except for model gaps | A1–A5 |
| U1 distance threshold | keep test t if dist(change, t) ≤ d* in the dependency graph | graph distance, fan-in | one global d* chosen to minimise held-out cost | Clopper–Pearson bound on misses at d* | A7 (global constant) |
| U2 run-time confirmation | run uncertain tests inside the box (A6) before answering | — | none needed | **not a net gain (INFERENCE)**: dropping a test that passed in the box is safe for that test, but its CPU (≈ its duration, plus pytest/sqlglot start-up of ≈143/112 ms measured in P02) is charged 1:1, while the makespan saving is ≤ its duration. Expected gain ≤ 0. Measure in E-P5-Q5 before discarding entirely | A6, CPU charged |
| U3 learned per-edit model | classifier on patch features | patch → failing labels | — | — | P5 → **not shipped** |

INFERENCE: the 300 s cliff vs ≤ 36.8 s savings means U0 (formal safety relative to a model) is the baseline. Prediction (U1) can only pay where Δ is large and the bound is tight.

## 5. Known ways the formal model can break on sqlglot (measured or literature)
1. Lazy dialect loading missed by static imports: 38/60 test files (E-P5-2b).
2. Import-time lines attributed to no test: 28.7% (E-P5-4).
3. Shared caches across tests (B12's pylint `astroid.MANAGER` unsafety). sqlglot has module-level caches (for example dialect class caches), so isolation assumptions need a check (E-P5-Q6).
4. `eval` of generated code in `executor/` (E-P5-1).
5. Flaky or order-dependent tests (B25). If a test fails on the baseline or nondeterministically, a miss can occur without any dependency error. Measure with repeated baseline runs.
6. Interpreter mismatch: maps recorded on 3.14 vs the 3.13 runtime (E-P5-3: `__annotate__`).
