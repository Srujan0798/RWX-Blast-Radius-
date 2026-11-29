# RWX Blast Radius — Phase 2 Experiment Queue

**Protocol:** P05
**Date:** 2026-11-21
**Mission:** Every experiment must move us measurably closer to first place. No experiments for curiosity. Only experiments that validate winning hypotheses.

---

## EXPERIMENT EXECUTION PHILOSOPHY

**Target:** < 135 seconds (beat current best: 136.1s)  
**Current best:** 136.1s (team 1212)  
**Theoretical lower bound:** 110–115 seconds  
**Margin for first place:** We need to be faster than 136.1s AND submit earlier for tie-breaking.

**Rule:** Every experiment has a go/no-go decision. If an experiment fails, we pivot immediately. No sunk-cost attachment to any approach.

---

## CRITICAL PATH EXPERIMENTS (Execute First — Block All Other Work)

### E1: Build-Time Coverage Recording Feasibility
**Hypothesis:** H2 (Coverage map is primary selection layer)  
**Purpose:** Determine if full sqlglot test suite coverage can be recorded within the 10-minute Docker build limit.  
**Procedure:**
1. Clone sqlglot at pinned commit
2. Install pytest-cov with dynamic contexts support
3. Run: `pytest --cov=sqlglot --cov-context=test -n 4` (4 parallel workers)
4. Measure total build time including coverage processing
5. Record coverage map size

**Success Criteria (PASS):**
- Total build time < 10 minutes
- Coverage map size < 15 MB
- Coverage data includes all source files

**Failure Criteria (FAIL):**
- Build time > 10 minutes after optimization
- Coverage map > 15 MB even with compression

**Go/No-Go Decision:**
- PASS: Proceed with line-level coverage as primary layer
- FAIL: Switch to function-level coverage (smaller, faster) or import+name-only approach

**Owner:** A3 (Systems Engineer) + A4 (Graph Engineer)  
**Time Budget:** 2 hours  
**Priority:** ABSOLUTE FIRST — all other experiments depend on this

---

### E2: Import Graph Recall Measurement
**Hypothesis:** H9 (Import graph alone is insufficient for first place)  
**Purpose:** Establish the baseline recall of import-graph-only selection.  
**Procedure:**
1. Parse all Python files in sqlglot to build import graph
2. For each of the 30 sample commits, extract changed modules
3. Run reverse import reachability to select tests
4. Compare selected tests to sample answers (actual failing tests)
5. Record: recall per commit, total selected tests, simulated cost

**Metrics:**
- Recall = (# failing tests in selection) / (# total failing tests)
- Over-selection = (# selected tests - # failing tests) / # failing tests
- Simulated cost = sum over commits of (max_worker_load + 2000 * num_workers)

**Success Criteria (PASS):**
- Recall >= 70% on sample commits
- Simulated cost < 500s (baseline-beating)

**Failure Criteria (FAIL):**
- Recall < 50% — import graph alone is catastrophically insufficient

**Go/No-Go Decision:**
- PASS: Import graph is viable baseline; proceed to layer fusion experiments
- FAIL: Investigate import graph construction bugs or patch parsing issues

**Owner:** A4 (Graph Engineer)  
**Time Budget:** 2 hours  
**Priority:** SECOND — establishes baseline for all layer comparisons

---

### E3: Coverage Map Recall Measurement
**Hypothesis:** H2 (Coverage map is primary selection layer)  
**Purpose:** Measure the recall of coverage-map-only selection.  
**Procedure:**
1. Build coverage map from E1 (or function-level fallback)
2. For each sample commit, extract changed lines/functions
3. Look up tests in coverage map
4. Compare to sample answers
5. Record: recall, over-selection, simulated cost

**Metrics:** Same as E2

**Success Criteria (PASS):**
- Recall >= 80% on sample commits
- Simulated cost < 400s

**Failure Criteria (FAIL):**
- Recall < 60% — coverage map has significant gaps

**Go/No-Go Decision:**
- PASS: Coverage map is the primary precision layer
- FAIL: Investigate coverage recording gaps; may need to include test files in coverage

**Owner:** A4 (Graph Engineer)  
**Time Budget:** 1 hour (depends on E1)  
**Priority:** THIRD — validates the most important layer

---

## HIGH-IMPACT EXPERIMENTS (Execute After Critical Path)

### E4: Multi-Layer Fusion Recall Measurement
**Hypothesis:** H1 (Multi-layer fusion achieves > 90% recall)  
**Purpose:** Measure the combined recall of import + coverage + name-based + call graph layers.  
**Procedure:**
1. Build all four map layers (or as many as available)
2. For each sample commit, compute per-layer selected tests
3. Compute union of all layers
4. Compare to sample answers
5. Record: per-layer recall, union recall, overlap between layers, simulated cost

**Metrics:**
- Per-layer recall
- Union recall
- Layer overlap matrix: what % of failing tests does each layer catch exclusively?
- Marginal contribution of each layer

**Success Criteria (PASS):**
- Union recall >= 90% on sample commits
- Zero misses on >= 27 of 30 commits

**Failure Criteria (FAIL):**
- Union recall < 85% — indicates fundamental gap in analysis approach

**Go/No-Go Decision:**
- PASS: Multi-layer architecture is validated; proceed to optimization experiments
- FAIL: Add additional layers (fixture map, broader fallback) or investigate alternative approaches

**Owner:** A6 (Algorithm Engineer)  
**Time Budget:** 3 hours  
**Priority:** FOURTH — validates the core architecture

---

### E5: Risk Stratification Threshold Calibration
**Hypothesis:** H3 (Hand-crafted risk stratification achieves zero misses)  
**Purpose:** Find the most aggressive risk thresholds that still achieve zero misses on sample commits.  
**Procedure:**
1. For each sample commit, extract risk features (files changed, lines changed, core module involvement, dynamic features)
2. Start with conservative thresholds (always fallback for any non-trivial change)
3. Iteratively relax thresholds, measuring miss count and over-selection cost
4. Find the threshold configuration with zero misses and minimum over-selection

**Metrics:**
- Miss count (must be 0)
- Over-selection penalty (extra simulated seconds vs no-fallback baseline)
- Risk level distribution across sample commits

**Success Criteria (PASS):**
- Zero misses on all 30 sample commits
- Over-selection penalty < 50s total across all commits

**Failure Criteria (FAIL):**
- Cannot achieve zero misses with any threshold configuration

**Go/No-Go Decision:**
- PASS: Risk stratification is calibrated and ready for submission
- FAIL: Make fallback more aggressive (e.g., always add all tests in changed modules)

**Owner:** A6 (Algorithm Engineer)  
**Time Budget:** 3 hours  
**Priority:** FIFTH — directly affects miss rate, the most important metric

---

### E6: NameRTS-Style Pruning Effectiveness
**Hypothesis:** H6 (NameRTS pruning with baseline traces provides > 85% recall)  
**Purpose:** Measure the recall and precision of name-based dependency propagation with and without pruning.  
**Procedure:**
1. Build NameRTS-style bipartite graph for sqlglot
2. Record baseline function call traces (from coverage data or sys.settrace)
3. Run name-based selection with: (a) no pruning, (b) context-aware pruning only, (c) full pruning
4. Compare recall and selected test counts for each variant
5. Compare to sample answers

**Metrics:**
- Recall for each pruning variant
- Selected test count for each variant
- Simulated cost for each variant

**Success Criteria (PASS):**
- Full pruning recall >= 85% on sample commits
- Full pruning selects < 50% fewer tests than no pruning

**Failure Criteria (FAIL):**
- Pruning reduces recall by > 10% — pruning is too aggressive

**Go/No-Go Decision:**
- PASS: Include NameRTS layer with pruning in final selector
- FAIL: Use unpruned name-based propagation (more conservative, higher recall)

**Owner:** A4 (Graph Engineer)  
**Time Budget:** 4 hours  
**Priority:** SIXTH — validates the most sophisticated layer

---

## OPTIMIZATION EXPERIMENTS (Execute After Architecture Validated)

### E7: Dynamic Worker Selection vs Fixed Strategy
**Hypothesis:** H4 (Dynamic worker selection saves 20–60s over fixed strategy)  
**Purpose:** Compare dynamic worker count selection to fixed strategies.  
**Procedure:**
1. For each sample commit, compute selected test set from E4
2. Calculate cost for fixed strategies: w=1, w=2, w=3, w=4 (always use same worker count)
3. Calculate cost for dynamic selection (optimal w per commit)
4. Compare total scores

**Metrics:**
- Total score for each strategy
- Per-commit worker count distribution
- Cost savings per commit

**Success Criteria (PASS):**
- Dynamic selection improves total score by >= 20s over best fixed strategy

**Failure Criteria (FAIL):**
- Improvement < 10s — not worth added complexity

**Go/No-Go Decision:**
- PASS: Implement dynamic worker selection in final selector
- FAIL: Use fixed 1-worker or 2-worker strategy (simpler, nearly as good)

**Owner:** A6 (Algorithm Engineer)  
**Time Budget:** 1 hour  
**Priority:** SEVENTH — secondary optimization

---

### E8: Line-Level vs Function-Level Coverage
**Hypothesis:** H5 (Function-level coverage is sufficient)  
**Purpose:** Determine if function-level coverage achieves recall within 5% of line-level.  
**Procedure:**
1. Build both line-level and function-level coverage maps
2. For each sample commit, compute selected tests using each map
3. Compare recall and simulated cost
4. Measure map size difference

**Metrics:**
- Line-level recall vs function-level recall
- Map size difference
- Build time difference

**Success Criteria (PASS):**
- Function-level recall >= 95% of line-level recall
- Function-level map size < 1 MB

**Failure Criteria (FAIL):**
- Function-level recall < 90% of line-level — line-specific dependencies matter for sqlglot

**Go/No-Go Decision:**
- PASS: Use function-level coverage (smaller, faster build)
- FAIL: Use line-level coverage (higher precision, larger map)

**Owner:** A4 (Graph Engineer)  
**Time Budget:** 2 hours  
**Time Budget:** 2 hours  
**Priority:** EIGHTH — affects build time and map size

---

### E9: Call Graph Marginal Contribution
**Hypothesis:** H7 (Call graph adds < 5% additional recall)  
**Purpose:** Measure whether call graph layer is worth its build complexity.  
**Procedure:**
1. Build call graph for sqlglot via AST analysis
2. For each sample commit, compute call-graph-only selected tests
3. Measure how many tests are selected by call graph but NOT by import+coverage+name_rts union
4. Compare to actual failing tests

**Metrics:**
- Call graph marginal recall = (# failures caught only by call graph) / (# total failures)
- Call graph build time
- Call graph map size

**Success Criteria (KEEP call graph):**
- Marginal recall >= 3% (catches >= 3% of failures that other layers miss)

**Failure Criteria (DROP call graph):**
- Marginal recall < 2% — not worth build complexity

**Go/No-Go Decision:**
- KEEP: Include call graph in final fusion
- DROP: Omit call graph; reduce build time and complexity

**Owner:** A4 (Graph Engineer)  
**Time Budget:** 2 hours  
**Priority:** NINTH — determines if call graph justifies its cost

---

## VALIDATION EXPERIMENTS (Execute Before Any Submission)

### E10: Synthetic Patch Safety Testing
**Purpose:** Validate selector on patches that stress safety boundaries.  
**Procedure:**
1. Create 10 synthetic patches:
   - Patch changing only comments/whitespace
   - Patch adding a new module
   - Patch deleting a module
   - Patch changing conftest.py
   - Patch changing a fixture
   - Patch using decorators extensively
   - Patch with dynamic imports
   - Patch changing core parser module
   - Patch changing expressions module
   - Empty patch
2. Run selector on each synthetic patch
3. Verify: no crashes, reasonable selections, no empty selection for non-empty patches

**Success Criteria:**
- Selector handles all synthetic patches without errors
- No empty selection for patches that change code
- Selections are reasonable (not empty, not full suite unless justified)

**Owner:** A7 (QA/Compliance)  
**Time Budget:** 2 hours  
**Priority:** BEFORE FIRST SUBMISSION

---

### E11: Output Validation Stress Test
**Purpose:** Ensure output is always valid under all conditions.  
**Procedure:**
1. Test with maximum test numbers
2. Test with empty selections
3. Test with all tests selected
4. Test with 8 workers
5. Test with 1 worker
6. Verify all 8 validation rules pass

**Success Criteria:**
- 100% validation pass rate across all test conditions

**Owner:** A7 (QA/Compliance)  
**Time Budget:** 1 hour  
**Priority:** BEFORE FIRST SUBMISSION

---

### E12: Docker Build Reproducibility
**Purpose:** Ensure clean build from scratch produces working selector.  
**Procedure:**
1. Clone repository to fresh directory
2. Run Docker build with --no-cache
3. Verify build completes within 10 minutes
4. Run selector on sample data
5. Verify output is valid

**Success Criteria:**
- Clean build succeeds
- Build time < 10 minutes
- Selector produces valid output

**Owner:** A3 (Systems Engineer)  
**Time Budget:** 1 hour  
**Priority:** BEFORE FIRST SUBMISSION

---

## EXPERIMENT SCHEDULE AND DEPENDENCIES

```
Hour 0-2:   E1 (Coverage build feasibility) — BLOCKER for E3, E8
Hour 2-4:   E2 (Import graph recall) — INDEPENDENT
Hour 3-4:   E3 (Coverage map recall) — DEPENDS on E1
Hour 4-7:   E4 (Multi-layer fusion) — DEPENDS on E2, E3
Hour 7-10:  E5 (Risk stratification)  DEPENDS on E4
Hour 10-14: E6 (NameRTS pruning) — DEPENDS on E4
Hour 14-15: E7 (Worker selection) — DEPENDS on E4
Hour 15-17: E8 (Coverage granularity) — DEPENDS on E1
Hour 17-19: E9 (Call graph marginal) — INDEPENDENT
Hour 19-21: E10 (Synthetic patches) — DEPENDS on all above
Hour 21-22: E11 (Output validation) — DEPENDS on all above
Hour 22-23: E12 (Docker reproducibility) — DEPENDS on all above
Hour 23+:   FIRST SUBMISSION — all experiments passed
```

**Critical path:** E1 -> E3 -> E4 -> E5 -> E10 -> E11 -> E12 -> SUBMISSION

---

## EXPERIMENT DECISION RECORD

| Experiment | If PASS | If FAIL | Pivot Action |
|---|---|---|---|
| E1 | Use line-level coverage | Use function-level or omit coverage | Switch to import+name-only |
| E2 | Import graph is viable baseline | Import graph recall < 50% | Debug patch parsing or graph construction |
| E3 | Coverage is primary layer | Coverage recall < 60% | Investigate coverage gaps |
| E4 | Multi-layer architecture validated | Union recall < 85% | Add fixture map + broader fallback |
| E5 | Risk thresholds calibrated | Cannot achieve zero misses | Make fallback always conservative |
| E6 | Include NameRTS with pruning | Pruning hurts recall > 10% | Use unpruned name-based propagation |
| E7 | Dynamic worker selection | Improvement < 10s | Use fixed 1-worker strategy |
| E8 | Use function-level coverage | Function-level < 90% of line-level | Use line-level coverage |
| E9 | Include call graph | Marginal recall < 2% | Omit call graph |
| E10 | Ready for submission | Any crash or invalid output | Fix bugs before submission |
| E11 | Output validation solid | Validation failures | Fix output generation before submission |
| E12 | Build reproducible | Build fails or times out | Optimize build process |

---

## WINNING METRICS DASHBOARD

Track these metrics after every experiment:

| Metric | Current | Target | First Place Required |
|---|---|---|---|
| Sample set recall | TBD | > 90% | 100% (zero misses) |
| Sample set misses | TBD | 0 | 0 |
| Sample set simulated cost | TBD | < 150s | < 136.1s |
| Build time | TBD | < 10 min | < 10 min |
| Map size | TBD | < 15 MB | < 20 MB |
| Selector runtime (30 commits) | TBD | < 30s | < 180s |
| Docker image size | TBD | < 100 MB | N/A |

**After every submission, update:**
- Leaderboard position
- Score gap to first place
- Score gap to theoretical lower bound
- Next optimization target
