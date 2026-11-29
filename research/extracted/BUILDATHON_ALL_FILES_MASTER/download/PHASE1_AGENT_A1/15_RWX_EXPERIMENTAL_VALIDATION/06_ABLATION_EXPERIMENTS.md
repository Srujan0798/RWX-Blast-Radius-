# 06 — ABLATION EXPERIMENTS (VALIDATION STAGE F)

PROTOCOL: P09 | STAGE: F — Ablation studies | OWNER: AG-1 (architecture) + AG-6
STATUS: PLANNED. Question: which components actually produce improvements? An
expensive component that does not materially improve the official score is removed.
Design: FULL architecture vs architecture WITHOUT component X (one-at-a-time),
absorbing and extending the P07 E-18 ablation ladder.

---

## 1. Method (fixed for all rows)

1. Reference configuration = P08 INTEGRAL (primary) with all 12 components ON,
   measured on the E-50 fairness protocol (sample 30 + generated corpus, median of 3).
2. For each component X: rebuild with X OFF (or replaced by its declared fallback),
   same protocol, same seeds/inputs.
3. Report the 7 measurement axes (P09 §9): official score; misses; selection size;
   simulated execution time; CPU time; memory; preprocessing cost.
4. Delta attribution: Δscore(X) = score(FULL) − score(FULL−X); positive Δ with
   misses unchanged ⇒ component earns its place; Δ ≤ 0 or CPU-marginal ⇒ removal
   candidate. Plan digests must differ ONLY through the removed component's effect —
   any other diff invalidates the run (implementation-leak check, E-57b discipline).
5. Interaction guard: after single-component removals, a pairwise pass runs for any
   two components whose single removals were each ≥ 2× median Δ (redundancy check —
   two components may pay for one function).

## 2. Ablation register (all PLANNED)

| ID | Removed component | Implementation hook (P08 module/artifact) | Fallback when removed | Expected direction (registered prediction) | Acceptance / removal rule |
| --- | --- | --- | --- | --- | --- |
| E-58 | AST analysis | M3 AST pass (A2) | file-level only | Δscore > 0; CPU cost moderate | remove if Δscore ≤ 0 or ΔCPU > Δscore×1.5 |
| E-59 | Symbol-level analysis | M3/M4 symbol tables (A4) | AST-module granularity | Δscore > 0 (intra-file precision) | remove if Δscore ≤ 0 |
| E-60 | Name dependency relationships | A5 name graph + AN[t] | coverage/import only | Δscore > 0 (E-12 band ≥ 30% skipping) | remove if Δscore ≤ 0 or skipping gain < 10 pp |
| E-61 | Import graph | A3 import graph | coverage union only | Δscore > 0 on import-coupled classes | remove if E-49 matrix shows no class depends on it |
| E-62 | Coverage graph | A1 coverage reverse map | pure static stack | Δscore > 0 (behavioral completeness) | remove if static-only matches misses AND score |
| E-63 | Fixture relationships | fixture map (A4) | file-level on fixture dirs | Δscore > 0 on fixture classes (8/30 samples are fixture-kind) | remove if fixture classes covered otherwise |
| E-64 | Dependency propagation (closure expansion) | M5 accumulation | direct edges only | Δscore > 0; transitive misses avoided | remove if planted-chain capture (E-42) unaffected |
| E-65 | Context-aware pruning (build-time weakened form) | M6 pruning (H downgraded per D-042) | no pruning | Δscore ≥ 0 with 0 new misses | RUNTIME-context pruning stays REJECTED unless a dedicated experiment shows 0-miss + real gain (D-042 condition) |
| E-66 | Uncertainty fallback (AEGIS tiers) | M7 tier rules | flat conservative plan | Δscore ≥ 0 (safety net) | NEVER removed on score alone: removal requires E-49 matrix proof that no class needs it |
| E-67 | Worker scheduling optimization | M8 (PIVOT exact/best-of) | fixed-3 LPT | Δscore > 0 (fee-aware W choice) | remove if fixed-3 ties on all corpora |
| E-68 | Caching (runtime memoization) | M4 read-only indices | recompute per commit | ΔCPU > 0 (CPU is scored) | remove if CPU delta < 1 s/batch |
| E-69 | Precomputed metadata (build-time artifacts) | A1–A8 artifacts | runtime analysis (CPU-charged!) | Δscore >> 0 — precomputation moves work into free build time | NEVER removed: removal shifts charged compute into the scored region; revisit only if artifacts prove non-compliant (D-039 boundary) |

## 3. Cost-attribution table (what "expensive" means here)

Every row reports marginal cost in THREE currencies, because the official score prices
them differently: (a) build-time cost (free — but bounded by 10-min build); (b)
runtime CPU (scored — the only compute the official judge charges); (c) wall time
(deadline-bounded, not scored). A component is a removal candidate iff
Δscore + ΔCPU-equivalent ≤ 0 under the official aggregation. Removal decisions are
recorded as new DECISIONS entries (D-0xx) with the ledger row cited.

## 4. Interaction with safety

A component whose removal creates any non-zero cell in the E-49 technique×class miss
matrix is NOT removable regardless of score delta (safety outranks savings — 300 s
asymmetry). The ablation table therefore carries a SAFETY-CRITICAL flag for E-62,
E-66, E-69 by default; the flag can be cleared only by the E-49 matrix.

## 5. Reporting

Full-minus-X rows go into the central ledger with reproduction commands
(config hash + corpus hash + command). The ablation summary table (component, Δscore,
ΔCPU, Δmemory, Δbuild, miss-matrix delta, verdict KEEP/REMOVE/RETUNE) is regenerated
after each corpus refresh and feeds the final-build calibration refresh (E-10
lineage): thresholds and layer set are re-validated at the final submission build.

STATUS: Stage F PLANNED. No ablation has been run; all "expected direction" entries
are registered predictions, explicitly attackable.
