# 02 — REGRESSION TEST SELECTION FOUNDATIONS (RESEARCH AREA A)

P05 FILE 02 | AGENT A1 | 2026-11-21 | Evidence levels tagged per claim. Sources: R001–R005, R044 (01_RESEARCH_BIBLIOGRAPHY.csv).

## 1. The canonical taxonomy (verified definitions)

Yoo & Harman's survey abstract (STVR 2012, R004) defines the three problem classes — these are the terms of art the entire field uses:

- **Test-suite MINIMIZATION** "seeks to eliminate redundant test cases in order to reduce the number of tests to run" — a permanent change to the suite.
- **Regression-test SELECTION** "seeks to identify the test cases that are relevant to some set of recent changes" — per-change, suite untouched.
- **Test PRIORITIZATION** "seeks to order test cases in such a way that early fault detection is maximized" — same tests, different order.

[ABSTRACT, verbatim]

Conceptual separation matters operationally: minimization changes the suite identity (irreversible risk), selection changes which subset runs (repeatable per change), prioritization changes nothing about membership (only order). RWX's scoring contract selects and assigns; it never rewards order (file 11) and permanent minimization is not asked for by any official text.

Related-but-distinct problems in the same family: **modification identification** (which parts of the code changed — for RWX the patch IS given, so this is free), **test adequacy** (whether a suite covers enough of the program — orthogonal), **inclusiveness/precision** as measurement axes (below).

## 2. The Rothermel–Harrold framework (1996): four evaluation criteria

Rothermel & Harrold, "Analyzing Regression Test Selection Techniques", IEEE TSE 22(8):529–551, Aug 1996, DOI **10.1109/32.536955** [METADATA verified via S2/dblp; DOI corrected from an internal pointer 10.1109/32.511453 which does not resolve — logged in DECISIONS D-026]. Full text closed; the framework is standard field knowledge, flagged UNVERIFIED-wording where applicable:

- **Inclusiveness** — the degree to which the technique selects all tests that will expose faults in the modified program. A technique with inclusiveness 100% on all modifications is **safe**.
- **Precision** — the degree to which the technique omits tests that will not expose faults (i.e., avoids unnecessary re-runs).
- **Efficiency** — the cost of the technique (analysis + selection + rerun) relative to simply rerunning everything.
- **Practicality** — applicability in real settings: human effort, tooling assumptions, generality across languages and modification types.

Techniques are classified as **modification-triggers** (re-run tests triggered by changed code regions), **intelligent-subset** (analysis-based subsetting), and **other** (spec-based, history-based, ad hoc). [UNVERIFIED wording — framework content standard, record verified]

### RWX translation of the four criteria

| Criterion | RWX scoring term | Dominance |
| --- | --- | --- |
| Inclusiveness | 300 s per commit with ≥1 missed failing test | **Dominant**: one miss = 8.1× an optimal full-suite commit cost (36.82 s; scripts/p05_math_check.py) |
| Precision | 2 s per nonempty worker + duration sum on the busiest worker | Secondary: over-selection of a d-second test costs ~d/k on the critical path |
| Efficiency | Container CPU microseconds (our own planning program) | Tertiary: planning must stay in ms–sub-s CPU |
| Practicality | Must run unattended on pinned sqlglot in a 2 CPU/4 GB/3 min amd64 container | Hard constraint |

This table IS the scoring function read through a 1996 lens — the oldest framework in the field maps perfectly onto the newest competition.

## 3. The safe-RTS gold standard: Rothermel & Harrold 1997

"A safe, efficient regression test selection technique", **ACM TOSEM 6(2):173–210, April 1997, DOI 10.1145/248233.248262** [METADATA verified through Crossref + OpenAlex + S2 independently — the TOPLAS hypothesis raised during P05 planning was REFUTED; P04's "TOSEM 1997" stands; see DECISIONS D-025]. Venue note: R024/R025-era confusion between TOPLAS/TOSEM is common in secondary sources; this record is triple-sourced.

Verified abstract claims [ABSTRACT]: the algorithms "construct control flow graphs for a procedure or program and its modified version and use these graphs to select tests that execute changed code"; "we prove that, under certain conditions, the set of tests our technique selects includes every test from the original test suite that can expose faults in the modified procedure or program. Under these conditions our algorithms are safe."

Mechanism (standard presentation; full text closed — wording UNVERIFIED): build interprocedural CFGs for old and new versions; mark **modification-affected edges**; each test's edge set (captured via instrumented runs on the old version) is checked — **select test t iff its edge set intersects the modified edge set**. A selection is safe iff every test whose output could differ (a "mod-causing" test) is selected. The conditions behind the proof are the safety caveat: the edge marking must itself be conservative.

Why it is impractical at our scale (the reason RWX needs file/name-level over-approximation):
1. Per-test edge sets require instrumentation of every test run and storage of edge-level sets per test per version [UNVERIFIED wording; cost claim corroborated by later studies, e.g., Graves et al. 2000 line cited in Ekstazi's related work [FULL TEXT: Ekstazi §2 reports fine-grained FaultTracer end-to-end time 279% of RetestAll vs Ekstazi 76%]].
2. Interprocedural CFG construction with dynamic dispatch is exactly where Python defeats precise analysis (file 03, file 06).
3. Our miss penalty makes edge-level precision worthless relative to its cost: the dominant term is inclusiveness, not precision.

## 4. Suite design determines selection economy: Rothermel & Harrold 1998

"Empirical studies of a safe regression test selection technique", IEEE TSE 24(6):401–419, June 1998, DOI **10.1109/32.689399** [ABSTRACT verified via OpenAlex; OA PDF Cloudflare-blocked]. Verified abstract finding (verbatim): "test suite design can significantly affect the effectiveness of test selection, and coverage-based test suites may provide test selection results superior to those provided by test suites that are not coverage-based."

RWX consequence: the baseline test suite's structure determines how well ANY selection technique works on it. We cannot change sqlglot's suite, but we CAN spend free build time measuring it — the per-test coverage map is simultaneously (a) the dependency identity for Ekstazi-style selection, (b) the granularity refinement signal, and (c) the evidence base for judging how much selection headroom the pinned suite offers.

## 5. The systematic-review view (Engström et al. 2010)

Engström, Runeson, Skoglund, IST 52(1):14–30, Jan 2010, DOI 10.1016/j.infsof.2009.07.001 [METADATA verified via Crossref; OA mirror dead — full text UNREAD; content below is UNVERIFIED-wording, standard-knowledge level]: reviews ~36 primary RTS studies; distinguishes structural (code/coverage-based, static vs dynamic) from functional (spec/history-based) techniques; finds inclusiveness commonly reported and precision rarely; metrics too heterogeneous for meta-analysis; coarser granularity scales better in practice while finer granularity promises precision at prohibitive analysis cost.

RWX consequence: (a) our Phase 2 evaluation MUST report both safety (miss count) and precision (selected-test ratio, duration share) — the field's own blind spot must not be reproduced; (b) the review's granularity conclusion matches what the full-text reading of Ekstazi/STARTS independently confirms (file 05).

## 6. Minimization dangers (why RWX never minimizes)

Yoo & Harman [ABSTRACT + standard-knowledge UNVERIFIED details]: minimization is NP-hard; the greedy set-cover heuristic (Harrold–Gupta–Roffa 1993 [SECONDARY via survey]) removes tests that are "redundant" under a coverage criterion, but a removed test may be the only one exposing certain faults — permanent suite shrinkage trades one-time savings for lasting fault-detection loss. RWX scoring has no suite-maintenance term, so minimization offers no upside and pure downside. Not considered further except to note: Ekstazi's own "new/uncached tests always selected" rule exists precisely to avoid minimization-by-accident.

## 7. Safe vs unsafe: the formal distinction we must respect

| Property | Safe (formal) | Empirically safe | Unsafe |
| --- | --- | --- | --- |
| Definition | Provable: every fault-revealing test selected under stated conditions | Measured 0 misses on evaluated corpus | Known miss causes unhandled |
| Examples | R&H 1997 edge marking (given edge-capture correctness) [ABSTRACT]; Ekstazi given determinism + full dep capture [FULL TEXT] | NameRTS SafeR 99.6% on 500 commits [FULL TEXT]; STARTS 0 misses modulo reflection [FULL TEXT] | pytest-picked (file-name heuristic); --lf reruns; regex file mapping (BabelRTS SafeR 76.6% [FULL TEXT: NameRTS Table]) |
| RWX status | Achievable only via over-approximation whose exceptions we can enumerate | Our target posture with calibrated margins | Rejected |

The RWX-relevant nuance: **formal safety is conditional on the dependency model being a genuine over-approximation.** In Python the conditions (static resolvability of names, no dynamic imports, no reflection) provably fail (file 03/file 06), so our product posture is "empirically safe with enumerated exception classes + conservative fallback," and the calibration burden shifts to Phase 2 measurement (file 09).

## 8. Area-A conclusion list

1. Selection (never minimization, never order-only) is the RWX problem class. [R004 ABSTRACT]
2. The four criteria are the scoring function in disguise; inclusiveness dominates. [R002 + kit arithmetic]
3. Edge-level formal safety is the gold standard and is cost-prohibitive here; coarse-granularity over-approximation is the field's validated economical substitute. [R001, R006, R008]
4. Coverage-based suite design measurably improves selection — measure, don't assume, on the pinned suite. [R003 ABSTRACT]
5. Any Phase 2 claim must report safety AND precision with real durations. [R005]

Open questions carried to file 17: UQ-01 (does "DejaVu" appear in the TOSEM'97 text itself), UQ-02 (verbatim mod-causing definition — full text), UQ-03 (Engström exact class labels).
