# Red Team and Failure Scenarios

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** RISK ANALYSIS

---

## 1. Red Team Charter

The red team's mission is to identify every way the preferred architecture (D + E + F) could fail, miss a test, produce an invalid output, or score catastrophically. Every identified failure mode must have a mitigation, a detection method, and a contingency plan.

---

## 2. Catastrophic Failure Scenarios

### Scenario C1: The Hidden Commit That Defeats All Layers

**Description:** An evaluation commit modifies a function that is:
- Not in the baseline coverage map (never executed in baseline test suite)
- Not imported by any test module (import graph misses it)
- Not referenced by name in any test (NameRTS misses it)
- Not in the call graph (dynamic dispatch, decorator, or callback)
- Not caught by fallback because the change appears benign (small line change in a non-core file)

**Example:** A decorator in `sqlglot/helper.py` is modified. The decorator is applied to 50 functions across the codebase. Tests that call those functions do not explicitly reference the decorator name. Coverage recorded the decorated functions but not the decorator itself. Import graph does not flag helper.py as critical. NameRTS may not propagate decorator changes to decorated functions if the decorator name is not used in test code.

**Probability:** LOW-MEDIUM (5-15%) — Decorator changes are common in Python projects.
**Impact:** CATASTROPHIC — One miss = +300 seconds = out of first-place contention.
**Mitigation:**
1. Add decorator analysis to AST parsing: if a decorator definition changes, add all tests for all decorated functions.
2. Add `helper.py` and `util.py` files to the core module fallback list.
3. Any file containing `@` decorator definitions should trigger MEDIUM or HIGH risk.

**Detection:** E10 (synthetic patches) includes a decorator change patch. If selector misses it, the bug is caught before submission.

**Contingency:** If decorator changes are not handled, make the fallback more aggressive: any file with decorator definitions triggers adding all tests in modules that import that file.

---

### Scenario C2: The Coverage Recording Gap

**Description:** The baseline test suite does not execute all code paths. A changed function was never executed during coverage recording, so the coverage map has no entry for it. The function is imported and used by tests, but the import graph and NameRTS layers fail to catch the dependency for some reason (e.g., the function is accessed dynamically).

**Example:** A private helper function `_parse_identifier` in `sqlglot/parser.py` is modified. It is called by `parse()` which is in coverage, but the helper itself was never directly recorded. The coverage map records `parse()` → tests, but if the change is in `_parse_identifier` and the coverage granularity is function-level, the coverage map may not have an entry for `_parse_identifier` specifically.

**Probability:** MEDIUM (10-20%) — Private helper functions are common and may not be directly tested.
**Impact:** CATASTROPHIC — If the helper is not in coverage and other layers miss it.
**Mitigation:**
1. Ensure coverage is recorded at the function level (not just the test level).
2. Use pytest-cov with dynamic contexts to capture per-test function coverage.
3. If a function is not in the coverage map, treat it as high-risk and add all tests in the module.

**Detection:** E3 (coverage recall) will reveal gaps. Compare coverage-selected tests to actual failing tests. If coverage misses > 20% of failures, investigate gaps.

**Contingency:** If coverage gaps are significant, add a rule: any changed function not in the coverage map triggers adding all tests in the changed module.

---

### Scenario C3: The Dynamic Import That Bypasses Static Analysis

**Description:** A commit introduces or modifies a dynamic import (`__import__`, `importlib.import_module`, or string-based import). The import graph is built from static AST analysis and cannot detect dynamic imports. Tests that use the dynamically imported module are not selected.

**Example:** `sqlglot/dialects/__init__.py` is modified to dynamically load dialect modules based on a string parameter. The static import graph shows no importers of the dynamically loaded modules. Tests for those dialects are not selected.

**Probability:** LOW (2-5%) — Dynamic imports are relatively rare in mature Python projects.
**Impact:** CATASTROPHIC — If the dynamically imported module contains failing tests.
**Mitigation:**
1. Add dynamic import pattern detection to the risk classifier.
2. Any file containing `__import__`, `importlib`, or `eval`/`exec` with import-like strings triggers HIGH risk.
3. Add all tests in modules that could be dynamically imported.

**Detection:** E10 (synthetic patches) includes a dynamic import patch.

**Contingency:** If dynamic imports are a real risk, add a blanket rule: any change to `__init__.py` files triggers adding all tests in the package.

---

### Scenario C4: The Build Timeout

**Description:** Docker build exceeds the 10-minute limit because coverage recording takes too long or the test suite has grown. The build fails, and no submission can be made.

**Probability:** LOW (5-10%) — sqlglot test suite is moderate size. But with 4 workers on 2 CPUs, it could be tight.
**Impact:** CATASTROPHIC — No submission possible.
**Mitigation:**
1. Pre-build maps locally and commit them to the repository.
2. Use pytest-xdist with 4 workers to parallelize test execution.
3. Use function-level coverage (faster than line-level).
4. If build still fails, omit coverage layer and use import + NameRTS only.

**Detection:** E1 (coverage feasibility) and E12 (Docker reproducibility) will catch this before submission.

**Contingency:** If build fails, immediately switch to the emergency fallback architecture (C + F: NameRTS + scheduling). NameRTS graph builds in seconds from AST parsing alone.

---

### Scenario C5: The Non-Deterministic Output

**Description:** The selector produces different output on different runs for the same input. This could happen due to:
- Set iteration order differences (Python 3.7+ dicts are ordered, but sets are not)
- Time-dependent behavior (using `time.now()` in logic)
- Randomness (using `random` module)
- OS-dependent path ordering

**Example:** `os.walk()` returns files in arbitrary order. If the selector uses `os.walk()` to discover files and the order affects test selection (e.g., through some cumulative state), the output may be non-deterministic.

**Probability:** LOW (2-5%) — Python 3.7+ has deterministic dict order. Sets need explicit sorting.
**Impact:** HIGH — Non-deterministic output may cause score inconsistency or rejection.
**Mitigation:**
1. Sort all sets before iteration.
2. Sort `os.walk()` results.
3. Use fixed tie-breaking in all algorithms (test number ascending).
4. No `random`, `time`, or OS-dependent logic in the selector.

**Detection:** E11 (output validation stress test) includes determinism checks. Run selector 3 times on same input and compare outputs.

**Contingency:** If non-determinism is found, add explicit sorting at every decision point.

---

### Scenario C6: The Invalid Output Format

**Description:** The selector produces output that fails one of the 8 validation rules. This could happen due to:
- Empty `test_ids` list when tests should be selected
- Duplicate test IDs
- Test IDs in workers but not in `test_ids`
- More than 8 workers
- Non-integer test IDs

**Example:** A bug in the worker scheduler assigns a test to two workers (set union issue). The validator catches it, but the submission is rejected.

**Probability:** LOW (5%) — Validation is implemented, but bugs can slip through.
**Impact:** HIGH — Submission rejected or score invalidated.
**Mitigation:**
1. Implement comprehensive output validation in `validator.py`.
2. Run validation on every output before writing `results.json`.
3. If validation fails, fall back to selecting all tests (always valid).

**Detection:** E11 (output validation stress test) tests all edge cases.

**Contingency:** If validation fails and cannot be quickly fixed, default to selecting all tests for that commit (safe and always valid).

---

## 3. High-Impact Failure Scenarios

### Scenario H1: Over-Conservative Fallback Inflates Score

**Description:** The risk classifier is too conservative, triggering fallback on many commits. This results in selecting far more tests than necessary, inflating the total score by 50-100%.

**Example:** The threshold for "many files changed" is set to 2 files. Most commits change 2-3 files, so they all trigger fallback. The selector selects 200+ tests per commit instead of 20-50.

**Probability:** MEDIUM (15-25%) — Threshold calibration is tricky and may overfit.
**Impact:** HIGH — Score inflates from ~400s to ~800s. Still safe (zero misses) but not competitive for first place.
**Mitigation:**
1. Calibrate thresholds aggressively on the sample set.
2. Use cross-validation: calibrate on 20 samples, validate on 10 held-out.
3. Monitor the distribution of risk levels across sample commits. If > 50% are HIGH/CRITICAL, thresholds are too conservative.

**Detection:** E5 (risk calibration) measures over-selection penalty. Target < 50s total across all commits.

**Contingency:** If fallback is too aggressive, relax thresholds. Better to risk a rare miss than to consistently over-select.

---

### Scenario H2: NameRTS Pruning Removes True Dependencies

**Description:** Context-aware pruning in the NameRTS layer is too aggressive and filters out valid cross-module dependencies. A test in `tests/test_dialects.py` uses a name defined in `sqlglot/dialects/postgres.py`, but the pruning logic discards it because the defining context does not match.

**Probability:** MEDIUM (10-20%) — Cross-module name usage is common in Python.
**Impact:** HIGH — Could cause misses on dialect or optimizer changes.
**Mitigation:**
1. Conservative pruning: only prune names that are clearly false positives (built-ins, standard library, very common names).
2. E6 (NameRTS pruning effectiveness) compares pruned vs unpruned recall.
3. If pruning reduces recall by > 5%, use unpruned propagation.

**Detection:** E6 measures pruning recall impact. E4 measures union recall.

**Contingency:** If pruning is harmful, disable it and use full transitive propagation.

---

### Scenario H3: Call Graph Adds No Value But Adds Complexity

**Description:** The call graph layer catches < 2% of dependencies that coverage + import + NameRTS already catch. The build and runtime overhead of maintaining the call graph is not justified by the marginal gain.

**Probability:** MEDIUM-HIGH (30-40%) — PyCG's 49% edge detection suggests call graphs are weak for Python.
**Impact:** MEDIUM — Wasted build time and code complexity. Not catastrophic.
**Mitigation:**
1. E9 (call graph marginal contribution) measures the value.
2. If marginal recall < 2%, drop the call graph layer entirely.
3. This simplifies the architecture and reduces build risk.

**Detection:** E9 results.

**Contingency:** Drop call graph layer. The architecture becomes D' + E + F (coverage + import + NameRTS + fallback + scheduling), which is simpler and nearly as effective.

---

### Scenario H4: Worker Scheduling Is Suboptimal for Skewed Durations

**Description:** Test durations are highly skewed (a few very long tests, many short tests). Greedy LPT with dynamic worker count may not handle this well, and the theoretical cost model may not match reality due to CPU contention or process startup overhead.

**Probability:** LOW-MEDIUM (10-15%) — Real test durations may differ from estimates.
**Impact:** MEDIUM — Suboptimal scheduling adds 2-10s per commit, 60-300s total.
**Mitigation:**
1. Use actual test durations from `tests.json` (accurate and fixed).
2. E7 (worker scheduling) compares dynamic selection to fixed strategies on real data.
3. If dynamic selection underperforms, switch to a simpler fixed strategy (e.g., always 1 worker for < 50 tests, 2 workers otherwise).

**Detection:** E7 results.

**Contingency:** Use fixed 1-worker strategy if dynamic selection is not clearly better.

---

### Scenario H5: The Empty Patch

**Description:** A commit patch contains only whitespace changes, comments, or formatting. The selector should select no tests (or minimal tests), but a bug causes it to select many tests or crash.

**Probability:** LOW (5%) — Empty or trivial patches are uncommon but possible.
**Impact:** LOW-MEDIUM — Wasted tests selected, minor score inflation.
**Mitigation:**
1. Patch parser should detect non-code changes (comments, whitespace) and not flag them as changed lines.
2. If no code lines are changed, return empty selection.
3. E10 includes an empty patch test case.

**Detection:** E10 (synthetic patches).

**Contingency:** If empty patch handling is buggy, default to selecting all tests (safe but wasteful for this edge case).

---

## 4. Red Team Recommendations

### Recommendation 1: Defense in Depth Is Not Optional
The preferred architecture (D + E + F) relies on multiple layers for safety. Removing any layer without experimental validation increases miss risk. Do not simplify the architecture based on intuition alone.

### Recommendation 2: The Fallback Is the Safety Net
If all else fails, the uncertainty-aware fallback (Architecture E) must catch the miss. This means:
- Thresholds must be conservative enough to catch edge cases
- Core module list must be comprehensive
- Dynamic feature detection must be thorough

### Recommendation 3: Test the Edge Cases
The 30 sample commits may not represent all change types. Synthetic patches (E10) are essential for validating edge cases that the sample set does not cover.

### Recommendation 4: Have a Backup Plan
If the preferred architecture fails (build timeout, catastrophic miss on sample set, invalid output), have a simpler backup ready:
- Backup 1: A + E + F (coverage + import + fallback + scheduling)
- Backup 2: C + F (NameRTS + scheduling)
- Backup 3: All tests, 1 worker (safe but not competitive)

### Recommendation 5: Monitor the Leaderboard
After the first submission, monitor the score and leaderboard. If the score is unexpectedly high (many misses), immediately investigate and fix. If the score is competitive, focus on precision optimization rather than safety.

---

## 5. Failure Scenario Summary Matrix

| Scenario | Probability | Impact | Detection | Mitigation | Contingency |
|---|---|---|---|---|---|
| C1: Decorator change missed | Medium | Catastrophic | E10 | Decorator analysis + core module fallback | Aggressive fallback for decorator files |
| C2: Coverage gap | Medium | Catastrophic | E3 | Function-level coverage + missing-function rule | Add all module tests for uncovered functions |
| C3: Dynamic import | Low | Catastrophic | E10 | Dynamic import detection + HIGH risk | Add all package tests for __init__.py changes |
| C4: Build timeout | Low | Catastrophic | E1, E12 | Pre-build maps, parallel execution | Switch to C + F (NameRTS only) |
| C5: Non-deterministic output | Low | High | E11 | Explicit sorting, no randomness | Add sorting at all decision points |
| C6: Invalid output format | Low | High | E11 | Validation + fallback to all tests | Default to all tests on validation failure |
| H1: Over-conservative fallback | Medium | High | E5 | Cross-validated threshold calibration | Relax thresholds if too conservative |
| H2: NameRTS over-pruning | Medium | High | E6 | Conservative pruning rules | Disable pruning if recall drops |
| H3: Call graph no value | Medium-High | Medium | E9 | Measure marginal contribution | Drop call graph layer |
| H4: Scheduling suboptimal | Low-Medium | Medium | E7 | Use actual durations from tests.json | Fixed 1-worker strategy |
| H5: Empty patch mishandled | Low | Low-Medium | E10 | Detect non-code changes | Default to all tests |
