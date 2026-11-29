# RWX Blast Radius — Test Prioritization vs Selection Research

**Protocol:** P05 — Research Area I
**Date:** 2026-11-21

---

## 1. The Distinction Between Selection and Prioritization

### 1.1 Test Case Selection (Regression Test Selection)
**Goal:** Identify which tests are relevant to a specific code change.
**Output:** A subset of the test suite.
**Nature:** Modification-aware — the selection depends on what changed.
**RWX Relevance:** HIGHEST — This is the core problem RWX Blast Radius solves.

### 1.2 Test Case Prioritization (TCP)
**Goal:** Order test cases to maximize early fault detection or some other desirable property.
**Output:** A permutation (ordering) of the test suite.
**Nature:** All tests may still be executed, just in a different order.
**RWX Relevance:** LOW — RWX does not reward early fault detection. The scoring function sums execution costs, not detection time.

### 1.3 Test Suite Minimization
**Goal:** Permanently eliminate redundant test cases from the suite.
**Output:** A reduced test suite.
**Nature:** Permanent reduction — tests are removed, not temporarily skipped.
**RWX Relevance:** NONE — RWX requires per-commit selection, not permanent suite reduction.

---

## 2. ISSTA 2024: Revisiting Test-Case Prioritization on Long-Running Test Suites

**Paper:** "Revisiting Test-Case Prioritization on Long-Running Test Suites" (Cheng et al., ISSTA 2024) <source-chip title="ACM Digital Library" url="https://doi.org/10.1145/3650212.3680307" />
**Repository:** https://github.com/lrtsuser/LRTS

### 2.1 Key Findings

**Dataset:** LRTS — 21,255 CI builds, 57,437 test-suite runs from 10 large open-source projects (2020–2023), average test-suite duration 6.5 hours.

**Techniques evaluated:** 59 leading TCP techniques across multiple categories:
- Total-based techniques (sort by total statement/branch coverage)
- Additional-based techniques (greedily add tests that cover the most uncovered code)
- History-based techniques (prioritize tests that recently failed)
- Time-aware techniques (prioritize faster tests)
- Search-based techniques (genetic algorithms, simulated annealing)
- Machine-learning-based techniques

**Key results:**
1. **Prioritizing faster tests that recently failed performed best** — outperforming sophisticated IR-based and learning-based approaches
2. **Hybrid time-based + history-based techniques outperform sophisticated methods** — confirming F10 from prior literature
3. **9 prior findings confirmed, 2 refuted, 3 new findings established**
4. **Techniques favoring more recent test history are resilient to confounding test failures** — F12
5. **Time-based and change-aware techniques are least affected by confounding failures** — F13

### 2.2 Relevance to RWX

**Direct relevance: LOW.** RWX does not reward early fault detection. The scoring function is:
```
score = sum over commits of (max_worker_load + 2000 * num_workers + 300000000 * missed)
```

There is no component for "time to first failure" or "fault detection rate." The order of tests within a worker does not affect the score.

**Indirect relevance: MEDIUM.** Worker scheduling IS a prioritization problem:
- Tests assigned to the same worker execute sequentially
- The worker's load is the sum of all test durations on that worker
- The order of tests within a worker does not affect the sum
- However, if tests have setup/teardown costs that depend on ordering, prioritization could matter

**Conclusion for RWX:** Test prioritization literature is not directly applicable. The RWX scoring model makes test ordering irrelevant to the score. Worker scheduling (bin-packing) is the relevant optimization, not test ordering.

---

## 3. Why Prioritization Does Not Apply to RWX

### 3.1 Scoring Model Analysis

The RWX scoring model has three components:
1. **max(worker_load):** The simulated execution time of the busiest worker. This is determined by which tests are assigned to which worker, not by the order within the worker.
2. **2000 * num_workers:** Fixed overhead per worker. Independent of test ordering.
3. **300,000,000 * missed:** Penalty for missed failures. Independent of test ordering.

**None of these components depend on the order of test execution.**

### 3.2 Hypothetical Scenarios Where Prioritization Might Matter

1. **Setup/teardown dependencies:** If test B's setup depends on test A having run first, ordering matters. However, the scoring model does not model this — it simply sums durations.
2. **Early termination:** If the CI system could terminate after the first failure, prioritization would matter. RWX does not model early termination — all selected tests are "executed" (simulated).
3. **Resource contention:** If tests compete for shared resources and ordering affects total time, prioritization might matter. The scoring model assumes tests run independently on their assigned worker.

**Conclusion:** None of these scenarios apply to RWX. Test ordering within a worker is irrelevant to the score.

---

## 4. What RWX Actually Needs: Selection + Scheduling

### 4.1 Selection Problem
**Goal:** Choose a subset of tests for each commit.
**Approach:** Multi-layer static+dynamic analysis (import graph, coverage map, name-based propagation, call graph).
**Impact on score:** HIGH — determines which tests contribute to worker load and whether misses occur.

### 4.2 Scheduling Problem
**Goal:** Distribute selected tests across workers to minimize max load + worker overhead.
**Approach:** Greedy bin-packing (LPT) with dynamic worker count selection.
**Impact on score:** MEDIUM — can save 10–60s across 30 commits.

### 4.3 What RWX Does NOT Need
**Prioritization:** Not applicable. The scoring model does not reward early fault detection or test ordering.

---

## 5. Lessons from TCP Literature for RWX

While TCP is not directly applicable, some findings are indirectly relevant:

### 5.1 Simple Heuristics Outperform Complex Methods
The ISSTA 2024 study found that "prioritizing faster tests that recently failed performed best, outperforming sophisticated IR-based and learning-based approaches."

**Lesson for RWX:** Simple, well-understood algorithms (greedy bin-packing, dictionary lookups, set unions) are likely to outperform complex ML-based or search-based approaches for both selection and scheduling.

### 5.2 Hybrid Approaches Are Robust
The study confirmed that "hybrid techniques combining time-based and history-based heuristics perform the best."

**Lesson for RWX:** Combining multiple analysis layers (coverage + import + name-based + call graph) is likely more robust than relying on any single layer.

### 5.3 Recent History Is More Predictive Than Distant History
"Techniques that favor more recent test history are resilient to confounding test failures."

**Lesson for RWX:** Not directly applicable (RWX has no historical failure data). However, it reinforces the importance of using the most precise available information (coverage map from the current codebase) rather than historical patterns.

---

## 6. Decision: No TCP Component in RWX Selector

**Decision:** The RWX selector will not include a test prioritization component. Tests within each worker will be output in arbitrary order (likely the order they were selected or sorted by test number for consistency).

**Rationale:**
1. The scoring model does not reward test ordering
2. Adding prioritization logic would increase selector complexity and CPU time without score benefit
3. The engineering effort is better spent on selection accuracy and worker scheduling

**Note:** If future analysis reveals that test ordering somehow affects the scoring (e.g., through an undocumented mechanism), this decision can be revisited. However, based on the official SCORING.md, ordering is irrelevant.
