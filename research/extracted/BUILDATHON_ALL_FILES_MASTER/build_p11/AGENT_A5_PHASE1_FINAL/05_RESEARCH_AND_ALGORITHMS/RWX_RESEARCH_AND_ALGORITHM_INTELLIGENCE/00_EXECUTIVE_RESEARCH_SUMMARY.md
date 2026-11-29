# 00 — EXECUTIVE RESEARCH SUMMARY

P05 FILE 00 | AGENT A1 | 2026-11-21 | PROTOCOL: P05 (Research Paper Intelligence, Algorithm Discovery & Scientific Integration)
Evidence discipline: every claim in this dossier carries an evidence level — FULL TEXT, ABSTRACT, METADATA (Crossref/S2/OpenAlex/arXiv record), REPO (source file inspected), DOCS (official documentation), or UNVERIFIED (explicitly flagged). All bibliographic records were resolved through Crossref / Semantic Scholar / OpenAlex / arXiv APIs by investigations R1a, R1b, R2, R3, R4 this cycle. Paper-reported numbers are never presented as RWX results.

## 1. Mission recap and method

P05 asked one question: which published methods give a genuine, rule-compliant technical advantage for RWX — selecting, per patch, the tests to run across up to 8 workers, where every missed failing test costs 300 s, every nonempty worker costs 2 s, and our container's CPU time is charged per microsecond?

Five investigations were executed (R1a foundations; R1b prioritization/empirical; R2 NameRTS deep dive; R3 dynamic + coverage; R4 static analysis, graphs, scheduling). R2 read the NameRTS paper in full via arXiv HTML and its repository file-by-file; R3 read Ekstazi, STARTS and DeFlaker in full from author-hosted PDFs; R4 read the PyCG preprint, DynaPyt preprint and the Williamson–Shmoys approximation-algorithms text; R1a/R1b verified bibliographic records and abstracts under a deadline budget (full texts of TOSEM'97/TSE'96/IST'10 are closed — content from those is explicitly marked UNVERIFIED where not quotable from abstract).

## 2. Headline findings (ranked by expected scoring impact)

1. **NameRTS is verified real, current, and directly readable — and its static core is build-time extractable.** "Names Are All You Need: Effective and Safe Regression Test Selection for Python" (Wang, Pradel, Liu; arXiv 2605.25356, accepted ISSTA 2026) reports 69.90% test-file skipping, 45.59% end-to-end time reduction, 99.6% affected-test safety across 500 commits of 10 Python projects (paper numbers, not RWX). Its name-based bipartite graph needs NO type inference and is over-approximate by construction. Critically, its own ablations show the build-time-only core (name propagation without runtime critical-function probes and without context-aware name matching) still reaches 44.42% test-file skipping — better than both published baselines (Ekstazi-style file selection 7.42%; BabelRTS 28.36%). [FULL TEXT]
2. **The 45.59%/69.90% numbers are averages over 10 projects and require runtime traces** (critical-function invocation evidence + monkey-patched import/getattr/getmembers capture). Neither is available at RWX runtime; the first can be synthesized at build time (free), the second can be replaced by conservative expansion. Our build-time variant should land near the "w/o CF" ablation band (48.46% skipping), not the headline. [FULL TEXT]
3. **Ekstazi's file-dependency memoization is the safest cheap backbone**: per-test file sets + checksums captured at baseline; select tests whose captured files changed. Full-text reading confirmed: coarse granularity beats fine-grained end-to-end (class > method; file > ECFG-edge in their comparisons), collection overhead is real but bounded, and safety rests on determinism plus "new/uncached tests always selected". Reported 32% average (54% long-suite) end-to-end reduction on 615 Java revisions. [FULL TEXT]
4. **A static import/name-graph backstop is required regardless of coverage**, because tests with no baseline record (new tests, dynamically imported code) have no coverage identity. STARTS (static type-dependency closure, no instrumentation) validated the pattern: avg 35.2% of tests selected, 81% offline end-to-end, with reflection as the only unsafety source in Java — the Python analogs are dynamic imports, getattr dispatch, module __getattr__, and runtime rebinding (all verified against CPython docs). [FULL TEXT + DOCS]
5. **Scheduling is not "always 8 workers".** With verified kit numbers (1620 tests, 103.047 s, largest single test 28.817 s = 28.0% of suite), cost(k) = LPT-makespan + 2k is minimized at k = 4 (36.82 s) for the full suite; any patch whose selected workload stays under the 28.8 s giant-test floor is best on k = 1 (e.g., a 10 s patch costs 12 s on one worker vs 44.8 s on eight). The published scheduling literature contains NO bound for our objective (makespan + per-machine fixed fee) — it is a nonstandard combination; LPT (4/3 − 1/(3m) worst case) plus an explicit k search is the defensible heuristic. [DOCS/kit + P (W&S theorems)]
6. **Prioritization has zero direct scoring value in RWX.** Worker load is the SUM of assigned test durations — ordering within or across workers cannot change the makespan or the fee. The ISSTA 2024 revisiting study (59 techniques, long-running CI suites) and Elbaum et al. FSE 2014 are valuable as evidence about WHICH tests matter (recent failures, short tests), but their techniques optimize time-to-failure, which RWX does not score. Their historical-failure inputs are also exactly what RWX bans at runtime. Rejected for the product; retained as intelligence. [ABSTRACT]
7. **Safety economics: one miss = 8.1× the cost of an optimal full-suite commit** (300 s vs 36.82 s). Over-selection is therefore almost free: adding even the largest test (28.8 s) to a 4-worker plan costs ~7.2 s on the critical path — break-even at a 2.4% probability that it prevents one miss. Inclusiveness dominates precision everywhere except where it is also nearly free (tiny patches). [kit arithmetic, code-verified]
8. **The empty-plan lever is large and measurable**: 12/30 of the sample commits are zero-break (kit answers, development-only). A confident "no impact" model saves the entire commit cost; break-even at P(miss | model says no impact) < 12.3%. Any such model must be calibrated by build-time simulation (synthetic mutation patches with ground truth), never assumed. [kit + arithmetic]
9. **License audit hardened the IP position**: NameRTS repo is Apache-2.0 with an UNFILLED copyright line; PyCG has NO license file; Ekstazi Apache-2.0; STARTS NCSA; DynaPyt/testmon MIT. Conclusion: understand algorithms from papers, re-implement independently; do not vendor code. [REPO]
10. **Citation corrections logged (V4, non-silent)**: DeFlaker = Bell, Legunsen, Hilton, Eloussi, Yung, Marinov, "DeFlaker: Automatically Detecting Flaky Tests", ICSE 2018, DOI 10.1145/3180155.3180164 (not ISSTA'18, not Bell/Kaiser/Mokhov); Elbaum et al. FSE 2014 DOI is 10.1145/2635868.2635910 (the 2635927 slot is a different paper); "A Comparison of Static, Dynamic, and Hybrid RTS" (FSE 2018) and an "FSE 2019 extensive study" DO NOT EXIST — cite Legunsen et al. FSE 2016 (DOI 10.1145/2950290.2950361) instead; Korel & Laski dynamic slicing = IPL 1988 + J. Systems & Software 1990; PyCG authors = Salis, Sotiropoulos, Louridas, Spinellis, Mitropoulos. R&H 1997 venue re-tested and CONFIRMED as TOSEM 6(2):173–210 (the TOPLAS hypothesis was refuted).

## 3. The five mechanisms we carry into Phase 2 (hypotheses, not decisions)

| # | Mechanism | Source | RWX form |
| --- | --- | --- | --- |
| M1 | Per-test file-coverage dependency map + content checksums | Ekstazi [FULL TEXT]; R&H 1998 suite-design finding [ABSTRACT] | Build-time coverage.py run at pinned commit; runtime = hash files touched by patch, select tests whose captured files changed |
| M2 | Name-based bipartite graph (module/class/function/shared-var/name; def/use edges) + propagation | NameRTS [FULL TEXT] | Build-time bytecode (co_names) + tree-sitter-style extraction; static core only, conservative expansions for ambiguous names |
| M3 | Static import graph with parent-package __init__ edges as backstop for uncovered/new tests | NameRTS import graph [FULL TEXT]; STARTS [FULL TEXT] | Reverse file→test index; over-approximate reachability |
| M4 | Score-aware worker allocation: LPT + adaptive k | Graham bounds [P via W&S]; kit arithmetic | k* = min(ceil(T'/Lmax'), balanced-cap); search k=1..8 explicitly per patch |
| M5 | Uncertainty-aware conservative expansion + empty-plan calibration | Area G synthesis | Ambiguous constructs (getattr/importlib/__getattr__) force expansion; "no impact" plans gated by measured P(miss) threshold |

## 4. What we reject (with reasons)

- All 59 test-case prioritization techniques as scoring devices (order cannot change load sums; history inputs banned). [kit semantics]
- Predictive/ML test selection trained on failure history (Machalica et al. 2019): input data banned at runtime and brushes the banned patch→tests table. [P04, reaffirmed]
- pytest --lf / lastfailed cache: banned historical failure→test lookup. [pytest DOCS]
- PyCG as a vendored dependency: recall 69.9% on real-world packages AND no license file. Its ideas are used conceptually. [P + REPO]
- Full program-slicing (SDG) machinery at runtime: cost and Python unsoundness; slicing = build-time refinement only. [P/M]
- DynaPyt at runtime: 1.2–16× overhead is disqualified; valuable offline as calibration ground-truth capture. [P]
- Copying NameRTS/Ekstazi/STARTS code: license/attribution mismatch with MIT-release requirement (NameRTS Apache-2.0 unfilled copyright; STARTS NCSA; Ekstazi Apache-2.0). Re-implement from papers. [REPO]

## 5. P05 verdict

The literature converges on exactly one competitive posture for RWX: **an over-approximate, build-time-computed, file-plus-name-level dependency model with coverage identity, conservative expansion on Python's dynamic constructs, per-patch adaptive worker allocation, and an empirically calibrated no-impact gate.** Nothing published violates the official runtime contract when adapted this way; the main residual risks are the granularity gap (paper safety is file-level; RWX penalty is per-test) and transferability (paper projects ≠ pinned sqlglot). Both are queued as Phase 2 experiments with objective pass/fail gates (files 15–16).

## 6. Acceptance-gate cross-map

| P05 §19 gate | Where satisfied |
| --- | --- |
| Primary sources examined | files 01–13 evidence levels; R2/R3/R4 full texts |
| Foundational RTS literature | file 02 |
| Python-specific techniques | files 03–04 |
| NameRTS dedicated analysis | file 04 (18-point + repo + license) |
| Static/dynamic/hybrid compared | files 05–06, 12 |
| Graph methods evaluated | file 07 |
| Selection vs prioritization distinguished | file 11 (+ §2 item 6 here) |
| Scheduling + scoring implications | file 10 (code-verified arithmetic) |
| Evidence + limitations documented | files 12, 17 |
| Licensing/reproducibility | file 13 |
| Ideas → measurable Phase 2 experiments | files 14–16 |
| Traceable references | file 01 CSV + per-claim source tags |
