# RWX Blast Radius — Phase 2 Resource Blueprint

**Protocol:** P04 — Final Deliverable
**Date:** 2026-11-21
**Time Remaining:** ~35 hours until cutoff

---

## 1. Blueprint Purpose

This document translates all P01–P04 research, intelligence, and capability mapping into an actionable Phase 2 implementation plan. It specifies what to build, in what order, with what resources, and with what success criteria.

---

## 2. Phase 2 Overview

**Phase 2 Goal:** Build, iterate, and submit a first-place competitive RWX Blast Radius selector.

**Phase 2 Duration:** ~35 hours (from P04 completion to competition cutoff)

**Phase 2 Structure:**
- **Hour 0–2:** Starter kit analysis and baseline establishment
- **Hour 2–8:** Core infrastructure (maps, selector, harness)
- **Hour 8–20:** Iteration and optimization
- **Hour 20–30:** Generalization hardening and submission
- **Hour 30–35:** Final submission selection and tie-breaking

---

## 3. Critical Path

The following tasks are on the critical path — any delay here delays the entire project:

### CP1: Download and Analyze Starter Kit (Hour 0–1)
**Owner:** A3 (Systems Engineer)
**Tasks:**
- Download blast-radius-sample.tar.gz
- Run `make sample` to establish baseline score
- Inspect tests.json (test count, runtime distribution)
- Inspect sample commits and answers (failure distribution, commit kinds)
**Success Criteria:**
- Baseline score confirmed (should be ~1,614.1s)
- Test count and runtime distribution documented
- Sample commit analysis complete
**Blockers:** None

### CP2: Build-Time Coverage Recording Test (Hour 1–2)
**Owner:** A4 (Graph Engineer) + A3 (Systems Engineer)
**Tasks:**
- Clone sqlglot at pinned commit
- Install pytest-cov and pytest-xdist
- Run full test suite with per-test coverage recording
- Measure build time and coverage map size
**Success Criteria:**
- Build completes within 10 minutes OR fallback plan activated
- Coverage map size documented
**Blockers:** None
**Decision Point:** If coverage recording exceeds 10 minutes, activate fallback (function-level coverage or import+call graph only).

### CP3: Build Import Graph (Hour 2–3)
**Owner:** A4 (Graph Engineer)
**Tasks:**
- Parse all Python files in sqlglot source and tests
- Extract import relationships
- Build forward and reverse import graphs
- Map test modules to test numbers
- Serialize as JSON
**Success Criteria:**
- All source modules covered
- All test modules mapped to test numbers
- Graph validation passes
**Blockers:** None (can proceed in parallel with CP2)

### CP4: Build Call Graph (Hour 3–5)
**Owner:** A4 (Graph Engineer)
**Tasks:**
- Parse AST of all Python files
- Extract function definitions and call relationships
- Build forward and reverse call graphs
- Map test functions to test numbers
- Serialize as JSON
**Success Criteria:**
- Call graph covers all source functions
- Reverse reachability from changed functions to tests works
**Blockers:** CP2 (if build-time budget is tight, call graph may be deferred)

### CP5: Implement Patch Parser (Hour 2–3)
**Owner:** A6 (Algorithm Engineer)
**Tasks:**
- Parse unified diff format
- Extract changed files, line numbers, and content
- Handle edge cases (file renames, binary files, empty patches)
**Success Criteria:**
- Correctly parses all 30 sample patches
- Extracts changed modules, lines, and functions accurately
**Blockers:** None (can proceed in parallel with CP2–CP4)

### CP6: Implement Test Selector (Hour 4–6)
**Owner:** A6 (Algorithm Engineer)
**Tasks:**
- Load precomputed maps (import graph, coverage map, call graph)
- Implement map lookup logic (changed modules → tests, changed lines → tests, changed functions → tests)
- Implement risk stratification (hand-crafted heuristics)
- Union results from all layers
**Success Criteria:**
- Selector runs on all 30 sample commits
- Recall measured against sample answers
**Blockers:** CP2, CP3, CP4 (maps must be available), CP5 (patch parser must be ready)

### CP7: Implement Worker Scheduler (Hour 5–6)
**Owner:** A6 (Algorithm Engineer)
**Tasks:**
- Greedy largest-first bin-packing
- Per-commit dynamic worker count selection (1–8)
- Cost calculation and optimal selection
**Success Criteria:**
- Worker scheduling reduces cost vs fixed strategies
- Handles edge cases (empty selection, single test, many tests)
**Blockers:** CP6 (needs selected test sets to schedule)

### CP8: Implement Output Generator and Validator (Hour 6–7)
**Owner:** A6 (Algorithm Engineer)
**Tasks:**
- Build output lines in memory
- Validate against all 8 rules before printing
- Atomic output (all or nothing)
- Send logs to stderr only
**Success Criteria:**
- Output passes all validation rules
- No partial output on failure
- Stdout is valid UTF-8
**Blockers:** CP6, CP7

### CP9: Build Dockerfile and Local Harness (Hour 3–5, ongoing)
**Owner:** A3 (Systems Engineer)
**Tasks:**
- Create Dockerfile with build-time map generation
- Create build.sh, test.sh, benchmark.py, validate.py
- Test cross-platform build (Apple Silicon → linux/amd64)
**Success Criteria:**
- Docker image builds successfully
- Local test harness runs selector and reports score
- Benchmark harness compares variants
**Blockers:** CP2 (for build-time coverage)

### CP10: First Working Submission (Hour 7–8)
**Owner:** A1 (Central Orchestrator) + All Agents
**Tasks:**
- Integrate all components
- Run end-to-end on sample set
- Validate output format
- Measure score, CPU time, misses
**Success Criteria:**
- Selector produces valid output for all 30 sample commits
- Score is computed and recorded
- No validation errors
**Blockers:** CP6, CP7, CP8, CP9

---

## 4. Iteration and Optimization (Hour 8–20)

After the first working submission, the focus shifts to iterative improvement:

### Iteration Loop
```
1. Identify optimization opportunity (from benchmark results)
2. Implement change (A6)
3. Run local benchmark (A5)
4. Compare to previous best (A5)
5. If improved:
   a. Run validation (A7)
   b. Run Docker test (A3)
   c. Submit (A1 approves)
6. If degraded:
   a. Profile (A5)
   b. Debug (A6)
   c. Iterate
```

### Optimization Priorities (in order)

#### Priority 1: Eliminate Misses (Hour 8–12)
**Goal:** Zero misses on sample commits
**Actions:**
- Analyze which commits have misses
- Determine which map layer is missing those tests
- Add supplementary logic (e.g., fallback to all tests in changed modules for high-risk commits)
- Validate on sample set
**Success Criteria:** 0 misses on all 30 sample commits
**Risk:** Over-selection may increase simulated seconds significantly

#### Priority 2: Worker Scheduling Optimization (Hour 10–12)
**Goal:** Minimize worker cost component
**Actions:**
- Compare fixed worker counts (1, 2, 3, 4) vs dynamic selection
- Test greedy largest-first vs alternative bin-packing strategies
- Measure per-commit cost improvement
**Success Criteria:** 5–15s total improvement over naive scheduling
**Risk:** Low — no miss risk

#### Priority 3: Risk Stratification Tuning (Hour 12–16)
**Goal:** Reduce over-selection on low-risk commits without increasing misses
**Actions:**
- Analyze sample commits for risk features (files changed, lines changed, module centrality)
- Correlate risk features with failure counts
- Tune conservative over-selection thresholds
- Test on sample set
**Success Criteria:** 10–30s improvement in simulated seconds with 0 misses
**Risk:** Medium — may cause misses if thresholds are too aggressive

#### Priority 4: CPU Optimization (Hour 14–18)
**Goal:** Reduce CPU time overhead
**Actions:**
- Profile selector hot paths
- Optimize map loading (use integer IDs, compact data structures)
- Optimize patch parsing (reduce string operations)
- Optimize set operations (precompute intersections where possible)
**Success Criteria:** 2–10s CPU time reduction
**Risk:** Low — no miss risk

#### Priority 5: Coverage Map Refinement (Hour 16–20)
**Goal:** Improve coverage map precision
**Actions:**
- Compare line-level vs function-level coverage recall
- Investigate coverage gaps (source files not exercised by test suite)
- Add supplementary coverage from import graph for uncovered files
**Success Criteria:** 2–5% recall improvement
**Risk:** Low — only adds tests, never removes

---

## 5. Generalization Hardening (Hour 20–30)

### GH1: Synthetic Patch Testing
**Goal:** Validate selector on patches that mimic unseen commit types
**Actions:**
- Create synthetic patches for files not well-represented in sample set
- Create patches that change fixtures, conftest.py, or test infrastructure
- Create patches with dynamic feature changes (decorators, metaprogramming)
- Run selector and verify it selects reasonable test sets
**Success Criteria:** Selector handles all synthetic patches without crashes; selections are reasonable

### GH2: Edge Case Testing
**Goal:** Ensure selector handles all edge cases correctly
**Actions:**
- Empty patch (no changes)
- Patch with only whitespace changes
- Patch with only comment changes
- Patch that adds new files
- Patch that deletes files
- Patch that renames files
- Patch that changes 100+ files
- Patch that touches core modules (parser, expressions, optimizer)
**Success Criteria:** Selector handles all edge cases without invalid output or crashes

### GH3: Output Validation Stress Testing
**Goal:** Ensure output is always valid under all conditions
**Actions:**
- Test with maximum test numbers
- Test with maximum worker counts
- Test with empty selections
- Test with all tests selected
- Test with Unicode in commit IDs (if possible)
- Test stdout size near 2 MB limit
**Success Criteria:** All validation rules pass under all test conditions

### GH4: Build Reproducibility Verification
**Goal:** Ensure final rebuild after cutoff produces identical environment
**Actions:**
- Build Docker image from scratch in clean environment
- Verify all dependencies are pinned
- Verify maps are generated identically
- Verify no external downloads from team-controlled addresses
**Success Criteria:** Clean build succeeds; maps are reproducible

---

## 6. Submission Strategy (Hour 30–35)

### Submission Principles
1. **Submit early and often** — tie-breaking advantage
2. **Every valid submission secures position** — even if not optimal
3. **Never submit without validation** — A7 pre-submission checklist is mandatory
4. **Monitor leaderboard** — track competitor score evolution

### Submission Timeline

| Time Window | Action | Rationale |
|---|---|---|
| Hour 7–8 | First valid submission | Secure tie-breaking position early |
| Hour 12–14 | Improved submission (0 misses, optimized scheduling) | Demonstrate competitive score |
| Hour 18–20 | Risk-stratified submission | Push into elite tier |
| Hour 24–26 | Refined submission (CPU optimized, coverage refined) | Challenge for top 5 |
| Hour 30–32 | Final optimized submission | Best possible score before cutoff |
| Hour 34–35 | Final submission (if improved) | Last chance for tie-breaking |

### Submission Checklist (A7 Responsibility)
- [ ] Validation harness passes (all 8 rules)
- [ ] Benchmark score recorded and compared to previous best
- [ ] Regression harness confirms improvement or acceptable tradeoff
- [ ] Dockerfile builds successfully from scratch
- [ ] Repository is public and all commits preserved
- [ ] Repository size < 20 MB
- [ ] Compliance review complete (no prohibited lookup tables)
- [ ] A1 (Central Orchestrator) approves submission

---

## 7. Resource Allocation During Phase 2

### Agent Time Budget (approximate)

| Agent | Hour 0–8 | Hour 8–20 | Hour 20–30 | Hour 30–35 |
|---|---|---|---|---|
| A1 (Orchestrator) | Architecture review, integration gates | Strategic decisions, pivot calls | Final strategy, submission approval | Final submission selection |
| A2 (Research) | Starter kit analysis documentation | Competitive tracking, intelligence updates | Final risk assessment | N/A |
| A3 (Systems) | Docker, harness, build system | Build optimization, submission prep | Reproducibility verification | Final build and submission |
| A4 (Graph) | Map construction (coverage, import, call) | Map refinement, coverage optimization | Generalization validation | N/A |
| A5 (Performance) | Baseline measurement | Benchmarking, profiling, optimization | Stress testing, edge case profiling | Final score confirmation |
| A6 (Algorithm) | Patch parser, selector, scheduler, output | Iteration, risk stratification, CPU opt | Edge case handling, synthetic patches | Final validation |
| A7 (QA/Compliance) | Validation script, compliance checklist | Pre-submission validation | Output stress testing | Final compliance review |

### Model Usage Budget

| Model Tier | Hour 0–8 | Hour 8–20 | Hour 20–30 | Hour 30–35 |
|---|---|---|---|---|
| HIGH-INTELLIGENCE | Architecture review, compliance | Strategic decisions, debugging | Final strategy | Submission approval |
| MEDIUM-TIER | Implementation, code review | Optimization, debugging | Edge case handling | Final validation |
| LOW-COST | Documentation, formatting | Log summarization | Checklist maintenance | Administrative |

---

## 8. Fallback Plans

### Fallback 1: Coverage Map Build Failure
**Trigger:** Full test suite coverage recording exceeds 10-minute build limit
**Action:**
1. Try pytest-xdist with 4 workers for parallel execution
2. If still too slow, use function-level coverage instead of line-level
3. If still too slow, pre-build coverage map locally and commit it (bypasses build-time execution)
4. If all above fail, drop coverage map and use import graph + call graph only
**Impact:** Score target shifts from < 140s to < 160s

### Fallback 2: High Miss Rate on Sample Set
**Trigger:** Selector misses > 0 tests on sample commits
**Action:**
1. Identify which map layer is missing the tests
2. Add conservative fallback: for any changed module, select ALL tests in that module
3. Increase risk stratification conservatism (lower thresholds for over-selection)
4. If still missing, add global fallback: select top 10% of tests by duration for any non-empty patch
**Impact:** May add 20–50s to simulated seconds but eliminates misses

### Fallback 3: Build or Runtime Failure
**Trigger:** Docker build fails or selector crashes at runtime
**Action:**
1. Debug with local Python execution (outside Docker)
2. Simplify selector (remove optional layers)
3. Ensure output validation is bulletproof
4. If all else fails, submit a conservative but working solution (import graph only, all changed modules' tests)
**Impact:** Score may be 200s+ but avoids zero score from build/runtime failure

### Fallback 4: Time Exhaustion
**Trigger:** < 6 hours remaining and selector is not yet competitive
**Action:**
1. Freeze feature development
2. Focus on output validation and compliance
3. Submit the best working solution, even if not optimal
4. A working submission with a moderate score is better than no submission
**Impact:** May not win first place but secures a valid entry

---

## 9. Success Metrics for Phase 2

### Milestone 1: Working Selector (Hour 8)
**Criteria:**
- Valid output for all 30 sample commits
- Score computed and recorded
- No build or runtime failures
**Target Score:** < 500s (baseline-beating)

### Milestone 2: Zero Misses (Hour 12)
**Criteria:**
- 0 misses on all 30 sample commits
- Worker scheduling optimized
**Target Score:** < 300s (competitive tier)

### Milestone 3: Elite Tier (Hour 20)
**Criteria:**
- Score < 175s on sample set
- Risk stratification tuned
- CPU optimized
**Target Score:** < 160s (elite tier threshold)

### Milestone 4: First-Place Contention (Hour 30)
**Criteria:**
- Score < 150s on sample set
- Generalization tested on synthetic patches
- Output validation stress-tested
**Target Score:** < 140s (first-place challenging)

### Milestone 5: Final Submission (Hour 35)
**Criteria:**
- Best possible score submitted
- Compliance verified
- Tie-breaking position secured
**Target Score:** <= 136.1s (match or beat current best)

---

## 10. Phase 2 Communication Protocol

### Status Updates
- Every 4 hours: A1 reports protocol state, current score, blockers, and next actions
- After each submission: A7 reports validation results, A5 reports benchmark comparison
- On critical blockers: Immediate escalation to A1

### Decision Points
The following decisions require A1 (Central Orchestrator) approval:
1. Dropping a map layer (coverage, call graph, fixture)
2. Changing risk stratification strategy significantly
3. Submitting a solution with a higher score than previous best (regression risk)
4. Final submission selection (which commit to score)
5. Activating a fallback plan

### Handoff Documentation
After each major component completion:
- Code is committed to the repository
- Component documentation is updated
- Integration test results are recorded
- Next owner is notified via dossier update
