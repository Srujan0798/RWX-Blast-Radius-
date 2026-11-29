# RWX Blast Radius — Competitor Approach Classification

**Evidence Type:** [INFERRED] / [HYPOTHESIS] / [UNKNOWN]
**Date:** 2026-11-21

---

## 1. Investigation Scope

This document classifies potential and inferred approaches based on:
- Score ranges from the leaderboard
- Academic research on test impact analysis
- Official rules about permitted and prohibited methods
- General software engineering knowledge

**Important:** No competitor's actual implementation has been inspected. These classifications are hypotheses about what approaches COULD produce the observed scores, not claims about what any specific team is doing.

---

## 2. Approach Taxonomy

### Category A: Simple File-Based Selection
**Description:** Select tests based on filename matching between changed files and test files.

**Example:** If `sqlglot/parser.py` is changed, run `tests/test_parser.py`.

**Expected score range:** 400s–800s
**Why:** Misses tests in other files that depend on changed code. Misses import failures from transitive dependencies.

**Evidence:** This is the simplest possible approach. Teams scoring > 400s may be using something like this.

**Confidence that top teams use this:** VERY LOW — the best scores (136s) are far below what this approach could achieve.

---

### Category B: Test-File and Import Mapping
**Description:** Build a mapping from source modules to the test modules that import them (directly or transitively). Select all tests in reachable test modules.

**Example:** If `sqlglot/expressions.py` is changed, find all test files that import it (directly or through intermediates), run all tests in those files.

**Expected score range:** 200s–400s
**Why:** Catches module-level dependencies but misses line-level coverage dependencies and fixture dependencies.

**Evidence:** This is a standard approach in test impact analysis. The pytest-impacted tool (SRC-007) implements exactly this.

**Confidence that top teams use this:** MEDIUM — likely a component of most good solutions, but insufficient alone for elite scores.

---

### Category C: Coverage-Driven Selection
**Description:** Run the full test suite with coverage recording at build time. For each source line, record which tests execute it. At runtime, parse patches to find changed lines, look up covering tests in the coverage map.

**Example:** If line 42 of `sqlglot/parser.py` is changed, run all tests that executed line 42 during coverage recording.

**Expected score range:** 150s–300s
**Why:** Very precise for line-level changes. Catches runtime dependencies that import graphs miss.

**Evidence:** The KG-AST paper (SRC-005) found that static call-graph-based selection achieved ~85% recall. Coverage-driven selection could achieve higher recall by capturing actual execution paths.

**Confidence that top teams use this:** HIGH — this is the most likely core technique for elite-tier scores.

---

### Category D: AST-Based Analysis
**Description:** Parse changed files and test files using Python's AST module. Build a call graph or dependency graph at the AST level. Select tests whose ASTs reference changed functions/classes.

**Example:** If function `parse()` in `sqlglot/parser.py` is changed, find all test functions that call `parse()` (directly or transitively).

**Expected score range:** 180s–350s
**Why:** More precise than import mapping (function-level vs module-level). But Python's dynamic features (decorators, dynamic dispatch, runtime imports) create blind spots.

**Evidence:** pytest-diff-selector (SRC-008) implements AST-based call graph construction. The KG-AST paper used AST-level analysis.

**Confidence that top teams use this:** MEDIUM — may be used as a supplementary layer, but coverage maps are likely more effective for Python.

---

### Category E: Symbol-Level Impact Analysis
**Description:** Track individual functions, classes, and methods as symbols. Build a symbol dependency graph. When a symbol changes, select all tests that depend on it.

**Example:** If class `Expression` method `to_s()` is changed, find all tests that use `Expression.to_s()`.

**Expected score range:** 160s–320s
**Why:** More granular than file-level but shares AST limitations with dynamic Python features.

**Evidence:** This is a refinement of AST-based analysis. No direct evidence of competitors using it.

**Confidence that top teams use this:** LOW-MEDIUM — possible but less likely than coverage-driven approaches.

---

### Category F: Dependency Graphs
**Description:** Build a comprehensive dependency graph including imports, function calls, class inheritance, and fixture dependencies. Use graph traversal to find all reachable tests from changed code.

**Example:** Multi-layer graph: files → modules → functions → tests. Traverse from changed nodes to test nodes.

**Expected score range:** 140s–280s
**Why:** Combines multiple dependency types for higher recall.

**Evidence:** This is essentially the fusion of Categories B, D, and E.

**Confidence that top teams use this:** HIGH — the elite-tier scores likely require multi-layer graph analysis.

---

### Category G: Program Slicing
**Description:** Use static program slicing to identify all code that could be affected by a change. Select tests that exercise the sliced code.

**Example:** For a change to variable X in function Y, slice backward and forward to find all dependent code, then find tests that execute that code.

**Expected score range:** 150s300s
**Why:** Theoretically precise but computationally expensive and difficult for dynamic languages.

**Evidence:** Program slicing is well-studied but rarely used in practice for Python test selection due to complexity.

**Confidence that top teams use this:** LOW — likely too complex for the build-time budget and runtime constraints.

---

### Category H: Dynamic Test Execution
**Description:** Run tests during the decision phase to see which ones fail, then select only those.

**Example:** For each commit, apply the patch, run pytest, collect failing tests, output those.

**Expected score range:** 300s–600s+ (including CPU time)
**Why:** Perfect recall (catches all failures) but prohibitively expensive in CPU time and wall-clock time. Running pytest for each commit during the 3-minute batch is likely impossible.

**Evidence:** The rules explicitly allow "running sqlglot's tests while you decide" but note it is "allowed and charged here" (CPU time). [VERIFIED FACT — SRC-002]

**Confidence that top teams use this:** VERY LOW — CPU time is additive and would dominate the score. A team using this approach would score > 300s minimum (one miss penalty) plus all the test execution time.

---

### Category I: Historical Test-Impact Information
**Description:** Use past failure data to predict which tests are likely to fail for a given type of change.

**Example:** "Changes to parser.py usually break tests [X, Y, Z]."

**Expected score range:** 200s–400s
**Why:** Can be effective for common change patterns but fails on novel changes. Risk of overfitting.

**Evidence:** The KG-AST paper found that historical test-failure features improved recall in some projects but not others.

**Confidence that top teams use this:** LOW — the rules prohibit patch-to-test lookup tables. Historical information must be used carefully to avoid crossing into prohibited territory.

---

### Category J: Hybrid Static and Dynamic Analysis
**Description:** Combine build-time static analysis (coverage, import graphs) with limited runtime dynamic analysis for high-risk commits.

**Example:** Use static analysis for most commits, but run pytest dynamically for commits that touch core modules or have high risk scores.

**Expected score range:** 150s–300s
**Why:** Balances precision and cost. Dynamic analysis only for commits where static analysis is uncertain.

**Evidence:** This is a plausible advanced approach.

**Confidence that top teams use this:** MEDIUM — the best teams may use risk-stratified dynamic analysis for edge cases.

---

### Category K: Runtime-Aware Test Selection
**Description:** Consider test runtime durations when selecting tests. Prioritize short tests or optimize for worker scheduling during selection.

**Example:** When two tests have equal probability of failing, select the shorter one first for better worker packing.

**Expected score range:** 140s–280s
**Why:** Worker scheduling matters. Selecting tests with consideration for runtime can improve the busiest worker time.

**Evidence:** The scoring formula explicitly includes worker load. Optimal scheduling is a separate but related problem.

**Confidence that top teams use this:** MEDIUM — likely used as an optimization layer on top of test selection.

---

### Category L: Parallel Worker Optimization
**Description:** After selecting tests, optimize their distribution across workers to minimize the busiest worker's load.

**Example:** Use bin-packing algorithms (greedy, first-fit-decreasing) to distribute tests across up to 8 workers.

**Expected score range:** 140s–280s (improvement over naive scheduling)
**Why:** The scoring formula includes 2s per worker AND the busiest worker's load. Optimal scheduling can save 2–15s per commit.

**Evidence:** This is a well-studied bin-packing problem. Greedy largest-first is a standard approximation.

**Confidence that top teams use this:** HIGH — any team scoring below 200s almost certainly optimizes worker scheduling.

---

## 3. Inferred Approach of Elite-Tier Teams

### Hypothesis: Elite Teams Use Multi-Layer Fusion (Categories B + C + L)

**Description:**
1. **Build-time:** Generate coverage map (Category C) and import graph (Category B)
2. **Runtime:** Parse patch, look up affected tests in both maps, union the results
3. **Scheduling:** Apply optimized worker scheduling (Category L)
4. **Risk stratification:** For high-risk commits, select additional tests conservatively

**Why this hypothesis:**
- Coverage maps provide the highest recall for line-level changes
- Import graphs catch structural dependencies coverage might miss
- Worker optimization squeezes out the last 5–15 seconds
- Risk stratification prevents misses on edge cases

**Expected score:** 135s–160s (matches the elite tier)

**Confidence:** MEDIUM — this is the most plausible explanation for the observed scores, but other combinations could produce similar results.

---

## 4. What the Score Distribution Tells Us

### Tier > 400s: Likely Categories A or simple B
These teams have found basic optimizations but lack sophisticated analysis.

### Tier 200s–400s: Likely Categories B or C alone
These teams have built one type of static analysis map but not multiple layers.

### Tier 160s–200s: Likely Categories B + C or B + L
These teams have combined two techniques or optimized scheduling well.

### Tier < 160s: Likely Categories B + C + L with risk stratification
These teams have multi-layer analysis, optimal scheduling, and conservative selection.

### Tier < 140s: Likely Categories B + C + L + J (hybrid) with exceptional engineering
These teams may have additional optimizations like risk-stratified dynamic analysis or highly refined coverage maps.

**Confidence:** LOW for all tier-to-approach mappings — these are speculative inferences.

---

## 5. Approach Classification Summary Table

| Category | Description | Expected Score | Top Teams Likely Using? | Confidence |
|---|---|---|---|---|
| A | File-based selection | 400s–800s | No | HIGH |
| B | Import mapping | 200s–400s | Yes (component) | MEDIUM |
| C | Coverage-driven | 150s–300s | Yes (core) | HIGH |
| D | AST-based | 180s–350s | Maybe (supplementary) | MEDIUM |
| E | Symbol-level | 160s–320s | Maybe | LOW-MEDIUM |
| F | Dependency graphs | 140s–280s | Yes (fusion of B+C) | HIGH |
| G | Program slicing | 150s–300s | No | LOW |
| H | Dynamic execution | 300s–600s+ | No | VERY LOW |
| I | Historical impact | 200s–400s | Unlikely (rule risk) | LOW |
| J | Hybrid static/dynamic | 150s–300s | Maybe (elite only) | MEDIUM |
| K | Runtime-aware selection | 140s–280s | Maybe | MEDIUM |
| L | Worker optimization | 140s–280s | Yes | HIGH |

---

## 6. Our Planned Approach Classification

Based on P02 decisions (D08–D12), our planned approach falls into:
- **Category B:** Import graph (permitted, build-time)
- **Category C:** Coverage map (permitted, build-time)
- **Category D:** Call graph (permitted, build-time, AST-based)
- **Category L:** Worker optimization (algorithmic, no external data)
- **Risk stratification:** Hand-crafted heuristics (not learned from sample set)

This is a **Category F (Dependency Graphs) + L** approach with elements of J (risk-stratified conservative selection).

**Competitive positioning:** This approach, if well-executed, should place us in the elite tier (< 155s). With exceptional execution, it could challenge for first place (< 140s).
