# RWX Blast Radius — Engineering Hypotheses

**Protocol:** P05
**Date:** 2026-11-21
**Mission:** Transform research findings into testable, competitive engineering decisions.

---

## WINNING MINDSET

This is not a participation exercise. The current best score is 136.1 seconds. Our target is < 135 seconds to claim first place. Every hypothesis below is evaluated against one criterion: does it move us measurably closer to a first-place submission?

---

## HYPOTHESIS 1: Multi-Layer Fusion Achieves > 90% Recall

**Research Basis:**
- NameRTS achieves 99.6% safety on 500 commits across 10 Python projects using name-based dependency propagation
- KG-AST reports ~85% recall with call-graph-based selection on 12 projects including sqlglot
- TSE 2021 confirms hybrid static+dynamic approaches outperform either alone for Python
- Ekstazi demonstrates that dynamic dependency tracking is safe and effective

**Hypothesis:** The union of import graph + coverage map + name-based propagation + call graph will achieve > 90% recall on the RWX evaluation set, with each layer catching dependencies the others miss.

**Mechanism:**
- Import graph catches module-level dependencies (safe for all import relationships)
- Coverage map catches execution-based dependencies (most precise for executed code)
- Name-based propagation catches symbol-level dependencies (handles Python dynamic features)
- Call graph adds function-level precision where static resolution succeeds

**Expected Benefit:** Near-zero misses on evaluation commits. The 300-second miss penalty makes this the single most important hypothesis.

**Phase 2 Experiment:**
1. Build all four map layers for sqlglot pinned commit
2. For each of the 30 sample commits, compute per-layer selected tests
3. Compare union to actual failing tests (from sample answers)
4. Measure: per-layer recall, union recall, overlap between layers

**Pass Condition:** Union recall >= 90% on sample commits (all failing tests selected for >= 27 of 30 commits)
**Fail Condition:** Union recall < 85% — indicates fundamental gap in analysis approach requiring architectural revision

**Confidence:** HIGH — NameRTS alone achieves 99.6% on a broader Python benchmark

---

## HYPOTHESIS 2: Coverage Map Is the Primary Selection Layer

**Research Basis:**
- Ekstazi demonstrates that dynamic dependency tracking (coverage) is safe and highly effective
- Coverage directly records execution relationships — no static analysis approximation
- TSE 2021 finds coverage-based selection is the most precise layer for Python
- NameRTS paper notes that coverage-based approaches are limited by eager importing but are still precise for executed code

**Hypothesis:** The coverage map alone will select > 70% of failing tests on sample commits, making it the highest-precision single layer.

**Mechanism:**
- Run full sqlglot test suite with per-test coverage recording (pytest-cov dynamic contexts)
- Build line-to-test mapping: for each source line, which tests executed it
- At runtime: for changed lines, look up tests in coverage map

**Expected Benefit:** Coverage map provides the most precise dependency information. If it captures 70%+ of failing tests, the other layers only need to catch the remaining 30%.

**Phase 2 Experiment:**
1. Build line-level coverage map for sqlglot
2. For each sample commit, identify changed lines
3. Look up tests for changed lines in coverage map
4. Compare to actual failing tests

**Pass Condition:** Coverage-only recall >= 70% on sample commits
**Fail Condition:** Coverage-only recall < 50% — indicates coverage recording failure or that most failures come from code not exercised in baseline

**Confidence:** HIGH — coverage is the gold standard for execution-based dependencies

---

## HYPOTHESIS 3: Hand-Crafted Risk Stratification Outperforms Learned Models

**Research Basis:**
- KG-AST paper: "richer features, tuning, and Poincaré embeddings did NOT improve results"
- Simple features (files changed, lines changed, module centrality) achieved 85% recall
- RWX rules prohibit patch-specific lookup tables and sample-set-trained models
- The 300-second miss penalty makes conservative over-selection always preferable to risky precision

**Hypothesis:** A hand-crafted risk stratification using simple commit features will achieve zero misses on sample commits with less over-selection than any learned model could provide.

**Mechanism:**
- Risk factors: num_files_changed, num_lines_changed, is_core_module, has_dynamic_features
- Risk levels: LOW (no fallback), MEDIUM (add all tests in changed modules), HIGH (add top 20% tests by duration), CRITICAL (add ALL tests)
- Thresholds calibrated on sample set to achieve zero misses with minimum over-selection

**Expected Benefit:** Zero misses without excessive over-selection. Simple heuristics are auditable, fast, and compliant with competition rules.

**Phase 2 Experiment:**
1. Analyze all 30 sample commits: extract risk features and actual failure counts
2. Test threshold combinations to find the most aggressive settings that still achieve zero misses
3. Measure over-selection cost (extra simulated seconds) for each threshold configuration

**Pass Condition:** Zero misses on all 30 sample commits with < 50s total over-selection penalty vs no-fallback baseline
**Fail Condition:** Cannot achieve zero misses with any threshold configuration — indicates fundamental coverage gap

**Confidence:** HIGH — KG-AST evidence strongly supports simple features; mathematical analysis shows over-selection is cheap vs miss penalty

---

## HYPOTHESIS 4: Dynamic Worker Selection Saves 20–60s Over Fixed Strategy

**Research Basis:**
- ISSTA 2024 LRTS confirms simple heuristics outperform sophisticated methods
- Bin-packing theory: LPT (largest-first greedy) provides 11/9-approximation guarantee
- RWX scoring: 2000ms per-worker penalty is large relative to typical test durations (50–200ms)
- Break-even analysis shows parallelism only helps for > 40 tests at d=100ms

**Hypothesis:** Dynamic worker count selection (trying w=1..8 and picking minimum cost) will save 20–60 seconds total across 30 commits compared to a fixed 3-worker strategy.

**Mechanism:**
- For each commit: compute greedy LPT schedule for w = 1 to min(8, num_selected_tests)
- Cost(w) = makespan + 2000 * w
- Select w with minimum cost
- Expected: most commits use 1 worker; a few large selections use 2–3 workers

**Expected Benefit:** 20–60s total score reduction. Small but meaningful in a race decided by single-digit seconds.

**Phase 2 Experiment:**
1. For each sample commit, compute selected test set
2. Calculate cost for fixed strategies (w=1, w=2, w=3, w=4)
3. Calculate cost for dynamic selection
4. Compare total scores

**Pass Condition:** Dynamic selection improves total score by >= 20s over best fixed strategy
**Fail Condition:** Improvement < 10s — not worth the added complexity; use fixed strategy

**Confidence:** MEDIUM-HIGH — mathematical analysis strongly supports this; actual savings depend on test duration distribution

---

## HYPOTHESIS 5: Function-Level Coverage Is Sufficient (Line-Level Not Required)

**Research Basis:**
- Line-level coverage maps are ~10x larger than function-level maps
- Function-level coverage captures the same high-level dependencies with smaller size
- The marginal precision gain of line-level over function-level may be small for Python test selection
- Build-time budget (10 minutes) may be tight for line-level coverage recording

**Hypothesis:** Function-level coverage will achieve recall within 5% of line-level coverage while reducing map size by ~10x, making it the optimal granularity for RWX.

**Mechanism:**
- Build both line-level and function-level coverage maps
- Compare recall on sample commits
- If function-level is within 5% of line-level, use function-level for smaller map and faster build

**Expected Benefit:** Smaller repository size (well under 20 MB), faster build time, faster runtime loading, with minimal recall loss.

**Phase 2 Experiment:**
1. Build line-level coverage map (if build time allows)
2. Derive function-level map from line-level data
3. Compare recall on all 30 sample commits
4. Measure map size difference

**Pass Condition:** Function-level recall >= 95% of line-level recall AND map size < 1 MB
**Fail Condition:** Function-level recall < 85% of line-level — indicates line-specific dependencies are important for sqlglot

**Confidence:** MEDIUM — depends on sqlglot's code structure; function-level may miss line-specific test dependencies

---

## HYPOTHESIS 6: NameRTS Pruning Without Execution Traces Still Provides Value

**Research Basis:**
- NameRTS RQ3 ablation: disabling critical-function pruning reduces effectiveness
- Critical-function pruning requires prior test execution traces
- RWX has only the pinned commit's test suite — we CAN record baseline execution traces
- Context-aware pruning (strategy 2) does not require execution traces

**Hypothesis:** NameRTS-style name-based dependency propagation with context-aware pruning and baseline execution traces as proxy for critical-function pruning will achieve > 85% recall on sample commits.

**Mechanism:**
- Build bipartite graph of code elements and names (definition + usage edges)
- Record which functions each test calls during baseline test suite execution (proxy for critical functions)
- Apply context-aware pruning: filter name matches by defining file/class context
- Select tests where reachability from test-used names reaches modified code elements

**Expected Benefit:** Catches symbol-level dependencies that coverage and import graph miss. Handles Python dynamic features (dynamic dispatch, decorators) conservatively.

**Phase 2 Experiment:**
1. Build NameRTS-style bipartite graph for sqlglot
2. Record baseline function call traces (or use coverage as proxy)
3. For each sample commit, run name-based reachability analysis
4. Compare selected tests to actual failing tests

**Pass Condition:** NameRTS-only recall >= 85% on sample commits
**Fail Condition:** NameRTS-only recall < 70% — indicates dependency cascades are too severe without full execution traces

**Confidence:** MEDIUM-HIGH — NameRTS achieves 99.6% with full traces; baseline traces should provide significant pruning value

---

## HYPOTHESIS 7: Call Graph Marginal Contribution Is Small (< 5% Additional Recall)

**Research Basis:**
- PyCG detects only 49% of call edges vs DynaPyt at runtime
- Call graphs are incomplete for Python due to dynamic typing
- NameRTS was specifically designed to AVOID call-graph-based selection for Python
- Import graph + coverage + name-based propagation may already catch most call-graph-detectable dependencies

**Hypothesis:** The call graph layer will add < 5% additional recall beyond the union of import graph + coverage map + name-based propagation.

**Mechanism:**
- Build call graph via AST analysis (function definitions and Call nodes)
- For each sample commit, compute call-graph-selected tests
- Measure how many tests are selected by call graph but NOT by the other three layers

**Expected Benefit:** If marginal contribution is small, call graph can be omitted to reduce build complexity and map size.

**Phase 2 Experiment:**
1. Build call graph for sqlglot
2. For each sample commit, compute per-layer and union selections
3. Measure: call_graph_only_tests = call_graph_selection - union(import, coverage, name_rts)
4. Compare call_graph_only_tests to actual failing tests

**Pass Condition (to KEEP call graph): call_graph adds >= 3% additional recall
**Fail Condition (to DROP call graph): call_graph adds < 2% additional recall

**Confidence:** MEDIUM — PyCG limitations suggest low marginal value, but some function-level dependencies may be missed by other layers

---

## HYPOTHESIS 8: Conservative Fallback for Core Module Changes Is Essential

**Research Basis:**
- sqlglot's parser.py and expressions.py are central to all SQL parsing
- Changes to core modules likely affect many tests across dialects and features
- NameRTS paper notes that changes to widely-used names trigger large dependency cascades
- The 300-second miss penalty makes any core-module miss catastrophic

**Hypothesis:** Any patch that modifies sqlglot/parser.py, sqlglot/expressions.py, or sqlglot/optimizer/ core files should trigger a HIGH or CRITICAL risk fallback, selecting all tests in affected modules or the full test suite.

**Mechanism:**
- Identify core modules: parser.py, expressions.py, optimizer/*.py, dialects/base.py
- If any changed file is in core module list: risk_level = HIGH or CRITICAL
- HIGH: add all tests in changed modules
- CRITICAL: add ALL tests (full suite)

**Expected Benefit:** Eliminates the most dangerous class of misses: core module changes that have broad but hard-to-track dependencies.

**Phase 2 Experiment:**
1. Identify which sample commits touch core modules
2. Measure miss rate for core-module commits with and without fallback
3. Measure over-selection cost of fallback

**Pass Condition:** Zero misses on core-module commits with fallback; over-selection cost < 30s per affected commit
**Fail Condition:** Fallback still misses tests — indicates dependencies outside module structure

**Confidence:** HIGH — core module changes are inherently high-risk; conservative fallback is mathematically justified

---

## HYPOTHESIS 9: Import Graph Alone Is Insufficient for First Place

**Research Basis:**
- NameRTS paper: file-level dependency analysis in Python is "fundamentally limited" by eager importing
- BabelRTS (file-level baseline) achieves only 28.36% test-file skipping vs NameRTS 69.90%
- BabelRTS safety is only 76.6% vs NameRTS 99.6%
- Current best score (136.1s) suggests elite-tier competitors use multi-layer approaches

**Hypothesis:** An import-graph-only selector cannot achieve a score competitive for first place. Multi-layer fusion is required.

**Mechanism:**
- Build import-graph-only selector as baseline
- Measure score on sample set
- Compare to multi-layer selector score

**Expected Benefit:** Quantifies the value of multi-layer fusion. Expected import-only score: 200–400s. Expected multi-layer score: 120–160s.

**Phase 2 Experiment:**
1. Build import-graph-only selector
2. Run on sample set
3. Record score and miss count
4. Compare to multi-layer selector

**Pass Condition:** Multi-layer score improves by >= 100s over import-only
**Fail Condition:** Improvement < 50s — indicates layers have high overlap and marginal value is low

**Confidence:** HIGH — NameRTS and KG-AST both demonstrate significant gains from fine-grained analysis

---

## HYPOTHESIS 10: Zero Misses on Sample Set Is Necessary but Not Sufficient for First Place

**Research Basis:**
- The 300-second miss penalty makes even one miss catastrophic to the score
- Current best: 136.1s for 30 commits = ~4.5s average per commit
- One miss adds 300s = more than doubles the best score
- However, zero misses alone does not guarantee first place — over-selection must also be minimized

**Hypothesis:** Achieving zero misses on the 30 sample commits is a necessary condition for first place, but the winner will be determined by which team minimizes over-selection while maintaining zero misses.

**Mechanism:**
- All competitive submissions will achieve zero misses (or close to it)
- The differentiator is simulated seconds: how many unnecessary tests are selected
- Worker scheduling optimization adds 10–60s of differentiation
- Risk stratification precision adds 20–100s of differentiation
- Layer fusion efficiency adds 10–50s of differentiation

**Expected Benefit:** Focuses optimization effort on the right target. After zero misses are achieved, every unnecessary test selection is a lost opportunity.

**Phase 2 Experiment:**
1. Establish zero-miss baseline (conservative selector that selects all tests for every commit)
2. Measure baseline score (will be very high due to over-selection)
3. Iteratively refine selector to reduce over-selection while maintaining zero misses
4. Track score improvement per optimization

**Pass Condition:** Zero misses achieved with total score < 150s on sample set
**Fail Condition:** Cannot achieve zero misses with any configuration — indicates fundamental analysis gap

**Confidence:** HIGH — zero misses is the floor; over-selection minimization is the ceiling

---

## HYPOTHESIS PRIORITY RANKING

| Priority | Hypothesis | Impact on Score | Confidence | Experiment Order |
|---|---|---|---|---|
| 1 | H1: Multi-layer fusion > 90% recall | CRITICAL (300s per miss) | HIGH | 1 |
| 2 | H3: Risk stratification zero misses | CRITICAL (300s per miss) | HIGH | 2 |
| 3 | H8: Core module fallback essential | CRITICAL (prevents worst misses) | HIGH | 3 |
| 4 | H2: Coverage map primary layer | HIGH (determines base precision) | HIGH | 4 |
| 5 | H10: Zero misses necessary not sufficient | HIGH (focuses optimization target) | HIGH | 5 |
| 6 | H6: NameRTS pruning with baseline traces | HIGH (+10-15% recall potential) | MEDIUM-HIGH | 6 |
| 7 | H4: Dynamic worker selection saves 20-60s | MEDIUM (marginal but meaningful) | MEDIUM-HIGH | 7 |
| 8 | H5: Function-level coverage sufficient | MEDIUM (affects build time and map size) | MEDIUM | 8 |
| 9 | H7: Call graph marginal contribution < 5% | LOW-MEDIUM (build complexity tradeoff) | MEDIUM | 9 |
| 10 | H9: Import-only insufficient for first place | LOW (baseline confirmation) | HIGH | 10 |

---

## EXPERIMENT-DECISION LINKAGE

Each hypothesis experiment directly drives an architectural decision:

| Hypothesis | If PASS | If FAIL |
|---|---|---|
| H1 | Proceed with 4-layer fusion architecture | Add additional layers or investigate alternative approaches |
| H2 | Coverage map is primary layer; optimize around it | Investigate coverage recording issues; use import+name as primary |
| H3 | Use calibrated risk thresholds in final selector | Make fallback more conservative; add global fallback for all commits |
| H4 | Implement dynamic worker selection | Use fixed 1-worker strategy (simpler, nearly as good) |
| H5 | Use function-level coverage (smaller, faster) | Use line-level coverage (more precise, larger) |
| H6 | Include NameRTS layer in fusion | Omit NameRTS; rely on import+coverage+call graph |
| H7 | Include call graph in fusion | Omit call graph; reduce build complexity |
| H8 | Implement core-module fallback rule | Make ALL module changes trigger fallback (more conservative) |
| H9 | Confirms multi-layer investment is justified | Re-evaluate entire approach; consider alternative strategies |
| H10 | Focus Phase 2 on over-selection minimization | First achieve zero misses, then optimize precision |
