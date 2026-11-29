# 00 — EXECUTIVE SUMMARY

P07 FILE 00 | AGENT A1 | 2026-11-21 | Protocol: P07 — RWX Winning Technical Hypotheses & Algorithmic Architecture Design
Status: PHASE 1 DESIGN DOSSIER — architectures and hypotheses only. No product built, no experiment executed, no benchmark claimed.
Evidence classes used throughout: VERIFIED FACT (official docs / kit artifacts), RESEARCH RESULT (published paper), TECHNICAL INFERENCE (derived, assumptions stated), ARCHITECTURE HYPOTHESIS (awaiting Phase 2), UNRESOLVED.

---

## 1. What P07 produced

Seven genuinely distinct technical solution candidates plus one integrated end-to-end design,
each evaluated against the **actual official score** (not generic RTS metrics), grounded in the
archived official artifacts (kit_SCORING.md verbatim, tests.json, sample answers.json) that were
re-verified live against the official sources this session (S047, S048).

| ID | Candidate | Knowledge source (what it "knows") | Decision mechanism | Refinement | File |
| --- | --- | --- | --- | --- | --- |
| A | **SENTINEL** | the three officially permitted maps (coverage, imports, fixtures), file granularity | union + conservative expansion | file | 03 |
| B | **SCRYER** | build-time AST symbol tables + runtime re-parse of changed files | changed-symbol reverse lookup | symbol | 04 |
| C | **NAMER** | bipartite name graph (NameRTS donor, static core only) + bytecode checksums | graph reachability | name/element | 05 |
| D1 | **BULWARK** | union of all evidence layers (coverage ∪ name-graph ∪ import backstop ∪ fixtures) | evidence union, directional closure | file→function | 06 |
| D2 | **LANCE** | same layers, but gated: ≥2 independent signals or direct coverage, plus orphan expansion | evidence intersection + expansion rules | function | 06 |
| E | **AEGIS** | evidence-strength tiers T1–T4 + calibrated no-impact gate | deterministic tier policy + calibrated empty-plan gate | tiered | 07 |
| F | **Pivotal scheduler — PIVOT** | exact durations from tests.json | per-commit exact worker-count search + LPT family | n/a (scheduler) | 08 |
| — | **INTEGRAL** | all layers composed (L1+L1b+L2+L2b+L3+gate+PIVOT) | layered pipeline with ablation switches | end-to-end | 10 |

Anti-aliasing rule (protocol §11 first list): candidates differ on three axes — knowledge source,
decision mechanism, and refinement granularity. No two rows above share all three.

## 2. Headline economics (all VERIFIED FACT from archived kit data unless noted)

The score is `simulated + CPU`, with `commit_cost = busiest worker load (ms) + 2 s × workers`,
`miss = +300 s per commit with ≥1 failing test unselected`, empty plan = cost 0.

| Quantity | Value | Consequence |
| --- | --- | --- |
| Suite | 1,620 tests, 103.047 s, 58 test files | small suite; selection must be surgical, not statistical |
| Heavy-4 test files | executor 31.6 s + parser 29.1 s + optimizer 19.8 s + generator 6.8 s = **84.7%** of suite time | precision is only worth money inside these four files |
| Median / p99 / max test | 3 ms / 686 ms / **28.817 s** (#1490 test_max_nodes) | tiny tests pack free; one giant test sets the makespan floor |
| Full suite, best W | 36.817 s/commit at W=4 (W=8 costs 44.8; W=1 costs 105) | "always 8 workers" is arithmetically false (confirms P05 k\*=4) |
| Starter baseline | 40.349 s/commit → ×40 = **1613.96 ≈ board 1614.1** | practice batch is ~**40 commits** (H-B1); final ≈ **60** (README 1.5×); refines C-01 |
| Test-level oracle (perfect selection) | 94.4 s over 30 samples → ~125.8 s over 40 | the absolute floor if the final batch resembles the sample mix |
| File-granularity oracle | 256.5 s over 30 samples → ~342 s | **intra-file precision is worth ~216 simulated seconds** on a 40-commit batch — the competitive differentiator |
| Zero-fail commits | 12/30 samples (9 code, 3 comment); fixture commits all break exactly 1 optimizer test | correct empty plans and surgical fixture handling are the biggest single lever |
| One miss | +300 s = 8.15× a full-suite commit, 23.8× an optimizer-file commit | miss avoidance dominates; but so does not running whole heavy files |
| Practice frontier | 131.5 s (P03 snapshot) vs oracle-est 125.8 s | top teams are already near the floor (TECHNICAL INFERENCE, sample-mix assumption) — winning margin = zero misses + intra-file precision + CPU thrift + tie-band earliness |

## 3. Central design conclusion (preview; full argument in 10_/16_)

**Primary recommendation — INTEGRAL**: layered selection whose core is BULWARK
(union-of-evidence: coverage-hash L1 ∪ function refinement L1b ∪ name-graph L2 ∪ import backstop L2b ∪
trigger registry L3) + **AEGIS** empty-plan gate + **PIVOT** exact scheduling + **THRIFT** CPU discipline.
Key new P07 design ideas on top of P05 hypotheses:

1. **Import-failure insurance rule**: a test file whose imports can break must be selected *whole* —
   its tests all fail together if the file cannot be imported (official failure semantics). A cheap
   runtime `ast.parse` of changed files + top-level-structure checksums converts most patches into
   provably import-safe (body-only) edits, unlocking intra-file selection without that exposure. (07/13 §)
2. **String-literal registry edges**: sqlglot dispatches through name-keyed registries (dialect registry,
   TYPE_MAPPING, expression class lookup). Name-graph edges from string constants matching known symbols
   close a hole the paper's AST-only use-edges leaves open. (05 §)
3. **Docstring/comment asymmetry**: pure `#` comments change no bytecode (only file hash → L1 fires,
   conservative file-level response); docstrings DO change bytecode (L2 fires naturally). Official text
   warns comment changes are not guaranteed harmless — the layered design answers this without any
   kind-of-edit lookup table. (07/12 §)
4. **Exact scheduling, not heuristics-only**: durations are given constants, so cost(W) = LPT(W)+2W is
   evaluated exactly for W=1..8 per commit; best-of-3 deterministic heuristics; tie → fewer workers. (08 §)

**Backup — SENTINEL + PIVOT**: deployable in hours, compliant beyond doubt, ~file-granularity economics
(~342 s estimated on a 40-commit sample-shaped batch), zero-miss by construction on the sample set.

## 4. Compliance spine (file 12)

Every precomputed artifact is derived only from the pinned commit + build-time suite runs that the
official rules explicitly sanction ("Maps built from the pinned commit (coverage, imports, fixtures) are
allowed… You may install sqlglot and run its tests during the build"). No patch→tests or kind-of-edit→tests
lookup exists anywhere in the design. Boundary rulings are logged as D-039; residual audit ambiguity
(symbol/name indexes as "baseline-derived maps") is UNRESOLVED-lean-compliant with a documentation chain.

## 5. File map and reconciliation of the two P07 file lists

P07 was issued in two variants (v1.0 §15 and the refined directive §18) with overlapping file lists.
This dossier satisfies **both**; the mapping:

| Refined list (§18) | Delivered as | First list (§15) | Delivered as |
| --- | --- | --- | --- |
| 01 Optimization problem formalization | 01 | 10 Scoring optimization | 01 §5–7, 11 |
| 02 Architecture candidates | 02 | 01 Architecture portfolio | 02 |
| 03 Conservative selection | 03 | 02 Conservative baseline | 03 |
| 04 Static analysis | 04 | 03 AST static analysis | 04 |
| 05 Name graph | 05 | 04 NameRTS-inspired | 05 |
| 06 Coverage-graph hybrid | 06 | 05 Hybrid coverage graph | 06 |
| 07 Uncertainty-aware | 07 | 06 Uncertainty-aware | 07 |
| 08 Worker scheduling | 08 | 07 Worker scheduling | 08 |
| 09 CPU & runtime optimization | 09 | — | — |
| 10 Research→architecture mapping | 10 + 18 (CSV) | 12 Research traceability CSV | 18 |
| 11 Architecture scorecard | 11 | 09 Algorithm comparison CSV | 19 |
| 12 Compliance & safety audit | 12 | — | — |
| 13 Pseudocode & data structures | 13 | — | — |
| 14 Phase 2 experiment queue | 14 | 15 Phase 2 experiment designs | 14 |
| 15 Red team & failure scenarios | 15 | 16 Risk & failure analysis | 15 |
| 16 Final recommendation | 16 | 17 Preferred architecture | 16 |
| — | — | 08 Incremental hybrid | 10 |
| — | — | 14 Novel combinations | 17 |
| — | — | 13 Architecture diagrams | 20_ARCHITECTURE_DIAGRAMS/ |
| — | — | 18 Unresolved questions | 21 |

Cumulative ledgers updated per protocol §15/§18: README v1.6, SOURCE_REGISTER S047–S048,
DECISIONS D-035–D-041, RISKS R-029–R-032, EXECUTION_HISTORY ENTRY 046–049, MANIFEST regenerated.

## 6. What this dossier explicitly does NOT claim

- No experiment has been run (all validation is Phase 2 design, E-11–E-20, extending P05's E-00–E-10).
- No probability estimates anywhere; the only calibrated number in the design is the empty-plan gate
  θ0 = 6.15% whose derivation (break-even 12.3% ÷ 2 safety factor) is arithmetic, not a fitted model.
- No paper result is claimed as reproduced; NameRTS numbers remain paper-reported on a corpus that
  does not include sqlglot (S035, D-027).
- No leaderboard position or win probability is claimed; frontier numbers are context, not targets.
