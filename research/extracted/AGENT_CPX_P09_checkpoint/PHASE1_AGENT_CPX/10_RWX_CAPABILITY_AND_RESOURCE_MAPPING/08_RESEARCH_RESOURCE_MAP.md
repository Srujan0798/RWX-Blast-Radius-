# 08 — Research Resource Map (research → engineering decision)

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. I checked that each paper exists and read its abstract (VERIFIED FACT: existence/abstract). Full texts were not re-read in P04. Claims below are limited to what the abstracts state. Applying a paper's idea to RWX is my INFERENCE and is checked by the named experiment.

| Area | Source | What it establishes (abstract-level) | RWX engineering decision | Experiment / gate | Product-time form |
| --- | --- | --- | --- | --- | --- |
| Regression test selection (survey) | Yoo & Harman 2012, STVR 22(2) (S-084) | Defines minimisation, selection and prioritisation. "Test case selection seeks to identify the test cases that are relevant to some set of recent changes." | Frame RWX as **safe selection + cost-aware packing**. Minimisation is not our goal: dropping redundant tests can drop failing ones. | — | vocabulary, plus the safe-selection stance |
| RTS, dynamic file-level | Ekstazi, ISSTA 2015 (S-015) | file-level dependencies collected dynamically are a cheap and effective RTS granularity | G4/G5 at file and line granularity, built offline at eb11aec | E-P3-1 held-out misses | coverage map (data) |
| RTS, static | STARTS, ASE 2017 (S-021) | static class-level RTS without running tests | G2 import graph as the **safety net** for code that no test executes at eb11aec | E-P4-4 | import map (data) |
| RTS, hybrid granularity | HyRTS, ICSE 2018 (S-016) | mixes method and file granularity per change | Choose granularity by the kind of entity changed (line-covered vs class-body vs module constant), decided from **code structure** and not from labels (allowed G2, not P3). | E-P4-4 | rule ladder in the selector |
| Change impact analysis | Law & Rothermel, ICSE 2003 (S-091) | dynamic (path-profile) impact sets can be more accurate than call-graph analysis and more precise than static slicing | Prefer **observed coverage (dynamic)** over static call graphs (reject G10). Use static analysis only where no dynamic evidence exists. | E-P4-4 | — |
| Program slicing | Weiser, IEEE TSE 1984 (S-085) | statement-minimal slices are undecidable in general; data-flow analysis gives approximate slices | **Do not build a slicer** (cost, unsoundness). Read-site maps (G3) are a cheap approximation for module constants and class attributes. | E-P4-4 | symbol-reader map |
| Dependency analysis | STARTS (S-021) + Python import semantics | — | Import-breaking edits fail every test in the importing files (08/05). G2 reverse closure is mandatory. | corpus kinds: rename / delete / syntax error | import map |
| Static analysis tooling | Graphify README (S-047), E-P4-2 | deterministic tree-sitter extraction; EXTRACTED vs INFERRED edges | Dev-time cross-check only (E-P4-6) | E-P4-6 | — |
| Test prioritisation | Rothermel et al., IEEE TSE 2001 (S-088) | prioritising by coverage, incl. "additional" coverage, improved the rate of fault detection, even with cheap techniques | Order **free-capacity fill** (O-2) by additional-coverage of the changed code. Do not reorder for early detection: the score does not reward order. | E-P3-2 / O-2 | fill ordering |
| Test scheduling | Graham 1969 (S-022) | bounds for list scheduling (LPT) | packer: LPT over 1–8 workers + exact search when small (O-7) | property test vs brute force | packer |
| Uncertainty-aware selection | Predictive Test Selection, ICSE-SEIP 2019 (S-017) | learned models of test-failure probability | Use the **idea** of explicit uncertainty only, through hand-set global classes (G1 allowed). **No shipped trained model** (P5 / D-08). | — | confidence classes |
| Flaky tests / determinism | Luo et al., FSE 2014 (S-086) | top flakiness causes are async wait, concurrency and test-order dependency; 78 % of flaky tests are flaky when first written | Labeller runs each mutant **twice** on a 10 % sample. Any flaky test is excluded from accuracy metrics and handled conservatively. | labeller double-run | — |
| Mutation analysis | Jia & Harman, IEEE TSE 2011 (S-087) | mutants = small syntactic faults; mutation score measures test-set quality | Offline held-out mutant corpus as **evaluation only** (D-15). No shipped mutation tables (P4). | E-P3-1 | none |
| Differential testing | McKeeman 1998, DTJ 10(1) (S-090) | compare implementations on the same inputs | Selector candidate A vs B on the same corpus. Also selector vs "run-all" oracle on labelled mutants. | eval harness | none |
| Property-based testing | Claessen & Hughes, ICFP 2000 (S-089) | random inputs against stated properties | Packer properties (no test lost, load ≤ bound, deterministic). Parser robustness on odd patches (08/03). | unit tests | none |
| Low-overhead coverage | PEP 669 `sys.monitoring`, Python 3.12 (S-083) | monitoring with "a small set of events" costs orders of magnitude less than `sys.settrace`. Heavy `LINE` instrumentation is "better … but not by that much". | Optional faster offline coverage builder. A **build-time cost** item only, because coverage never runs at run time. | E-P4-7 (optional) | none |

## How research becomes a decision
paper claim → named RWX hypothesis → experiment with a pre-declared metric (misses first, seconds second) → DECISIONS entry. A paper alone never changes the product.

## Gaps (UNKNOWN)
- I found no published RTS evaluation on sqlglot or on a Python SQL-transpiler code base. All transfer from Java-centric RTS papers (Ekstazi, STARTS, HyRTS) is INFERENCE.
- No paper covers the RWX cost model (busiest worker + 2 s per worker + 300 s per miss). The packing economics come from our own derivation (08/02, P02).
