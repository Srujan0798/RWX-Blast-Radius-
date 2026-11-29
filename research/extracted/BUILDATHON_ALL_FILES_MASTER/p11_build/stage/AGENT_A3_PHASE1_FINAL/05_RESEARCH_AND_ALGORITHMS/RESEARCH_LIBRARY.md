# RESEARCH LIBRARY — RETAINED PAPERS (ALL RE-VERIFIED 2026-11-21)

**Companion note:** the original Phase 1 dossier contains the deeper research layer —
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE/` (executive
research summary, 01_RESEARCH_BIBLIOGRAPHY.csv, RTS foundations, Python-specific selection,
**04_NAMERTS_DEEP_ANALYSIS.md**, dynamic-dependency research). That layer is authoritative for
per-paper depth; this file is the P11 shortlist with live re-verified identifiers.

Ten papers, chosen as a **shortlist** (most useful for RWX — Blast Radius), not an unfiltered
bibliography. Every entry was re-verified by live search on 2026-11-21; identifiers and URLs
are in `12_SOURCE_AND_EVIDENCE/SOURCE_REGISTER.csv` (S05–S18). Evidence class for all:
RESEARCH-SUPPORTED, with named transfer limitations. Adaptations built on them are INFERENCE or
HYPOTHESIS and live in `07_.../PRIMARY_ARCHITECTURE.md` and `ALGORITHM_NOTES.md`.

---

## R1. NameRTS — Effective and Safe Regression Test Selection for Python  **[highest applicability]**

- Citation: "Effective and Safe Regression Test Selection for Python", arXiv:2605.25356 (May 2026).
- Original algorithm: fine-grained RTS via **name-based dependency propagation** — models the
  Python program as name elements (modules, classes, functions, attributes) and conservatively
  over-approximates dependencies by direct name-element matching.
- Key idea: deliberate over-approximation at fine granularity to stay **safe** (never miss an
  affected test) in a language with dynamic features that defeat precise analysis.
- Experimental findings (as published): safety-oriented design with measurable selection
  reduction on Python projects (exact figures to be re-read from the paper during Phase 2 —
  do not quote from memory).
- Limitations: depends on name-capture completeness; over-approximation can still be broad on
  tightly-coupled code; published evaluation is on its own dataset, not on sqlglot.
- Python applicability: native (built for Python). RWX applicability: direct — selection
  safety is exactly our 300-s-miss problem.
- Adaptation: use name-element matching as the hedge tier (J-L1) and as a cross-check over our
  coverage graph; precompute its maps at build time (component A), not runtime.
- Required validation: reproduce its mapping on the pinned sqlglot tree; measure selection
  size and miss count against the 30 sample answers (Experiment E4).
- Public implementation: GitHub ZJU-CTAG/NameRTS (dataset + ground truth included). License:
  verify before any code reuse.

## R2. Ekstazi — Practical Regression Test Selection with Dynamic File Dependencies

- Citation: Gligoric et al., ISSTA 2015 (ACM).
- Algorithm: per-test **file-level dependency sets** collected by instrumentation; select tests
  whose dependency sets intersect changed files.
- Key idea: cheap, robust granularity (files) with strong adoption ergonomics.
- Findings (published): large selection reductions with high safety on Java ecosystems.
- Limitations: Java tooling; file granularity coarse for sqlglot's many small tests; dynamic
  collection needs test execution (build-time only for us; Q13).
- Python applicability: model transfers (dependency sets are language-agnostic); tooling does not.
- RWX applicability: fallback tier J-L2 (file-level broadening).
- Required validation: build file-level dependency sets for sqlglot tests from coverage or
  import analysis; measure reduction + misses (E4).

## R3. STARTS — STAtic Regression Test Selection

- Citation: Legunsen, Shi, et al., ICSE 2016 (ACM DL 10.5555/3155562.3155684).
- Algorithm: static RTS — compare declarations between versions; select tests touching changed
  declarations; no instrumentation or runtime information.
- Key idea: zero runtime cost; conservative static diffs.
- Limitations: Java; name/declaration granularity; can over- or under-select with refactors.
- RWX applicability: blueprint for our diff→symbol→tests path (B/C/D → I).
- Required validation: Experiment E4 against sample answers.

## R4. An Extensive Study of Static Regression Test Selection in Modern Software Evolution

- Citation: Legunsen, Hariri, Shi, et al., FSE 2016.
- Key value: long-horizon evidence on static RTS behavior across real evolution — warns that
  safety erodes as software drifts; informs our kind-aware recalibration policy.
- RWX applicability: supports the "never trust a stale map" freshness rules in F/J.

## R5. FineRTS — More Precise Regression Test Selection via Reasoning about ...

- Citation: Liu et al., 2023 (Cornell PDF, S10).
- Key idea: improve precision of static RTS via richer reasoning about change impact.
- RWX applicability: P2 refinement path for I (after the recall-first baseline works).
- Required validation: only if Phase 2 headroom exists (P2 task T18).

## R6. Graves et al. — An Empirical Study of Regression Test Selection Techniques

- Citation: Graves et al., 1998 (S11) — foundational empirical comparison of coverage-based RTS.
- Key value: defines the metrics that still govern RTS evaluation (precision/safety tradeoffs).
- RWX applicability: our metric definitions in `09_.../METRICS_AND_EXPERIMENT_STATUS.md`.

## R7. Comparing and Combining Analysis-Based and Learning-Based RTS

- Citation: Zhang et al., 2022 (S12).
- Key value: shows analysis-based RTS remains the reliable core; learning helps at margins.
- RWX applicability: supports the REJECTED-design call against an ML-first selector on 30
  commits (A7 verdict; ADR evidence).

## R8. Weiser — Program Slicing

- Citation: Weiser, IEEE TSE SE-10(4), 1984, DOI 10.1109/TSE.1984.5010248 (S16).
- Key idea: a slice = the program parts that can affect a criterion; conceptual basis for
  impact propagation (component H).
- Limitations: classic slicing assumes precise dataflow; Python dynamicity forces
  over-approximation — which our hedging policy absorbs.

## R9. Horwitz, Reps, Binkley — Interprocedural Slicing Using Dependence Graphs

- Citation: PLDI 1988 / TOPLAS 1990, ACM DOI 10.1145/77606.77608 (S14).
- Key idea: system dependence graphs make slicing interprocedural — the formal basis for
  graph reachability as impact propagation across modules (H).
- RWX applicability: our dependency graph is a pragmatic, over-approximated cousin; cite for
  correctness of the reachability formulation.

## R10. Graham — Bounds on Multiprocessing Timing Anomalies

- Citation: R. L. Graham, SIAM J. Appl. Math. 17(2):416–429, 1969, DOI 10.1137/0117039 (S13).
- Key idea: LPT scheduling has a (4/3 − 1/(3m)) worst-case ratio vs optimal makespan — the
  theoretical guarantee behind component L, which we then improve empirically with per-k search
  and slack hedging (lever L5).
- Transfer limitation: assumes known, independent jobs — true here because durations are
  recorded in tests.json (VERIFIED input), which is unusually favorable.

## Dropped from the shortlist (recorded, with reasons)

- DeFlaker (ICSE 2018): flaky-test detection — relevant context only; scoring has no flakiness
  channel (durations are recorded). Retained as background in SOURCE_REGISTER (S17), not in
  the active library.
- Elbaum et al. 2002 prioritization family (S15): prioritization affects order, and order does
  not affect this score (SCORING_MODEL §9). Repurposed only as the hedge-ranking heuristic.
- uRTS (2023) and the 2022 four-technique comparison (S18/S20): Java CI contexts; marginal for
  the Phase 2 start.

## Scientific evidence vs architecture hypotheses — the split

- Scientific: safety/selection tradeoffs, LPT bound, slicing formalism (R1–R10 above).
- Hypothesis: every number we predict for sqlglot (selection sizes, score reductions, hedging
  benefits) — to be established by Experiments E0–E8 (`09_.../METRICS_AND_EXPERIMENT_STATUS.md`).
