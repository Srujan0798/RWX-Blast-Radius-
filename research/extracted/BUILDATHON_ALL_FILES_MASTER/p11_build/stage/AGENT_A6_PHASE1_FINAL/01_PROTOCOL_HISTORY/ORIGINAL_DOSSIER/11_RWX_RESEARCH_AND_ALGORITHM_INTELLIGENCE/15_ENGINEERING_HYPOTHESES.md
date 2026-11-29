# 15 — ENGINEERING HYPOTHESES (P05 §14 — RESEARCH-TO-ENGINEERING TRANSLATION)

P05 FILE 15 | AGENT A1 | 2026-11-21 | Status: RESEARCH HYPOTHESES for Phase 2 — not design decisions. Every hypothesis carries the 12-field structure required by P05 §14. Compliance checks reference the official contract (S002 L29–L33, S005, kit). Cross-references: transfer matrix (14_), experiments (16_), risk models (09_).

## H-01 — Baseline coverage/hash dependency map (Ekstazi pattern, build-time)

1. **Research finding**: per-test dynamic file-dependency memoization selects 5–38% of entities with 32%/54% end-to-end savings on Java at production scale. [R006 FULL TEXT]
2. **Underlying mechanism**: memoization safety — a test whose captured dependency files all remain content-identical cannot change behavior for the observed run. [R006]
3. **Relevant RWX requirement**: A (repository understanding), C (baseline coverage); runtime contract (read patch + maps only).
4. **Proposed adaptation**: coverage.py `dynamic_context=test_function` + branch coverage in ONE build-time suite run at the pin → per-test {file: content-hash} + reverse file→tests index; runtime hashes patch-touched files and unions hits.
5. **Required input data**: kit tests.json (durations), patch paths, build-time suite execution.
6. **Required precomputed artifacts**: coverage SQLite → derived per-test file sets, file-hash table, reverse index (KB–MB scale).
7. **Official compliance check**: build-time test running explicitly sanctioned (S002 L30); no runtime network; artifact ≪ 20 MB; no history lookup. COMPLIANT.
8. **Computational cost**: build = one instrumented suite run (~103 s recorded duration + instrumentation overhead; well under 10-min/4-CPU build); runtime = hash lookups (ms).
9. **Expected benefit**: duration-weighted skipping concentrated in dialect/test-file isolation; measurable on replay.
10. **Potential failure**: import-collapse inflation (EkstaP 7.42% band) if coverage identity is polluted by import-time execution; flaky tests poison captured sets (Ekstazi's observed-run gap).
11. **Phase 2 experiment**: E-01.
12. **Objective pass/fail**: replay on sample commits → misses=0 on observed-run behavior AND per-commit duration savings recorded AND artifact <20 MB.

## H-02 — Name-based bipartite graph, static core (NameRTS donor)

1. **Research finding**: name-over-approximate bipartite graph (module/class/function/shared-var/name; Def/Use) + propagation achieves 44.42–69.90% test-file skipping bands depending on pruning tier; SafeR 99.6% with two enumerated failure classes (shared-state pruning; external callbacks). [R012 FULL TEXT]
2. **Underlying mechanism**: string-name matching over-approximates all dynamic dispatch; reachability scoped by import closure (Visible[t]) collapses name collisions; checksums localize changes. [R012]
3. **Relevant RWX requirement**: A, B (static analysis), D (impact analysis).
4. **Proposed adaptation**: bytecode co_names + tree-sitter extraction at build; tri-classification (self/cls narrowing; amb-attr keeps all); propagation over reverse indexes; NO runtime probes; NO evidence pruning beyond class/file context gates; shared-variable paths never pruned; external-callback sites (getattr registries) always seed.
5. **Inputs**: pinned .pyc set, patch content (paths+lines), maps.
6. **Artifacts**: element/name tables, Def/Use edge lists, per-test Visible sets, checksum tables, trigger registry.
7. **Compliance**: build-time static extraction sanctioned; runtime CPU = graph walk (ms). COMPLIANT. License: re-implemented from paper (D-028).
8. **Cost**: build seconds-scale; runtime single-digit ms (06 §5).
9. **Expected benefit**: skipping band 30–48% on comparable corpora (paper ablation floor 44.42% skipping); sqlglot-specific value unknown until measured.
10. **Failure**: name-collision explosion (mitigated by Visible[t]); opcode drift across CPython versions (pin interpreter); eval/exec-style constructs (audit at build).
11. **Experiment**: E-02 (static core) + E-03 (optional build-time probed run for critical pruning).
12. **Pass/fail**: static-core variant ≥30% duration-weighted skipping on sample replay at 0 misses in non-trigger classes (E-02); probed variant adds ≥10pp skipping with probed build <10 min and 0 misses (E-03).

## H-03 — Static import-graph backstop for uncovered/new tests (STARTS analog)

1. **Finding**: static closure with zero instrumentation: 35.2% selected, 81% offline end-to-end, safe modulo reflection. [R008 FULL TEXT]
2. **Mechanism**: static edges form a superset of runtime dependencies; closure converts per-type deps into per-test reachability. [R008]
3. **Requirement**: B, D; safety for tests without baseline records (new tests, dynamically imported modules).
4. **Adaptation**: import graph incl. parent `__init__` edges [R012 REPO]; reverse module→tests index; any patch-touched module with no coverage identity routes through this index.
5. **Inputs**: pin's module structure, patch paths.
6. **Artifacts**: reverse index + closure tables.
7. **Compliance**: COMPLIANT (build-time, no history).
8. **Cost**: negligible.
9. **Benefit**: closes the "no coverage record" hole that pure Ekstazi has; required for correctness on unseen-commit change kinds.
10. **Failure**: over-broad closure on star-shaped import graphs (measure).
11. **Experiment**: E-02b.
12. **Pass/fail**: uncovered-test subset fully covered by index; zero misses on synthetic new-test patches.

## H-04 — Two-tier checksums (file text → pyc elements)

1. **Finding**: xxh3_64 over canonicalized instruction tuples; file-level text checksums prefilter pyc recomputation. [R012 FULL TEXT + REPO checksum.py]
2. **Mechanism**: canonical bytecode serialization is whitespace/comment-insensitive and naming-stable; two-tier cuts recompute cost.
3. **Requirement**: B, F (worker allocation feeds on precise changed-set).
4. **Adaptation**: identical design, re-implemented; interpreter-pinned.
5. **Inputs**: pin sources; patch.
6. **Artifacts**: checksum tables (per file, per element).
7. **Compliance**: COMPLIANT.
8. **Cost**: build: compileall + hashing (seconds); runtime: consult.
9. **Benefit**: precise changed-element set feeds L2/L3 (fewer false expansions).
10. **Failure**: opcode table changes across versions (pin; assert interpreter version at build).
11. **Experiment**: E-02 component.
12. **Pass/fail**: changed-set precision validated on known sample diffs (zero false negatives vs patch hunks).

## H-05 — Function-range refinement over coverage (HyRTS/testmon-lite)

1. **Finding**: multi-granularity hybrid beats single granularity [R010 ABSTRACT]; block-checksum production pattern exists [R019 DOCS]; coarse-beats-fine end-to-end caveat [R006].
2. **Mechanism**: refine only where file-level hit is ambiguous; duration-weighted gains concentrate in large test files.
3. **Requirement**: C, E (test selection), worker economics.
4. **Adaptation**: per-test function-range table from the SAME coverage run; refine file hits to function hits only inside selected files; safety stays file-level.
5. **Inputs**: coverage map; patch hunks.
6. **Artifacts**: function-range → tests table.
7. **Compliance**: COMPLIANT.
8. **Cost**: negligible.
9. **Benefit**: median 2+ s per affected commit in large-file scenarios (to measure).
10. **Failure**: line-offset drift after edits (hunks resolve); new functions in unexecuted ranges (invisible → L2/L3 catch).
11. **Experiment**: E-06.
12. **Pass/fail**: measured duration saving ≥2 s median per commit AND union with L1 keeps misses=0.

## H-06 — Conservative expansion triggers (dynamic-construct guard)

1. **Finding**: NameRTS's two unsafe commits = shared-state pruning + external callbacks; DeFlaker quantifies coverage escape ~23%; CPython docs enumerate the dynamic constructs. [R012, R011, R023]
2. **Mechanism**: expansion is monotone-safe; triggers convert ambiguity into superset.
3. **Requirement**: G (safety/reliability), F.
4. **Adaptation**: build-time registry of dynamic-import sites, getattr registries, module `__getattr__`, shared-variable writers, eval/exec audit; runtime: trigger hit ⇒ expand to module closure or directory-level or full suite (tiered).
5. **Inputs**: pin AST/bytecode audit; patch paths.
6. **Artifacts**: trigger registry + tier rules.
7. **Compliance**: COMPLIANT.
8. **Cost**: negligible runtime; build audit seconds.
9. **Benefit**: prevents NameRTS-class misses; expected to fire rarely (sqlglot audit shows few sites) [REPO].
10. **Failure**: trigger over-firing collapses savings (measure fire rate).
11. **Experiment**: E-05/E-09.
12. **Pass/fail**: all synthetic dynamic-construct patches replay with misses=0; trigger fire rate recorded per commit class.

## H-07 — Calibrated no-impact gate (empty plan)

1. **Finding**: sample zero-break rate 40% (12/30) [kit]; empty plan costs 0 [kit]; break-even P(miss|empty) < 12.3% [p05_math_check.py].
2. **Mechanism**: statistical gate from measured P̂ with margin.
3. **Requirement**: G; scoring economics.
4. **Adaptation**: empty plan iff L1∪L2∪L3 all empty AND P̂(miss | all-empty) < θ0 (θ0 = 6.15% = 12.3%/2 safety factor; recalibrated per final build).
5. **Inputs**: calibration set (synthetic patches + sample commits, development-only).
6. **Artifacts**: threshold + calibration provenance record.
7. **Compliance**: COMPLIANT (no runtime history; calibration is build/dev-time; sample answers never mounted at runtime).
8. **Cost**: build-time calibration compute.
9. **Benefit**: up to full commit-cost savings on every confident zero-impact commit.
10. **Failure**: miscalibration on unseen change kinds (final re-calibration at final build; conservative θ).
11. **Experiment**: E-08.
12. **Pass/fail**: P̂ < θ0 with n≥100 patches and Wilson interval; gate fires at expected rate on sample replay.

## H-08 — Score-aware worker allocation (LPT + adaptive k)

1. **Finding**: cost(k)=LPT-makespan+2k optimized at k=4 full-suite (36.82 s vs 44.82 s at k=8); small patches → k=1; LPT bound 4/3−1/(3m). [p05_math_check.py; R035/R039]
2. **Mechanism**: makespan floor = largest selected test; fee term linear in k.
3. **Requirement**: F (worker allocation), scoring.
4. **Adaptation**: per-commit explicit k=1..8 search with LPT assignment; empty selection → zero workers.
5. **Inputs**: tests.json durations; selected set.
6. **Artifacts**: none (pure computation).
7. **Compliance**: COMPLIANT.
8. **Cost**: microseconds.
9. **Benefit**: 8 s per full-suite commit vs naive 8-worker plan; larger relative gains on small patches.
10. **Failure**: none identified (deterministic arithmetic).
11. **Experiment**: E-07.
12. **Pass/fail**: emitted plan cost ≤ LPT bound on synthetic workloads; k matches §3 rule on kit numbers.

## H-09 — Duration-stratified calibration design (from prioritization intelligence)

1. **Finding**: recency+duration dominate fault-proneness in modern CI [R014]; selection economy depends on suite design [R003].
2. **Mechanism**: stratifying calibration patches by duration class and diff class exposes where skipping is profitable.
3. **Requirement**: G calibration; E.
4. **Adaptation**: calibration matrix = diff-shape × duration-class; no runtime use.
5. **Inputs**: synthetic patches; sample commits (dev-only).
6. **Artifacts**: calibration ledger.
7. **Compliance**: COMPLIANT.
8. **Cost**: build/dev compute.
9. **Benefit**: sharper thresholds; honest variance reporting.
10. **Failure**: over-fitting to synthetic shapes (report per-class).
11. **Experiment**: E-04/E-08.
12. **Pass/fail**: calibration report with per-class Wilson intervals accepted into BENCHMARK_LEDGER.

## H-10 — Build-time probed baseline run (optional critical-pruning synthesis)

1. **Finding**: NameRTS's largest effectiveness lever (69.90 vs 48.46 skipping) requires prior-run invocation evidence. [R012]
2. **Mechanism**: the free build can SYNTHESIZE that evidence by running the suite once with probes.
3. **Requirement**: C; contract permits build-time test running. [S002 L30]
4. **Adaptation**: probe only expansion-heavy names (subset of 500); source-rewrite with automatic restore; assert clean diff after build.
5. **Inputs**: pin; probe machinery (re-implemented).
6. **Artifacts**: critical-name invocation table.
7. **Compliance**: COMPLIANT (build-time); must not leak into runtime image state.
8. **Cost**: one suite run + instrumentation (~minutes on 4 CPUs) — feasibility check E-03.
9. **Benefit**: up to +10–20pp skipping (paper band).
10. **Failure**: build-time budget breach; probe flakiness polluting evidence (restore + assert).
11. **Experiment**: E-03.
12. **Pass/fail**: probed build <10 min AND replay misses=0 AND ≥10pp skipping gain vs E-02; else revert to E-02 configuration.

## Rejected hypotheses (documented, not silent)

- R-H1 Prioritization of any form (score-irrelevant; history banned) — file 11.
- R-H2 Predictive/ML selection — inputs banned; banned-table adjacency — file 13 §3.
- R-H3 Runtime DynaPyt/PyCG/NameRTS-probes — CPU + contract + license.
- R-H4 Test-suite minimization — permanent risk, no scoring upside — file 02 §6.
- R-H5 Coverage-only selection — measured escape rate — file 08 §5.
- R-H6 "Always 8 workers" — arithmetically false — file 10 §3.
