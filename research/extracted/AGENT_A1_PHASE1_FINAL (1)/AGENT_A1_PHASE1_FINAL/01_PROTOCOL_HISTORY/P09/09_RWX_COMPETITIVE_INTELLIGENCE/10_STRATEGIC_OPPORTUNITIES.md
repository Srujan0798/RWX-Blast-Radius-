# RWX Blast Radius — Strategic Opportunity Register

**Evidence Type:** [INFERRED] / [HYPOTHESIS]
**Date:** 2026-11-21

---

## Opportunity Ranking Methodology

Each opportunity is ranked by:
- **Competitive Impact:** Potential score improvement (seconds)
- **Implementation Complexity:** Engineering effort required
- **Evidence Strength:** How well-supported the opportunity is
- **Risk Level:** Chance of negative impact or miss increase
- **Phase 2 Experiment:** How to validate the opportunity

---

## Rank 1: Multi-Layer Static Analysis Fusion

**Name:** Import Graph + Coverage Map + Call Graph Union

**Technical Principle:** Each static analysis layer captures different types of dependencies. The union of all three maximizes recall (minimizes misses) while the intersection of any two provides precision guidance.

**Relevant Scoring Mechanism:** Miss penalty = 300s per commit. Maximizing recall directly prevents the largest score penalty.

**Potential Improvement:** 50–150s (difference between competitive tier and elite tier)

**Implementation Complexity:** MEDIUM
- Import graph: Parse Python imports, build reverse dependency graph
- Coverage map: Run full test suite with coverage recording, map lines to tests
- Call graph: Parse ASTs, build caller-callee relationships, compute reverse reachability

**Available Evidence:**
- KG-AST paper (SRC-005): Static call-graph selection achieved ~85% recall across 12 projects
- pytest-impacted (SRC-007): Import graph selection works in practice
- pytest-diff-selector (SRC-008): AST call graph selection works in practice

**Unknowns:**
- Exact sqlglot test count and runtime distribution
- Coverage map file size within 20 MB repo limit
- Build-time test suite execution time within 10-minute limit

**Risk Level:** LOW — each layer is independently valuable; union only adds tests, never removes them

**Required Phase 2 Experiment:**
1. Download starter kit
2. Run full test suite with coverage
3. Build import graph and call graph
4. Evaluate each layer and the union on the 30 sample commits
5. Measure recall (miss rate) and precision (over-selection)

**Priority:** HIGHEST — this is the core competitive differentiator

---

## Rank 2: Optimal Worker Scheduling

**Name:** Per-Commit Dynamic Worker Count with Greedy Bin-Packing

**Technical Principle:** The scoring formula includes both max worker load AND 2s per worker. The optimal worker count depends on the test runtime distribution for each commit. Trying 1–8 workers and selecting the minimum cost is computationally cheap and can save 2–15s per commit.

**Relevant Scoring Mechanism:** `cost = max_load + 2 * num_workers`

**Potential Improvement:** 30–120s (for 30 commits, 1–4s per commit)

**Implementation Complexity:** LOW
- For each commit's selected tests, try worker counts 1 to min(8, num_tests)
- Use greedy largest-first bin-packing for each worker count
- Select the worker count with lowest total cost

**Available Evidence:**
- Bin-packing is a well-studied problem; greedy largest-first gives reasonable approximations
- The scoring formula is explicit about worker costs

**Unknowns:**
- Test runtime distribution (needed to quantify potential savings)
- Whether the best teams already do this (likely yes)

**Risk Level:** VERY LOW — this is a pure optimization with no miss risk

**Required Phase 2 Experiment:**
1. Load tests.json from starter kit
2. For each sample commit's selected tests, compare fixed worker counts vs optimal
3. Measure total cost difference

**Priority:** HIGH — easy win, no downside

---

## Rank 3: Build-Time Coverage Optimization

**Name:** Full Test Suite Coverage Recording with Efficient Serialization

**Technical Principle:** The coverage map is the most precise static analysis layer. Building it correctly and efficiently at build time is critical. Using the right coverage tool (pytest-cov, coverage.py), the right granularity (line-level), and the right serialization format can make the difference between a good and great selector.

**Relevant Scoring Mechanism:** Coverage map directly determines which tests are selected for line-level changes.

**Potential Improvement:** 20–80s (from better recall on line-level changes)

**Implementation Complexity:** MEDIUM
- Run full test suite with coverage recording
- Map each source line to the set of tests that execute it
- Serialize as compact JSON
- Ensure map fits in 20 MB repo limit

**Available Evidence:**
- Coverage.py is the standard Python coverage tool
- pytest-cov integrates coverage with pytest
- KG-AST paper used coverage data for validation

**Unknowns:**
- Full test suite runtime (may exceed 10-minute build limit)
- Coverage map size
- Whether sqlglot tests have good coverage of all source files

**Risk Level:** LOW — better coverage map only helps; cannot hurt

**Required Phase 2 Experiment:**
1. Clone sqlglot at pinned commit
2. Run full test suite with pytest-cov
3. Measure runtime and map size
4. If runtime > 10 minutes, optimize (parallel execution, selective recording)

**Priority:** HIGH — foundational for the core selector

---

## Rank 4: Risk-Stratified Conservative Selection

**Name:** Commit Risk Scoring with Threshold-Based Over-Selection

**Technical Principle:** Not all commits are equally risky. Commits that touch core modules (parser, expressions, optimizer) or change many files have higher probability of causing widespread test failures. For high-risk commits, select additional tests beyond what static analysis suggests. For low-risk commits (single file, few lines, isolated module), trust the static analysis.

**Relevant Scoring Mechanism:** Over-selection costs simulated seconds but prevents 300s miss penalties.

**Potential Improvement:** 10–50s (from fewer misses on high-risk commits + less over-selection on low-risk commits)

**Implementation Complexity:** LOW-MEDIUM
- Define risk features: num_files_changed, num_lines_changed, core_module_touched, test_file_changed
- Assign risk score based on features
- For high-risk commits, add fallback tests (e.g., all tests in changed modules, or top-N longest tests)
- For low-risk commits, trust static analysis selection

**Available Evidence:**
- KG-AST paper: "richer features, tuning, and Poincaré embeddings did NOT improve results" — simple features are sufficient
- Common sense: core module changes are riskier than isolated changes

**Unknowns:**
- Optimal risk thresholds
- Whether risk stratification actually improves over uniform conservative selection

**Risk Level:** MEDIUM — if thresholds are wrong, may over-select too much or under-select on risky commits

**Required Phase 2 Experiment:**
1. Analyze sample commits for risk features
2. Correlate risk features with number of failing tests
3. Tune thresholds to maximize expected score reduction

**Priority:** MEDIUM — valuable but not as impactful as core static analysis

---

## Rank 5: CPU Minimization

**Name:** Efficient Data Structures and Algorithm Implementation

**Technical Principle:** CPU time is additive to the score. At the elite tier, 5–10s of CPU time can be the difference between #1 and #5. Using efficient data structures (sets instead of lists, integer IDs instead of strings, precomputed reverse indexes) and avoiding unnecessary computation can significantly reduce CPU time.

**Relevant Scoring Mechanism:** `Total = simulated + CPU_time`

**Potential Improvement:** 5–20s

**Implementation Complexity:** LOW-MEDIUM
- Use Python sets for O(1) union/intersection
- Precompute integer mappings for test numbers
- Avoid subprocess calls at runtime
- Minimize string operations in hot paths
- Consider using `orjson` for faster JSON parsing/serialization

**Available Evidence:**
- Python performance optimization is well-understood
- The scoring formula explicitly adds CPU time

**Unknowns:**
- Current CPU time of naive implementation
- Whether 5–20s savings is realistic

**Risk Level:** VERY LOW — optimization cannot increase misses

**Required Phase 2 Experiment:**
1. Profile selector CPU usage on sample commits
2. Identify hot paths
3. Optimize and remeasure

**Priority:** MEDIUM — valuable at the margin, especially for elite-tier contention

---

## Rank 6: Fixture and conftest Dependency Mapping

**Name:** Map pytest Fixtures to Dependent Tests

**Technical Principle:** Changes to conftest.py or shared fixtures can cause tests to fail even if those tests don't directly import the changed file or execute the changed lines. A fixture dependency map captures these relationships.

**Relevant Scoring Mechanism:** Prevents misses on commits that change fixtures or conftest.py.

**Potential Improvement:** 5–30s (if fixture changes are common in the final)

**Implementation Complexity:** MEDIUM
- Parse conftest.py files
- Extract fixture definitions
- Map fixtures to tests that use them (via pytest fixture dependency analysis)
- When a fixture changes, select all dependent tests

**Available Evidence:**
- pytest-impacted (SRC-007) handles conftest dependencies
- Fixture dependencies are a known source of test impact analysis blind spots

**Unknowns:**
- How often fixture changes occur in the competition
- Whether coverage map already captures fixture dependencies (it may, if fixtures are executed during test setup)

**Risk Level:** LOW — additional layer only helps

**Required Phase 2 Experiment:**
1. Inspect sqlglot test structure for conftest.py files
2. Build fixture dependency map
3. Check if coverage map already captures fixture dependencies
4. Measure additional recall on sample commits

**Priority:** MEDIUM-LOW — valuable supplementary layer

---

## Rank 7: Patch Content Risk Signals

**Name:** Use Patch Content Features for Risk Stratification

**Technical Principle:** Beyond just which files changed, the content of the changes provides risk signals. For example, changes to string literals in error messages may be low risk, while changes to parser logic may be high risk. Changes that add new test cases may be low risk for existing tests.

**Relevant Scoring Mechanism:** Risk stratification for conservative over-selection.

**Potential Improvement:** 5–20s

**Implementation Complexity:** LOW-MEDIUM
- Extract added/removed lines from patches
- Classify changes: comment-only, whitespace, string literal, import, function signature, control flow, etc.
- Assign risk scores to change types
- Use risk scores to modulate test selection conservatism

**Available Evidence:**
- The rules explicitly note "A change that only adds a comment is not promised to be harmless" — but comment-only changes are likely lower risk
- General software engineering knowledge: some change types are riskier than others

**Unknowns:**
- Whether change-type risk signals are reliable for sqlglot
- Optimal risk scoring for change types

**Risk Level:** MEDIUM — misclassification could lead to under-selection on risky changes

**Required Phase 2 Experiment:**
1. Analyze sample patches for change types
2. Correlate change types with failure rates
3. Build and validate risk model

**Priority:** MEDIUM-LOW — supplementary to core static analysis

---

## Rank 8: Test Runtime-Aware Selection

**Name:** Prioritize Shorter Tests When Risk Is Equivalent

**Technical Principle:** When multiple tests have similar probability of failing (e.g., all in the same coverage set), preferentially select shorter tests first if we need to limit selection size. This reduces the busiest worker load.

**Relevant Scoring Mechanism:** `max_load = sum of selected test durations on busiest worker`

**Potential Improvement:** 2–10s

**Implementation Complexity:** LOW
- Sort selected tests by duration before worker scheduling
- When adding fallback tests for risk mitigation, add shorter tests first

**Available Evidence:**
- Greedy bin-packing already benefits from sorting by size
- The scoring formula explicitly includes max worker load

**Unknowns:**
- Whether this produces meaningful improvement beyond greedy scheduling

**Risk Level:** VERY LOW — only affects test ordering, not selection

**Required Phase 2 Experiment:**
1. Compare random test ordering vs runtime-sorted ordering in worker scheduling
2. Measure max load difference

**Priority:** LOW — marginal improvement, easy to implement

---

## Opportunity Summary Table

| Rank | Opportunity | Potential Improvement | Complexity | Risk | Priority |
|---|---|---|---|---|---|
| 1 | Multi-layer static analysis fusion | 50–150s | MEDIUM | LOW | HIGHEST |
| 2 | Optimal worker scheduling | 30–120s | LOW | VERY LOW | HIGH |
| 3 | Build-time coverage optimization | 20–80s | MEDIUM | LOW | HIGH |
| 4 | Risk-stratified conservative selection | 10–50s | LOW-MEDIUM | MEDIUM | MEDIUM |
| 5 | CPU minimization | 5–20s | LOW-MEDIUM | VERY LOW | MEDIUM |
| 6 | Fixture/conftest dependency mapping | 5–30s | MEDIUM | LOW | MEDIUM-LOW |
| 7 | Patch content risk signals | 5–20s | LOW-MEDIUM | MEDIUM | MEDIUM-LOW |
| 8 | Test runtime-aware selection | 2–10s | LOW | VERY LOW | LOW |

**Total theoretical improvement (all opportunities):** 127–480s
**Current best score:** 136.1s
**Baseline:** 1,614.1s

**Realistic combined improvement:** 80–200s (opportunities have overlapping effects; not additive)
**Target score with good execution:** 120–150s
**Target score with exceptional execution:** 110–130s
