# 09 — Generalization Test Plan (Stage I)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:** specification; every experiment here is PLANNED.

**Goal:** show that the selector works on commits it was not designed against. The 30 samples are a smoke test, not a target ("Do not overfit to the 30 sample commits").

## 1. What may and may not be learned (compliance boundary)
| Allowed (README "Maps built from the pinned commit (coverage, imports, fixtures) are allowed") | Prohibited (README "no table from a patch, or from a kind of edit, to the tests it breaks") |
| --- | --- |
| maps keyed to **code locations of eb11aec**: line/def → tests, file → tests, data file → readers, name → readers | any table keyed by patch text, patch hash, commit id, mutant id, or **edit kind** (comment / fixture / code / multi) → tests |
| rules justified by code structure (a research card) | rules or thresholds tuned until a named sample commit passes |
| change-category labels **as analysis strata only** (reporting) | change category used as a **lookup key** in the product |

**X-14 enforces the right column:**
- it scans `product/` and `maps/` for commit ids, patch hashes, mutant ids and kind strings used as keys;
- it reports 0 violations, or gate AG6 fails.

## 2. Change categories → mutation operators (K15 generator)
Each operator is applied to real sites found by an AST search of eb11aec. Labels come from a full-suite pytest run in our image.

| Cat | Category | Operators (examples) | Rules exercised | Expected escalation |
| --- | --- | --- | --- | --- |
| GC-01 | function body | flip a comparison, change a constant inside a def, drop a statement, swap if/else branches | R1 | none |
| GC-02 | class structure | add/remove/rename a method; change a class attribute; change bases | R5, R2 | users(C) |
| GC-03 | module level | edit a module-level dict/list/constant; top-level registration code | R2 import-time | module/class users, possibly L3 |
| GC-04 | imports | add/remove an import; change `from x import y`; edit `importlib` paths (dialects/__init__.py:64, :124) | R6 | package users / L3 |
| GC-05 | fixtures / data | byte edit, line add/remove, rename in `tests/fixtures/` | R3 | `fixture_users` ∪ `dir_listers`; registry path → L3 |
| GC-06 | configuration / packaging | `setup.cfg`, `pyproject.toml`, `Makefile`, `conftest.py`, CI files | R8 (BUILD_FILE / RUNNER_CONFIG) | L3 |
| GC-07 | test code | edit a test function, test-module-level code, a test helper | R4 / R4b / R4c | that test; class or module tests; importers of the helper |
| GC-08 | comments / docstrings / blank lines | T1 no-op candidates, including source-read files (DY-13/14) | R7 (T1 proof) | `[]` only when the T1 proof holds; otherwise the region's normal rule |
| GC-09 | formatting | reindent with the same AST; line shifts | R7 if the proof holds, else R1 | none |
| GC-10 | multi-file | 2–5 operators across files in one patch | union of rules | union |
| GC-11 | new files | add a new module, imported or not; add a new test file | R6 via the importer's IMPORT_STMT; `dir_listers(dir)` if not imported; R4 for new tests | as the rule says |
| GC-12 | deletion / rename | delete a function; delete or rename a source file | R5 (REMOVED_DEF); R8 for a deleted/renamed SRC_PY | `cov(C.n)`; L3 |
| GC-13 | dynamic Python | DY-01..DY-14 (04 §3) | R2, R5, R6, flags | as in 04 |
| GC-14 | inheritance | change a base-class method inherited by subclasses (Dialect → dialects); change a class's bases; add an override (DY-02/03) | R1 via coverage; R5 MRO users; R2 for `class` statement edits | users(C) incl. subclasses |
| GC-15 | refactoring / cross-module | move a function to another module and re-import it; extract a helper; rename a symbol across files | union of R1/R5/R6 per file; deleted/renamed SRC_PY → R8 | users of both old and new locations; L3 for file renames |
| GC-16 | unsupported or uncertain syntax | post-image syntax error; binary or mode-only change; non-UTF-8 source; `__all__` edits; patches whose hunks do not apply | R8 | L3 (RUN_ALL) |

The GC categories are **analysis strata**; the product never sees them.

## 3. Experiments (PLANNED)
| ID | Hypothesis | Split | Procedure | Metric | Acceptance | Failure → action | Offline only? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GN-01 | the selector has 0 misses on held-out mutants in every stratum | SYN-held, stratified GC-01..16, n ≥ 30 per stratum where the site count allows | run F and G1 once per held batch | M per stratum; rule-of-three bound (03 §4) | M = 0 in every stratum; strata with n < 30 are reported as **underpowered** and their rules widen to L1 (D-69) | classify the miss (03 §6.5); fix; new held batch | no (Phase 2 harness) |
| GN-02 | no rule depends on the operator mix | **leave-one-category-out:** tune on SYN-dev without category c; test on held category c | 16 folds | M on the held category | M = 0 on every fold | the rule depends on c-specific tuning → generalise or widen | **offline research only** (costly labelling; not required for the ship decision) |
| GN-03 | dev/held split is not leaking | SYN-held from a different seed and operator weights; site-disjoint where possible | compare the held vs dev miss rate and cost | Δ | held ≤ dev + noise; any dev-only success is a red flag | regenerate held; review rules | no |
| GN-04 | S30 performance is not a tuned artefact | S30 vs SYN-held, per kind | compare excess cost per commit | ratio | S30 excess not < 50% of SYN-held excess in the same kind without an explanation | audit rules for sample-specific tuning | no |
| GN-05 | fallback works on the unseen | SYN-held + adversarial catalogue (11) | count tier decisions T1–T4 and L1/L2/L3 | share per stratum; M | M = 0 for all T4/L3 commits (trivially true for run-all) and RUN_ALL + L2 ≤ 20% overall (X-09) | > 20% → competitiveness issue, not safety | no |
| GN-06 | robustness to commits larger than any sample | synthetic 20-file and 2,000-line patches | M, CPU per commit | — | M = 0; CPU per commit < 2 s (PH-08) | cap the work → L3 | no |
| GN-07 | practice board agrees directionally | practice submissions (≤ planned count; no probing, D-67) | compare the board total with our predicted S30/SYN total | sign of improvement | the board total is below the starter's practice baseline | investigate validity first; never infer labels | no (but the board gives only a total) |

## 4. Rules against overfitting (operational)
- Every held batch is used once (03 §7).
- A rule change cites a code-structure reason (research card), never a sample id.
- The ledger (14) records the corpus sha for every row. A result on a corpus that the rule author has seen is labelled `DEV`, never `HELD`.
- If SYN operators turn out to miss a category that the final may contain, record the gap as UA in the safety case (04 §4). Do not claim coverage of that category.

## 5. Limits (stated, not hidden)
- SYN mutants are generated by us. They may be **unrepresentative** of the organisers' hidden commits (R-64). The official sample kinds (code/fixture/multi/comment) map to GC-01/05/10/08. Kinds the final may add are unknown.
- A zero-miss result is a bound, not a proof (03 §4).
