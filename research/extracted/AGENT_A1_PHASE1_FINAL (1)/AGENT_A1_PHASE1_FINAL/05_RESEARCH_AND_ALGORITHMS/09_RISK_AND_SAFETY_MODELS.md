# RWX Blast Radius — Risk and Safety Models

**Protocol:** P05 — Research Area G
**Date:** 2026-11-21

---

## 1. The Safety-Precision Tradeoff in RWX

The RWX scoring function creates a unique safety-precision tradeoff:

**Score per commit:** `max(worker_load_ms) + 2000 * num_workers + 300,000,000 * missed`

Where:
- `max(worker_load_ms)` is the simulated execution time of the busiest worker
- `2000 * num_workers` is the worker overhead (2 seconds per nonempty worker)
- `300,000,000 * missed` is the miss penalty (300 seconds if ANY failing test is not selected)

**Key insight:** A single missed failure costs 300,000,000ms — equivalent to selecting approximately 3,000 additional tests (at ~100ms average duration) or using 150,000 additional workers. The miss penalty COMPLETELY DOMINATES all other optimization.

**Mathematical justification:**
- Average test duration in sqlglot: ~50–200ms (estimated from typical Python test suites)
- 30 commits * 300s miss penalty = 9,000s added to score for ONE miss per commit
- Current best score: 136.1s for 30 commits
- A single miss makes first place impossible

**Conclusion for RWX:** Safety (zero misses) is the absolute priority. Any optimization that risks even a single miss is catastrophically wrong.

---

## 2. Formal Safety Definition for RWX

**Definition (RWX-Safe Selection):** A test selection strategy is RWX-safe for a commit if every test that fails on that commit is included in the selected test set.

**Definition (RWX-Safe Strategy):** A strategy is RWX-safe if it is RWX-safe for all commits in the evaluation set.

**Note:** True safety (guaranteeing zero misses for unseen commits) is theoretically impossible without executing the tests. We can only achieve empirical safety (zero misses on observed/tested commits) and conservative over-approximation (selecting tests that COULD be affected).

---

## 3. Conservative Over-Approximation Strategy

### 3.1 Principle
Since we cannot guarantee safety for unseen commits, we use conservative over-approximation: select all tests that could plausibly be affected by the change, plus a safety margin.

**Conservative selection rule:**
Union of:
- coverage_map_tests(changed_lines): Tests that executed changed code
- import_graph_tests(changed_modules): Tests in modules importing changed modules
- name_rts_tests(changed_elements): Tests whose names reach changed elements
- call_graph_tests(changed_functions): Tests calling changed functions
- fixture_map_tests(changed_fixtures): Tests using changed fixtures
- fallback_tests(risk_level): Additional tests based on risk stratification

### 3.2 Risk Stratification for Conservative Fallback

**Risk factors (from KG-AST paper findings):**
1. Number of files changed: More files -> higher risk of missed dependencies
2. Number of lines changed: More lines -> higher probability of affecting untracked dependencies
3. Core module involvement: Changes to parser, expressions, or optimizer modules affect more tests
4. Test infrastructure changes: Changes to conftest.py, fixtures, or test utilities affect all tests
5. Dynamic feature involvement: Changes using decorators, metaprogramming, or dynamic imports are harder to track statically

**Risk levels and fallback strategies:**

| Risk Level | Criteria | Fallback Action | Expected Over-Selection |
|---|---|---|---|
| LOW | 1 file, <20 lines, non-core module | No fallback; rely on maps | 0–5 extra tests |
| MEDIUM | 2–3 files, 20–100 lines, or core module | Add all tests in changed modules | 5–20 extra tests |
| HIGH | 4+ files, 100+ lines, or infrastructure | Add top 20% of tests by duration | 20–50 extra tests |
| CRITICAL | conftest.py, fixtures, or core parser | Add ALL tests | Full suite |

**Rationale for fallback:** The cost of over-selection (a few extra tests * ~100ms) is negligible compared to the 300s miss penalty. For high-risk commits, aggressive over-selection is mathematically justified.

---

## 4. Uncertainty-Aware Selection Model

### 4.1 Sources of Uncertainty

1. Coverage incompleteness: The coverage map only captures code executed in the baseline. New code paths in unseen commits are not covered.
2. Static analysis incompleteness: Call graphs and import graphs miss dynamic dependencies (dynamic dispatch, monkey-patching, runtime imports).
3. Name ambiguity: Common names match many code elements; context-aware pruning reduces but does not eliminate ambiguity.
4. Patch parsing uncertainty: Unified diff may not fully capture semantic changes.

### 4.2 Uncertainty Quantification (Heuristic)

Since we cannot compute true probabilities without executing tests, we use heuristic uncertainty scores:

uncertainty_score = (
    0.3 * num_files_changed +
    0.1 * num_lines_changed / 100 +
    0.2 * is_core_module +
    0.2 * has_dynamic_features +
    0.2 * coverage_completeness_gap
)

Where:
- is_core_module: 1 if any changed file is in parser/expressions/optimizer, 0 otherwise
- has_dynamic_features: 1 if patch contains decorators, eval, getattr, dynamic imports
- coverage_completeness_gap: Estimated fraction of changed code not in coverage map

**Note:** This is a hand-crafted heuristic, not a learned model. The KG-AST paper found that simple features are sufficient and complex models do not improve results.

### 4.3 Uncertainty-Driven Fallback

If uncertainty_score > HIGH_THRESHOLD:
    selected_tests.add_all(tests_in_changed_modules)

If uncertainty_score > CRITICAL_THRESHOLD:
    selected_tests = all_tests

**Threshold calibration:** These thresholds will be calibrated on the sample set during Phase 2. The goal is to find the most aggressive thresholds that still achieve zero misses.

---

## 5. Expected Score Model

### 5.1 Mathematical Formulation

For a given commit c:
E[score_c] = E[max_worker_load_c] + 2000 * E[num_workers_c] + 300,000,000 * P(miss_c)

Where:
- E[max_worker_load_c] is the expected simulated execution time of the busiest worker
- E[num_workers_c] is the expected number of workers used
- P(miss_c) is the probability of missing at least one failing test

**Key insight:** Since P(miss_c) must be driven to ~0 for competitive performance, the optimization problem reduces to:
minimize: E[max_worker_load_c] + 2000 * E[num_workers_c]
subject to: P(miss_c) approx 0 for all c

### 5.2 Worker Load Minimization

Given a selected test set T with test durations {d_1, d_2, ..., d_n}:
minimize over w in {1,...,8}: max(Load(W_1), ..., Load(W_w)) + 2000 * w

Where W_1, ..., W_w partition T into w worker subsets, and Load(W_i) = sum of durations in W_i.

This is the multiprocessor scheduling problem (makespan minimization), which is NP-hard. The greedy largest-first (Longest Processing Time first) algorithm provides an 11/9-approximation for identical parallel machines.

**For RWX:** Since the number of selected tests per commit is typically small (10–100), and test durations are similar (50–200ms), the greedy algorithm is near-optimal in practice.

### 5.3 Worker Count Selection

For each commit, try w = 1 to 8:
cost(w) = greedy_schedule_cost(T, w) + 2000 * w
optimal_w = argmin(cost(w) for w in 1..8)

**Complexity:** O(8 * n log n) where n is the number of selected tests. For n < 100, this is negligible (< 1ms).

---

## 6. Safety Validation Strategy

### 6.1 Sample Set Validation
The 30 sample commits provide a validation set for measuring empirical safety:
empirical_safety = (# commits with zero misses) / 30

**Target:** empirical_safety = 1.0 (zero misses on all 30 sample commits)

### 6.2 Synthetic Patch Testing
Create synthetic patches that stress the selector's safety:
- Changes to core modules (parser, expressions)
- Changes to test infrastructure (conftest.py, fixtures)
- Changes using dynamic features (decorators, metaprogramming)
- Changes that add new code paths not in baseline coverage

**Target:** Selector handles all synthetic patches without crashes; selections are reasonable.

### 6.3 Edge Case Testing
- Empty patch -> should select no tests (or minimal fallback)
- Patch changing only comments/whitespace -> should select no tests
- Patch adding new files -> should select tests that import or reference those files
- Patch deleting files -> should select tests that depended on those files

---

## 7. Risk Register for Safety

| Risk ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R25 | Coverage map misses new code paths | CRITICAL (300s per miss) | Combine with import graph and name-based propagation |
| R26 | Static analysis misses dynamic dependencies | CRITICAL | Conservative fallback for high-risk commits |
| R27 | Name ambiguity causes under-selection | HIGH | Context-aware pruning + fallback for common names |
| R28 | Patch parsing misses semantic changes | MEDIUM | Parse both line changes and function-level changes |
| R29 | Risk stratification thresholds too aggressive | MEDIUM | Calibrate on sample set; err on side of over-selection |
| R30 | Worker scheduling causes unnecessary cost | LOW | Greedy algorithm is near-optimal; low risk |

---

## 8. Key Safety Principles for RWX

1. Zero misses is the only acceptable outcome. A single miss costs 300s — more than the entire score of a top-performing submission.
2. Over-selection is cheap; under-selection is catastrophic. Selecting 50 extra tests costs ~5s; missing one test costs 300s.
3. Multiple layers provide defense in depth. No single analysis layer is sufficient. The union of coverage, import, name-based, and call graph layers maximizes recall.
4. Conservative fallback for uncertain commits. When uncertainty is high, select more tests. The cost of caution is negligible compared to the cost of a miss.
5. Validate empirically on the sample set. The 30 sample commits are the only ground truth available. Zero misses on the sample set is a necessary (but not sufficient) condition for safety.
