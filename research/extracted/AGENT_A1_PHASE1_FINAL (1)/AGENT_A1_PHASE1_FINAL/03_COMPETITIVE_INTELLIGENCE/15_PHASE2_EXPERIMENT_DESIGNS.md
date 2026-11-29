# RWX Blast Radius — Phase 2 Experiment Designs

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** EXPERIMENT DESIGN

---

## 1. Experiment Design Philosophy

Every experiment must be:
1. **Minimal:** Test one hypothesis with the smallest possible scope
2. **Measurable:** Produce a clear pass/fail result with quantified metrics
3. **Actionable:** The result directly drives an architectural or implementation decision
4. **Fast:** Complete within 1–4 hours to maintain iteration velocity
5. **Reproducible:** Same inputs produce same outputs; documented procedure

---

## 2. Critical Path Experiments

### Experiment E1: Build-Time Coverage Recording Feasibility
**Hypothesis:** The full sqlglot test suite can be executed with per-test coverage recording within the 10-minute Docker build limit.
**Architecture:** All (coverage is foundational)
**Input:** sqlglot at pinned commit, pytest, pytest-cov, pytest-xdist
**Method:**
1. Clone sqlglot at pinned commit
2. Install pytest-cov with dynamic contexts
3. Run: `pytest --cov=sqlglot --cov-context=test -n 4`
4. Measure total execution time
5. Process coverage data into function-to-test mapping
6. Record map size
**Control:** Single-worker execution time as baseline
**Measured Output:** Build time (seconds), map size (KB), coverage completeness (% of source files covered)
**Correctness Criterion:** Build time < 600 seconds, map size < 15 MB, all source files have coverage data
**Performance Criterion:** N/A (feasibility, not performance)
**Failure Interpretation:** If build time > 600s, try function-level coverage, selective test modules, or local pre-build. If still failing, omit coverage layer and use import+NameRTS-only.
**Go/No-Go:** PASS → Use coverage as primary layer. FAIL → Use function-level or omit coverage.
**Owner:** A3 + A4
**Time Budget:** 2 hours

---

### Experiment E2: Import Graph Recall Measurement
**Hypothesis:** Import-graph-only selection achieves >= 70% recall on sample commits.
**Architecture:** A
**Input:** 30 sample commits with patches and answers, sqlglot source
**Method:**
1. Build import graph from AST analysis of all Python files
2. For each sample commit, extract changed modules from patch
3. Run reverse import reachability to select tests
4. Compare selected tests to sample answers
**Control:** Full test suite selection (100% recall, maximum cost)
**Measured Output:** Per-commit recall, total selected tests, simulated cost, miss count
**Correctness Criterion:** Recall >= 70% on >= 25 of 30 sample commits
**Performance Criterion:** Simulated cost < 500s (vs baseline 1614s)
**Failure Interpretation:** If recall < 50%, investigate patch parsing or import graph construction bugs. If 50–70%, import graph is viable as a supplementary layer but insufficient alone.
**Go/No-Go:** PASS → Import graph is viable baseline. FAIL → Debug and retry.
**Owner:** A4
**Time Budget:** 2 hours

---

### Experiment E3: Coverage Map Recall Measurement
**Hypothesis:** Coverage-map-only selection achieves >= 80% recall on sample commits.
**Architecture:** A, D
**Input:** 30 sample commits, coverage_map.json (from E1)
**Method:**
1. For each sample commit, extract changed functions/lines from patch
2. Look up tests in coverage map
3. Compare to sample answers
**Control:** Import-graph-only selection (E2 results)
**Measured Output:** Per-commit recall, total selected tests, simulated cost, miss count
**Correctness Criterion:** Recall >= 80% on >= 25 of 30 sample commits
**Performance Criterion:** Simulated cost < 400s
**Failure Interpretation:** If recall < 60%, investigate coverage recording gaps. May need to include test files in coverage or use line-level instead of function-level.
**Go/No-Go:** PASS → Coverage is primary precision layer. FAIL → Investigate coverage gaps.
**Owner:** A4
**Time Budget:** 1 hour (depends on E1)

---

### Experiment E4: Multi-Layer Fusion Recall Measurement
**Hypothesis:** Union of coverage + import + NameRTS + call graph achieves >= 90% recall on sample commits.
**Architecture:** D
**Input:** 30 sample commits, all map layers
**Method:**
1. Build all four map layers (or as many as available)
2. For each sample commit, compute per-layer selected tests
3. Compute union of all layers
4. Compare to sample answers
5. Measure per-layer recall, union recall, layer overlap
**Control:** Coverage-only (E3 results)
**Measured Output:**
- Per-layer recall: coverage, import, NameRTS, call graph
- Union recall
- Layer overlap matrix (% of failures caught by multiple layers)
- Marginal contribution of each layer
- Simulated cost for union selection
**Correctness Criterion:** Union recall >= 90% on >= 27 of 30 sample commits; zero misses on >= 27 commits
**Performance Criterion:** Simulated cost < 300s
**Failure Interpretation:** If union recall < 85%, indicates fundamental gap. Add fixture map or broaden fallback. If 85–90%, may be acceptable with conservative fallback.
**Go/No-Go:** PASS → Multi-layer architecture validated. FAIL → Add layers or investigate gaps.
**Owner:** A6
**Time Budget:** 3 hours

---

### Experiment E5: Risk Threshold Calibration
**Hypothesis:** Calibrated risk thresholds achieve zero misses on all 30 sample commits with < 50s total over-selection penalty.
**Architecture:** E
**Input:** 30 sample commits, per-commit risk features, E4 union selection results
**Method:**
1. For each sample commit, extract risk features (files changed, lines changed, core module flags, dynamic feature indicators)
2. Start with conservative thresholds (low risk_score thresholds = more fallback)
3. Iteratively relax thresholds, measuring miss count and over-selection cost
4. Find most aggressive thresholds with zero misses
5. Cross-validate: calibrate on 20 samples, validate on 10 held-out
**Control:** No fallback (E4 union selection only)
**Measured Output:**
- Miss count per threshold configuration
- Over-selection penalty (extra simulated seconds vs no-fallback)
- Risk level distribution across commits
- Threshold values for each risk factor
**Correctness Criterion:** Zero misses on all 30 sample commits
**Performance Criterion:** Over-selection penalty < 50s total across all commits
**Failure Interpretation:** If cannot achieve zero misses with any threshold, make fallback more aggressive (always add all tests in changed modules for any non-trivial change).
**Go/No-Go:** PASS → Risk thresholds calibrated and ready. FAIL → Use maximum conservatism.
**Owner:** A6
**Time Budget:** 3 hours

---

### Experiment E6: NameRTS Pruning Effectiveness
**Hypothesis:** NameRTS with context-aware pruning and baseline trace proxy achieves >= 85% recall on sample commits.
**Architecture:** C
**Input:** 30 sample commits, NameRTS bipartite graph, baseline execution traces
**Method:**
1. Build NameRTS bipartite graph for sqlglot
2. Record baseline function call traces (from coverage data or sys.settrace)
3. Run name-based selection with three variants:
   a. No pruning (full transitive propagation)
   b. Context-aware pruning only
   c. Full pruning (context-aware + baseline trace proxy)
4. Compare recall and selected test counts for each variant
**Control:** Coverage-only selection (E3 results)
**Measured Output:**
- Recall for each pruning variant
- Selected test count for each variant
- Simulated cost for each variant
- Pruning effectiveness (% reduction in selected tests)
**Correctness Criterion:** Full pruning recall >= 85% on >= 25 of 30 sample commits
**Performance Criterion:** Full pruning selects < 50% fewer tests than no pruning
**Failure Interpretation:** If pruning reduces recall by > 10%, use unpruned name-based propagation. If pruning has minimal recall impact but large selection reduction, use pruned version.
**Go/No-Go:** PASS → Include NameRTS with pruning in fusion. FAIL → Use unpruned or omit NameRTS.
**Owner:** A4
**Time Budget:** 4 hours

---

## 3. Optimization Experiments

### Experiment E7: Dynamic Worker Selection vs Fixed Strategy
**Hypothesis:** Dynamic worker count selection saves >= 20s total over the best fixed strategy.
**Architecture:** F
**Input:** E4 selected test sets for 30 sample commits, tests.json with durations
**Method:**
1. For each sample commit, compute selected test set
2. Calculate cost for fixed strategies: w=1, w=2, w=3, w=4 (always same worker count)
3. Calculate cost for dynamic selection (optimal w per commit)
4. Compare total scores across all 30 commits
**Control:** Fixed 3-worker strategy (common default assumption)
**Measured Output:**
- Total score for each fixed strategy
- Total score for dynamic selection
- Per-commit worker count distribution
- Cost savings per commit
**Correctness Criterion:** Dynamic selection improves total score by >= 20s over best fixed strategy
**Performance Criterion:** N/A
**Failure Interpretation:** If improvement < 10s, not worth added complexity. Use fixed 1-worker or 2-worker strategy.
**Go/No-Go:** PASS → Implement dynamic worker selection. FAIL → Use fixed strategy.
**Owner:** A6
**Time Budget:** 1 hour

---

### Experiment E8: Function-Level vs Line-Level Coverage
**Hypothesis:** Function-level coverage achieves recall within 5% of line-level coverage.
**Architecture:** D
**Input:** sqlglot test suite, sample commits
**Method:**
1. Build line-level coverage map (if E1 succeeded with line-level)
2. Derive function-level map from line-level data
3. For each sample commit, compute selected tests using each map
4. Compare recall and simulated cost
5. Measure map size difference
**Control:** Line-level coverage selection
**Measured Output:**
- Line-level recall vs function-level recall per commit
- Map size difference (KB)
- Build time difference
**Correctness Criterion:** Function-level recall >= 95% of line-level recall on >= 27 of 30 commits
**Performance Criterion:** Function-level map size < 1 MB
**Failure Interpretation:** If function-level recall < 90% of line-level, line-specific dependencies matter for sqlglot. Use line-level despite larger size.
**Go/No-Go:** PASS → Use function-level coverage. FAIL → Use line-level coverage.
**Owner:** A4
**Time Budget:** 2 hours

---

### Experiment E9: Call Graph Marginal Contribution
**Hypothesis:** Call graph layer adds >= 3% additional recall beyond coverage + import + NameRTS union.
**Architecture:** D
**Input:** 30 sample commits, call_graph.json, E4 per-layer results
**Method:**
1. Build call graph for sqlglot via AST Call node analysis
2. For each sample commit, compute call-graph-only selected tests
3. Calculate: call_graph_only_tests = call_graph_selection - union(coverage, import, name_rts)
4. Compare call_graph_only_tests to actual failing tests
5. Measure marginal recall
**Control:** Union of coverage + import + NameRTS (E4 results)
**Measured Output:**
- Call graph marginal recall (% of failures caught only by call graph)
- Call graph build time
- Call graph map size
**Correctness Criterion (KEEP):** Marginal recall >= 3%
**Performance Criterion (DROP):** Marginal recall < 2%
**Failure Interpretation:** If marginal recall < 2%, call graph is not worth build complexity. Omit from fusion.
**Go/No-Go:** KEEP if >= 3%, DROP if < 2%.
**Owner:** A4
**Time Budget:** 2 hours

---

## 4. Validation Experiments

### Experiment E10: Synthetic Patch Safety Testing
**Hypothesis:** Selector handles all edge-case patch types without crashes or invalid output.
**Architecture:** D+E+F
**Input:** 10 synthetic patches (see below)
**Method:**
1. Create 10 synthetic patches:
   a. Empty patch (no changes)
   b. Comment/whitespace-only change
   c. New module addition
   d. Module deletion
   e. conftest.py change
   f. Decorator definition change
   g. Dynamic import addition
   h. Core parser module change
   i. Core expressions module change
   j. Multi-file refactoring
2. Run selector on each patch
3. Verify: no crashes, reasonable selections, valid output format
**Control:** N/A
**Measured Output:**
- Crash count (must be 0)
- Empty selection count for non-empty patches (must be 0)
- Full-suite selection count (should be 2 for core module changes)
- Validation pass rate (must be 100%)
**Correctness Criterion:** 0 crashes, 0 empty selections for non-empty patches, 100% validation pass
**Performance Criterion:** N/A
**Failure Interpretation:** Any crash or invalid output indicates a bug that must be fixed before submission.
**Go/No-Go:** PASS → Ready for submission. FAIL → Fix bugs and re-run.
**Owner:** A7
**Time Budget:** 2 hours

---

### Experiment E11: Output Validation Stress Test
**Hypothesis:** Output is always valid under all conditions.
**Architecture:** D+E+F
**Input:** Edge-case test selections
**Method:**
1. Test with maximum test numbers (all tests selected)
2. Test with empty selection
3. Test with 1 test selected
4. Test with 8 workers
5. Test with 1 worker
6. Test with non-contiguous test numbers
7. Verify all 8 validation rules pass
**Control:** N/A
**Measured Output:** Validation pass rate per test condition
**Correctness Criterion:** 100% validation pass rate across all conditions
**Performance Criterion:** N/A
**Failure Interpretation:** Any validation failure indicates output generation bug.
**Go/No-Go:** PASS → Output generation is robust. FAIL → Fix output generation.
**Owner:** A7
**Time Budget:** 1 hour

---

### Experiment E12: Docker Build Reproducibility
**Hypothesis:** Clean build from scratch produces working selector within 10 minutes.
**Architecture:** D+E+F
**Input:** Fresh repository clone
**Method:**
1. Clone repository to fresh directory
2. Run `docker build --no-cache`
3. Verify build completes within 600 seconds
4. Run selector on sample data
5. Verify output is valid
**Control:** N/A
**Measured Output:** Build success/failure, build time, selector output validity
**Correctness Criterion:** Build succeeds, build time < 600s, selector produces valid output
**Performance Criterion:** N/A
**Failure Interpretation:** Build failure or timeout indicates build process issue. Optimize build steps, reduce map size, or pre-build locally.
**Go/No-Go:** PASS → Build is reproducible. FAIL → Fix build process.
**Owner:** A3
**Time Budget:** 1 hour

---

## 5. Experiment Dependency Graph

```
E1 (Coverage Feasibility)
  │
  ├──► E3 (Coverage Recall) ──► E4 (Multi-Layer Fusion)
  │                              │
E2 (Import Recall) ──────────────┤
  │                              │
  └──► E4 (Multi-Layer Fusion) ◄─┘
         │
         ├──► E5 (Risk Calibration)
         │
         ├──► E6 (NameRTS Pruning)
         │
         ├──► E7 (Worker Selection)
         │
         ├──► E8 (Coverage Granularity) [depends on E1]
         │
         └──► E9 (Call Graph Marginal)
                │
                └──► All optimization decisions made
                       │
                       ├──► E10 (Synthetic Patches)
                       │
                       ├──► E11 (Output Validation)
                       │
                       └──► E12 (Docker Reproducibility)
                              │
                              └──► FIRST SUBMISSION
```

**Critical Path:** E1 → E3 → E4 → E5 → E10 → E11 → E12 → SUBMISSION

---

## 6. Experiment Decision Matrix

| Experiment | If PASS | If FAIL | Pivot Action |
|---|---|---|---|
| E1 | Use line-level or function-level coverage | Use function-level or omit coverage | Switch to import+NameRTS-only |
| E2 | Import graph is viable baseline | Debug patch parsing or graph construction | Fix and retry |
| E3 | Coverage is primary layer | Investigate coverage gaps | Use import+NameRTS as primary |
| E4 | Multi-layer architecture validated | Union recall < 85%: add fixture map + broader fallback | Add more layers or investigate |
| E5 | Risk thresholds calibrated | Cannot achieve zero misses | Max conservatism: always add all module tests |
| E6 | Include NameRTS with pruning | Pruning hurts recall > 10% | Use unpruned or omit NameRTS |
| E7 | Dynamic worker selection | Improvement < 10s | Fixed 1-worker strategy |
| E8 | Use function-level coverage | Function-level < 90% of line-level | Use line-level coverage |
| E9 | Include call graph | Marginal < 2% | Omit call graph |
| E10 | Ready for submission | Any crash or invalid output | Fix bugs before submission |
| E11 | Output validation solid | Validation failures | Fix output generation |
| E12 | Build reproducible | Build fails or times out | Optimize build process |

---

## 7. Experiment Success Metrics Dashboard

Track after every experiment:

| Metric | Current | Target | First Place Required |
|---|---|---|---|
| Sample set recall | TBD | > 90% | 100% (zero misses) |
| Sample set misses | TBD | 0 | 0 |
| Sample set simulated cost | TBD | < 150s | < 136.1s |
| Build time | TBD | < 600s | < 600s |
| Map size | TBD | < 15 MB | < 20 MB |
| Selector runtime (30 commits) | TBD | < 30s | < 180s |
| Docker image size | TBD | < 100 MB | N/A |
