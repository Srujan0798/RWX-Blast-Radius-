# Missed Test Failure Catalogue

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — CATASTROPHIC FAILURE ANALYSIS

---

## 1. Purpose

Identify every plausible way the proposed selector could miss a failing test. A single missed test costs 300,000,000ms — more than 5,000x the typical no-miss score. This catalogue is the red team's highest-priority deliverable.

---

## 2. Failure Taxonomy

Misses are categorized by root cause:
- **CATEGORY F1:** Coverage gaps (changed code not in baseline coverage)
- **CATEGORY F2:** Import graph gaps (indirect dependencies missed)
- **CATEGORY F3:** NameRTS gaps (name propagation failures)
- **CATEGORY F4:** Call graph gaps (dynamic dispatch, decorators missed)
- **CATEGORY F5:** Fallback failures (risk classifier misses the danger)
- **CATEGORY F6:** Patch parsing failures (change not detected)
- **CATEGORY F7:** Output validation failures (test selected but not in output)

---

## 3. CATEGORY F1: Coverage Gaps

### F1.1: New Function Not in Baseline Coverage
**Trigger:** Commit adds a new function that is called by existing tests but was never in the baseline.
**Why missed:** Coverage map has no entry for the new function.
**Detection:** Import graph may catch it (if test imports the module). NameRTS may catch it (if test uses the function name). Fallback may catch it (if file count or module risk triggers).
**Risk:** MEDIUM — Depends on whether other layers catch it.
**Mitigation:** Fallback for new files: any new file addition triggers MEDIUM risk. Any changed module triggers import graph lookup.

### F1.2: Changed Function Never Executed in Baseline
**Trigger:** A private helper function was never executed by any test in the baseline suite.
**Why missed:** Coverage map has no entry for this function.
**Detection:** Import graph may catch it (if test imports the module). NameRTS may catch it (if test uses the helper's name). Call graph may catch it (if test calls a function that calls the helper).
**Risk:** MEDIUM — Common for private helpers.
**Mitigation:** Fallback rule: any changed function not in coverage map should trigger adding all tests in the module.

### F1.3: Conditional Code Path Not Executed
**Trigger:** Change is in a branch (if/else, try/except) that was never taken in baseline tests.
**Why missed:** Coverage records the function but not the specific branch. The function is in the map, but the changed line may not trigger additional test selection.
**Detection:** If the function is in coverage, tests that executed it are selected. The changed line is in a function that IS selected.
**Risk:** LOW — If the function is in coverage, all tests that executed it are selected. The changed branch is in a selected function.
**Mitigation:** Function-level coverage is sufficient. Line-level is not needed for this case.

### F1.4: Decorator Definition Changed, Decorated Functions in Coverage
**Trigger:** A decorator definition is modified. Decorated functions were executed in baseline.
**Why missed:** Coverage map records the decorated functions, not the decorator itself.
**Detection:** If decorated functions are in coverage, tests that executed them are selected. The decorator change affects functions that ARE selected.
**Risk:** LOW — Decorated functions are in coverage.
**Mitigation:** None needed if decorated functions are covered.

### F1.5: Decorator Definition Changed, Decorated Functions NOT in Coverage
**Trigger:** A decorator is modified, and the decorated functions were never executed in baseline.
**Why missed:** Coverage has no entry for decorated functions. Decorator itself is not in coverage.
**Detection:** Import graph may catch the module. NameRTS may catch decorator name usage. Fallback may catch it if decorator file is flagged.
**Risk:** HIGH — This is a genuine gap.
**Mitigation:** Add explicit decorator analysis: if a file containing decorator definitions changes, add all tests for all decorated functions. Add decorator files to core module list.

---

## 4. CATEGORY F2: Import Graph Gaps

### F2.1: Indirect Import Through Intermediate Module
**Trigger:** Module A imports B, B imports C. C is changed. Test imports A.
**Why missed:** Import graph may only record direct imports (A->B, B->C), not transitive importers of C (A).
**Detection:** If import graph includes transitive closure, A is flagged. If not, only B's tests are selected.
**Risk:** MEDIUM — Depends on whether transitive closure is computed.
**Mitigation:** Compute transitive closure of import graph at build time. Or: fallback for any module change adds all tests in the module's dependency tree.

### F2.2: Dynamic Import
**Trigger:** Code uses `importlib.import_module("sqlglot.dialects." + dialect_name)`.
**Why missed:** Static import graph cannot resolve dynamic imports.
**Detection:** Risk classifier should detect dynamic import patterns.
**Risk:** HIGH — Dynamic imports bypass all static analysis.
**Mitigation:** Detect `importlib`, `__import__`, `eval` with import-like strings in risk classifier. Flag as HIGH risk. Add all tests in dynamically importable modules.

### F2.3: Conditional Import
**Trigger:** Import inside if/try block: `if condition: import module`.
**Why missed:** Static AST analysis sees the import but cannot determine if it is executed.
**Detection:** Import graph includes it regardless (conservative). This is actually safe, not a gap.
**Risk:** LOW — Static analysis includes conditional imports.

### F2.4: Wildcard Import
**Trigger:** `from module import *`.
**Why missed:** Wildcard imports make it unclear which names are imported.
**Detection:** Conservative approach: assume all names from the module are imported. This may over-select but is safe.
**Risk:** LOW — Conservative handling is safe.

---

## 5. CATEGORY F3: NameRTS Gaps

### F3.1: Common Name Pruning
**Trigger:** A changed function defines a common name like "parse" or "run". Many tests use this name.
**Why missed:** If pruning is too aggressive, it may filter out legitimate usages.
**Detection:** Pruning should be conservative: only filter built-ins and standard library names.
**Risk:** MEDIUM — Pruning logic is the critical vulnerability.
**Mitigation:** Disable context-aware pruning. Use full transitive propagation. Over-selection is preferable to misses.

### F3.2: Name Shadowing
**Trigger:** A local variable in a function shadows a module-level name. The test uses the module-level name, not the local one.
**Why missed:** NameRTS may incorrectly propagate the local variable change to tests using the module-level name.
**Detection:** This causes over-selection, not misses. Over-selection is safe.
**Risk:** LOW — Over-selection is safe.

### F3.3: Dynamic Name Resolution
**Trigger:** `getattr(obj, name)` where `name` is a variable.
**Why missed:** Static analysis cannot resolve the attribute name.
**Detection:** Risk classifier should detect getattr/setattr patterns.
**Risk:** HIGH — Dynamic name resolution bypasses static name analysis.
**Mitigation:** Detect getattr/setattr in risk classifier. Flag as HIGH risk.

### F3.4: Name Not in Graph (Built-in, External)
**Trigger:** A changed function uses a built-in name like "len" or "print". Tests also use these names.
**Why missed:** If built-ins are in the name graph, they cause massive over-selection. If filtered, they cause no harm.
**Detection:** Built-in names should be filtered from the graph.
**Risk:** LOW — Built-ins should be excluded.

---

## 6. CATEGORY F4: Call Graph Gaps

### F4.1: Dynamic Dispatch
**Trigger:** `obj.method()` where `obj` type is determined at runtime.
**Why missed:** Static call graph cannot resolve which method is called.
**Detection:** NameRTS may catch the method name. Fallback may catch it.
**Risk:** MEDIUM — NameRTS handles name-based propagation.
**Mitigation:** NameRTS layer is specifically designed for this. Call graph is supplementary only.

### F4.2: Decorator as Call
**Trigger:** A decorator `@decorator` applied to a function is essentially a call to `decorator(func)`.
**Why missed:** Static call graph may not capture decorator application as a call.
**Detection:** NameRTS catches decorator name usage. Fallback catches decorator file changes.
**Risk:** LOW — Multiple layers handle this.

### F4.3: Callback Registration
**Trigger:** `register_callback(func)` where `func` is called later dynamically.
**Why missed:** Static call graph cannot trace callback invocation.
**Detection:** NameRTS may catch the callback name. Fallback may catch it.
**Risk:** MEDIUM — Depends on callback pattern.
**Mitigation:** Detect common callback patterns in risk classifier.

---

## 7. CATEGORY F5: Fallback Failures

### F5.1: Threshold Too Lenient
**Trigger:** A commit changes 1 file with 15 lines in a non-core module. The change actually breaks a test through an indirect dependency.
**Why missed:** Risk classifier classifies as LOW (1 file, < 20 lines, non-core). No fallback triggered.
**Detection:** Only coverage/import/NameRTS layers can catch it. If all miss, the test is missed.
**Risk:** HIGH — This is the most dangerous failure mode.
**Mitigation:** Lower thresholds. Any change to any file should trigger at least import-graph-based selection (which happens automatically). Consider making the default fallback more aggressive: always add all tests in changed modules regardless of risk level.

### F5.2: Core Module List Incomplete
**Trigger:** A change in a file not in the core module list causes a miss in a distant test.
**Why missed:** The file is not flagged as critical, so no all-module fallback.
**Detection:** Import graph and NameRTS should still catch it if there is a dependency.
**Risk:** MEDIUM — Depends on dependency graph completeness.
**Mitigation:** Expand core module list to include all files that define shared abstractions (helper.py, util.py, base.py, etc.).

### F5.3: Risk Classifier Bug
**Trigger:** A bug in the risk classifier causes incorrect classification.
**Why missed:** Wrong risk level leads to insufficient fallback.
**Detection:** Risk classifier is simple rule-based. Bugs are unlikely but possible.
**Risk:** LOW — Simple code is less bug-prone.
**Mitigation:** Unit tests for risk classifier. Conservative defaults.

---

## 8. CATEGORY F6: Patch Parsing Failures

### F6.1: Binary Patch
**Trigger:** Patch contains binary file changes.
**Why missed:** Binary patches are skipped. If the binary file affects test behavior, no tests are selected.
**Risk:** VERY LOW — Binary files rarely affect Python test behavior.
**Mitigation:** Skip binary files. Log warning.

### F6.2: Rename Not Detected
**Trigger:** Git diff shows a file rename, but parser treats it as deletion + addition.
**Why missed:** Changes in the renamed file are not tracked.
**Risk:** LOW — Renames are relatively rare.
**Mitigation:** Detect "rename from/to" patterns in patch parser.

### F6.3: Patch Format Edge Case
**Trigger:** Unusual diff format (e.g., combined diff, context diff).
**Why missed:** Parser may fail to extract changed lines.
**Risk:** LOW — Unified diff is the standard format.
**Mitigation:** Parser handles standard unified diff. Unusual formats trigger fallback.

---

## 9. CATEGORY F7: Output Validation Failures

### F7.1: Test Selected But Not in Output
**Trigger:** A bug in serialization or worker assignment drops a selected test.
**Why missed:** Test was correctly selected but incorrectly output.
**Risk:** LOW — Validation layer catches this.
**Mitigation:** M10 validator checks that all selected tests are in output.

### F7.2: Worker Assignment Drops Test
**Trigger:** A test is in test_ids but not assigned to any worker.
**Why missed:** Test is selected but not executed.
**Risk:** LOW — Validation rule 8 checks this.
**Mitigation:** M10 validator checks union of workers equals test_ids.

---

## 10. Miss Risk Summary

| Category | Highest Risk Scenario | Probability | Impact | Mitigation Priority |
|---|---|---|---|---|
| F1 Coverage | F1.5: Decorator not covered | MEDIUM | CATASTROPHIC | P0 |
| F2 Import | F2.2: Dynamic import | LOW | CATASTROPHIC | P0 |
| F3 NameRTS | F3.1: Pruning too aggressive | MEDIUM | CATASTROPHIC | P0 |
| F4 Call Graph | F4.1: Dynamic dispatch | MEDIUM | HIGH | P1 |
| F5 Fallback | F5.1: Threshold too lenient | MEDIUM | CATASTROPHIC | P0 |
| F6 Parsing | F6.2: Rename not detected | LOW | MEDIUM | P1 |
| F7 Output | F7.1: Serialization bug | LOW | CATASTROPHIC | P0 |

**The red team's highest concern: F5.1 (threshold too lenient) and F3.1 (NameRTS pruning). These are the most likely sources of a catastrophic miss.**
