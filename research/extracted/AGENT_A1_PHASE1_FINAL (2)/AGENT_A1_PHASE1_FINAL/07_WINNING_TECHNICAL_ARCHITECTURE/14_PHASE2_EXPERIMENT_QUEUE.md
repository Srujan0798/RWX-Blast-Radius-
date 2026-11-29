# 14 — Phase 2 Experiment Queue

All experiments below are proposed only. No product code, official starter or scorer has been executed as part of P07.

## E0 — Reproduce control baselines
- **Objective:** verify environment and scorer arithmetic.
- **Inputs:** official starter tarball, sample commits, `tests.json`, local answers and scorer.
- **Method:** run untouched starter; independently recompute score from output.
- **Control:** official starter score / retest-all baseline.
- **Measures:** validity, simulated score, misses, selector CPU, wall time, memory.
- **Pass:** exact score reproduction and valid output.
- **Fail:** any mismatch or invalid output; stop all architecture comparisons.

## E1 — Architecture A baseline
- **Objective:** establish conservative map-based selector.
- **Inputs:** permitted coverage/import/fixture maps and sample patches.
- **Method:** direct file + coverage + imports + fixtures union.
- **Control:** starter and retest-all.
- **Measures:** sample misses, selected count, simulated time, CPU.
- **Pass:** zero sample misses and score lower than comparator, or measurable value as fallback.
- **Fail:** unexplained misses; investigate map generation before adding complexity.

## E2 — Coverage granularity
- **Objective:** determine whether per-test coverage context adds useful selectivity.
- **Inputs:** pinned sqlglot baseline and tests.
- **Method:** compare file-level coverage and pytest-cov per-test context map.
- **Control:** same full test run/configuration without per-test contexts.
- **Measures:** mapping coverage, artifacts size, build time, CPU, candidate differences.
- **Pass:** better candidate precision without any held-out missed failure and compliance accepted.
- **Fail:** coverage incomplete, expensive or permission ambiguous.

## E3 — AST change-span mapping
- **Objective:** determine whether changed hunks map to reliable elements.
- **Inputs:** pinned source, sample patches.
- **Method:** stdlib AST interval index; map old/new changed line spans.
- **Control:** file-level A.
- **Measures:** mapping success, unmapped hunks, candidate sets, CPU, miss delta.
- **Pass:** adds useful candidate expansion or safely identifies scope with no new misses.
- **Fail:** span mapping unstable, runtime overhead high or misses caused by dynamic constructs.

## E4 — Name graph static variant
- **Objective:** measure value of baseline definition/use graph.
- **Inputs:** baseline AST/source and permitted map outputs.
- **Method:** build name-element bipartite graph; propagate changed elements.
- **Control:** A and B.
- **Measures:** candidate count, query CPU, graph size, new misses.
- **Pass:** adds useful tests or pruning gain with no new held-out misses, and metadata compliance cleared.
- **Fail:** miss, over-expansion, or unclear permission.

## E5 — D1 union ablation
- **Objective:** find marginal value of each evidence source.
- **Inputs:** candidates from A/B/C separately.
- **Method:** cumulative union in fixed order, source-by-source.
- **Control:** A only.
- **Measures:** selected set growth, missed commits, score, CPU.
- **Pass:** at least one layer improves score or robustness enough to justify its cost.
- **Fail:** layer adds complexity without useful score/safety impact.

## E6 — D2 selective corroboration
- **Objective:** test controlled pruning.
- **Inputs:** D1 candidate set and evidence provenance.
- **Method:** prune only according to explicit tested rule, maintain shadow trace.
- **Control:** D1 union.
- **Measures:** removed tests, missed failures, score, change-kind generalization.
- **Pass:** zero additional misses on held-out validation and score reduction.
- **Fail:** any unexplained new miss; disable pruning.

## E7 — E uncertainty policy
- **Objective:** validate categorical widening.
- **Inputs:** sample commits and synthetic parser/edge-case fixtures.
- **Method:** trigger fallback for unsupported/dynamic/global flags.
- **Control:** same selector without fallback.
- **Measures:** fallback frequency, misses, score, candidate expansion.
- **Pass:** no unsafe narrow result on covered cases and acceptable score.
- **Fail:** fallback does not cover known ambiguity classes or excessive CPU.

## E8 — Worker scheduling
- **Objective:** choose virtual worker partitions.
- **Inputs:** fixed selected test sets and rounded durations.
- **Method:** compare k=1,2,4,8; full k sweep; LPT; local swaps.
- **Control:** starter's assignment and single worker.
- **Measures:** simulated makespan +2k, algorithm CPU, determinism.
- **Pass:** lower objective on identical test set.
- **Fail:** complexity/CPU cost erases benefit or output instability.

## E9 — Selector CPU profiling
- **Objective:** measure actual whole-container CPU.
- **Inputs:** official-like runtime image and batch.
- **Method:** instrument startup, parsing, map load, graph traversal, scheduling, serialization.
- **Control:** A baseline.
- **Measures:** user+system CPU, peak RSS, wall time, `/tmp`, number of processes.
- **Pass:** candidate score gain exceeds CPU overhead.
- **Fail:** analysis layer's CPU exceeds simulated savings.

## E10 — Generalization / leave-one-kind-out
- **Objective:** reduce overfitting to 30 commits.
- **Inputs:** sample patch and answer labels for offline evaluator only.
- **Method:** group held-out by commit/change kind; never allow answer labels into runtime or metadata.
- **Control:** random split and baseline.
- **Measures:** zero-miss rate, selected durations, category-specific failure.
- **Pass:** robustness across held-out groups.
- **Fail:** tuning gains disappear for held-out changes.

## E11 — Compliance audit
- **Objective:** inspect all shipped metadata and dependencies.
- **Inputs:** build artifacts, repo, Dockerfile, maps.
- **Method:** content scan and provenance manifest.
- **Control:** official allow/prohibit rules.
- **Measures:** provenance completeness, prohibited mappings, artifact size.
- **Pass:** every artifact has allowed provenance and no answer lookup.
- **Fail:** ambiguous artifact without organizer clarification or any patch-to-failure answer.

## E12 — Final candidate lock
- **Objective:** select final version based on full score.
- **Method:** compare median of three valid official-style runs and safety outcomes; retain exact commit and build recipe.
- **Pass:** valid, reproducible, within time/resource caps, best measured score with acceptable miss record.
- **Fail:** any invalid run, instability, hidden-risk unresolved; revert to last known valid version.
