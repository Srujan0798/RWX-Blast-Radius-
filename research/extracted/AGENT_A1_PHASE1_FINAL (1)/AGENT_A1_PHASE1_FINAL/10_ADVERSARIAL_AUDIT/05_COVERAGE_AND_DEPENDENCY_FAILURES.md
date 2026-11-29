# Coverage and Dependency Failures

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — COVERAGE ANALYSIS LIMITATIONS

---

## 1. Purpose

Challenge the use of baseline coverage as the primary selection mechanism. Coverage is the most reliable layer because it records actual execution, but it has important limitations that the red team must document.

---

## 2. What Coverage Proves

Coverage proves that a test executed a particular function during the baseline test suite run. This is strong evidence of a dependency: if a function is modified, tests that executed it are likely to be affected.

**Coverage is evidence of execution, not proof of semantic dependency.** A test may execute a function without depending on its behavior (e.g., a utility function called during setup). Conversely, a test may depend on a function's behavior without ever executing it directly (e.g., through a wrapper or mock).

---

## 3. Coverage Gaps

### C1: New Code Not in Baseline
**Issue:** A commit adds a new function, class, or module. The baseline test suite never executed this code.
**Impact:** Coverage map has no entry for the new code. Tests that call the new code are missed.
**Example:** Commit adds `sqlglot/new_feature.py` with a new parser. Tests for this feature exist but the baseline never ran them (because the feature didn't exist).
**Mitigation:** Import graph catches new module imports. Fallback for new files adds all module tests.
**Risk Level:** MEDIUM — Other layers + fallback should catch this.

### C2: Unexecuted Code Paths
**Issue:** A function exists in the baseline but was never executed by any test. This is common for error handling, edge cases, and platform-specific code.
**Impact:** Coverage map has no entry for the function. If it is modified, no tests are selected.
**Example:** `sqlglot/parser.py` has 500 functions. Only 300 are executed by the baseline test suite. The remaining 200 are uncovered.
**Mitigation:** Fallback for uncovered functions: if a changed function is not in the coverage map, add all tests in the module. Import graph also catches module-level dependencies.
**Risk Level:** HIGH — Uncovered functions are a genuine gap. The red team estimates 20-40% of functions may be uncovered in a typical Python project.

### C3: Conditional Branches Not Taken
**Issue:** A function is in the coverage map (it was executed), but the specific branch modified was never taken.
**Example:**
```python
def func(x):
    if x > 0:
        return positive_case()  # executed in baseline
    else:
        return negative_case()  # NEVER executed in baseline
```
A commit modifies `negative_case()`. The function `func` is in the coverage map, so tests that executed `func` are selected. But the changed branch was never executed.
**Impact:** Tests ARE selected (because `func` is in coverage). The changed branch is in a selected function. This is actually safe — tests that executed `func` are selected, and they may be affected by the branch change.
**Risk Level:** VERY LOW — Function-level coverage is sufficient. The changed branch is in a function that IS selected.

### C4: Decorated Functions
**Issue:** A decorator wraps a function. The decorator's code is executed when the function is called, but the decorator itself may not be in the coverage map.
**Example:** `@cache` decorator in `sqlglot/helper.py`. Tests call decorated functions, but the decorator definition may not be directly covered.
**Impact:** If the decorator definition changes, coverage map may not have an entry for it. Tests for decorated functions are missed.
**Mitigation:** Decorator analysis in AST parsing. Fallback for decorator file changes.
**Risk Level:** MEDIUM

### C5: Indirect Execution Through Frameworks
**Issue:** Test frameworks (pytest) execute setup, teardown, fixtures, and parametrized tests. Coverage may attribute execution to the framework rather than the test.
**Impact:** Test-to-function mapping may be incomplete.
**Mitigation:** pytest-cov with dynamic contexts captures per-test execution. This is the correct approach.
**Risk Level:** LOW

---

## 4. Coverage Over-Selection

### C6: Setup and Teardown Code
**Issue:** Tests share setup code (fixtures, setUp methods). Coverage attributes the setup code execution to all tests that use it.
**Impact:** A change to setup code selects all tests that use the fixture, even if the test itself is not affected.
**Example:** `conftest.py` fixture is used by 100 tests. A change to the fixture selects all 100 tests.
**Mitigation:** This is correct behavior — all 100 tests may be affected by the fixture change. Over-selection is safe.
**Risk Level:** LOW — Over-selection is safe.

### C7: Utility Functions
**Issue:** A utility function (e.g., `format_sql`, `escape_string`) is called by many tests but is not semantically important to most of them.
**Impact:** A change to the utility function selects many tests that do not actually depend on its behavior.
**Example:** `sqlglot/helper.py` `camel_to_snake()` is used by 50 tests. A change to it selects all 50.
**Mitigation:** This is a precision issue, not a safety issue. Over-selection is safe. The score impact is acceptable.
**Risk Level:** LOW — Over-selection is safe.

---

## 5. Coverage vs Static Analysis Comparison

| Aspect | Coverage | Import Graph | NameRTS | Call Graph |
|---|---|---|---|---|
| Evidence type | Execution | Static | Static | Static |
| Completeness | Partial (executed only) | Partial (direct only) | Partial (pruning risk) | Very partial (49%) |
| Precision | High | Low | Medium | Medium |
| Safety for executed code | HIGH | MEDIUM | MEDIUM | LOW |
| Safety for unexecuted code | NONE | MEDIUM | MEDIUM | LOW |
| Build cost | High (test suite run) | Low | Low | Low |
| Runtime cost | Low | Low | Medium | Low |

---

## 6. Coverage Verdict

**Coverage is the most reliable selection layer but it is incomplete.** The red team concludes:

1. **Coverage should be the PRIMARY selection mechanism** — it has the highest precision and strongest evidence.
2. **Coverage gaps (unexecuted functions) are the main vulnerability** — fallback must handle them.
3. **Function-level coverage is sufficient** — line-level adds marginal value with significant cost.
4. **Coverage over-selection is safe** — the danger is under-selection (misses).
5. **Coverage + import + aggressive fallback is safer than coverage + NameRTS + import + call graph + fallback** — fewer layers means fewer failure modes.

**Recommendation:** Prioritize coverage map quality. Ensure the baseline test suite runs comprehensively. Make fallback handle all uncovered changed functions.
