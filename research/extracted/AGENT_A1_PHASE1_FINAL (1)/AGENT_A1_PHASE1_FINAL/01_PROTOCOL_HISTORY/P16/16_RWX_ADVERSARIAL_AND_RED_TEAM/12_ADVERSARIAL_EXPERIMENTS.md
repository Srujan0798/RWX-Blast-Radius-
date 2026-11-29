# Adversarial Experiments

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — EXPERIMENTS TO DISPROVE THE ARCHITECTURE

---

## 1. Purpose

These experiments are designed to disprove the proposed D+E+F architecture. Each experiment has an attack objective: to find a condition under which the architecture fails, misses a test, produces invalid output, or scores catastrophically. If an experiment cannot disprove the architecture, it provides evidence of robustness.

---

## 2. Experiment Taxonomy

| ID | Category | Attack Objective | Status |
|---|---|---|---|
| AE1 | Static analysis blind spots | Prove AST analysis misses dependencies | PLANNED |
| AE2 | Graph relationship failures | Prove graph propagation is incomplete | PLANNED |
| AE3 | Coverage relationship failures | Prove coverage gaps cause misses | PLANNED |
| AE4 | Dynamic Python cases | Prove dynamic features bypass all layers | PLANNED |
| AE5 | Multiple-file and renamed-file changes | Prove complex patches are mishandled | PLANNED |
| AE6 | Selection safety cases | Prove fallback is insufficient | PLANNED |
| AE7 | Worker imbalance cases | Prove scheduling is suboptimal | PLANNED |
| AE8 | CPU and memory stress cases | Prove resource limits are exceeded | PLANNED |
| AE9 | Malformed patch cases | Prove parser crashes or produces invalid output | PLANNED |
| AE10 | Output-contract failures | Prove validation misses invalid output | PLANNED |
| AE11 | Reproducibility failures | Prove output is non-deterministic | PLANNED |
| AE12 | Unseen-category generalization | Prove architecture fails on new change types | PLANNED |

---

## 3. AE1: Static Analysis Blind Spots

**Attack Objective:** Find a code change that static analysis (AST parsing, name extraction, import analysis) fails to correctly identify, leading to missed test dependencies.

### AE1.1: Nested Function Change
**Input:** Patch modifies a function defined inside another function (closure).
**Expected Vulnerability:** Qualified name construction may fail for nested functions. Coverage map may not record the nested function separately.
**Detection:** Check if the nested function is correctly identified in the changed functions set.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Changed nested function is not in the selected test set.
**Required Correction:** Improve qualified name construction for nested definitions.

### AE1.2: Lambda Expression Change
**Input:** Patch modifies a lambda expression assigned to a variable.
**Expected Vulnerability:** Lambda expressions do not have names in the AST. NameRTS cannot track them.
**Detection:** Check if tests using the lambda variable are selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Lambda change causes missed tests.
**Required Correction:** Track lambda assignments as named code elements.

### AE1.3: Property Decorator Change
**Input:** Patch modifies a @property getter or setter.
**Expected Vulnerability:** Property methods may not be correctly identified as changed functions. Decorator analysis may miss property-specific patterns.
**Detection:** Check if tests accessing the property are selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Property change causes missed tests.
**Required Correction:** Add property detection to decorator analysis.

### AE1.4: Class Variable Change
**Input:** Patch modifies a class variable (not instance variable).
**Expected Vulnerability:** Class variables are not functions. Coverage map may not record them. NameRTS may track the name but not associate it with tests.
**Detection:** Check if tests for the class are selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Class variable change causes missed tests.
**Required Correction:** Track class variables in NameRTS graph. Fallback for module-level variable changes.

---

## 4. AE2: Graph Relationship Failures

### AE2.1: Transitive Import Miss
**Input:** Module A imports B, B imports C. C is changed. Test imports A.
**Expected Vulnerability:** Import graph may only record direct imports. Test for A may not be selected if transitive closure is not computed.
**Detection:** Check if test for A is selected when C changes.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Transitive importer test is missed.
**Required Correction:** Compute transitive closure of import graph at build time.

### AE2.2: Name Propagation Stops Too Early
**Input:** Change propagates through 3+ name-usage hops: A defines x, B uses x and defines y, C uses y and defines z, test uses z.
**Expected Vulnerability:** Limited propagation depth may stop at B or C, missing the test.
**Detection:** Check if test is selected with varying propagation depths.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Test is missed with limited propagation.
**Required Correction:** Full transitive closure or fallback for deep propagation.

### AE2.3: Cyclic Import Handling
**Input:** Module A imports B, B imports A. A is changed.
**Expected Vulnerability:** Cycle detection may fail, causing infinite loops or incomplete traversal.
**Detection:** Check if selector completes without error and selects appropriate tests.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Selector crashes or misses tests due to cyclic imports.
**Required Correction:** Implement cycle detection in import graph traversal.

---

## 5. AE3: Coverage Relationship Failures

### AE3.1: Uncovered Function Change
**Input:** Patch modifies a function that was never executed by any baseline test.
**Expected Vulnerability:** Coverage map has no entry. Other layers may miss it.
**Detection:** Check if tests in the module are selected via fallback.
**Compliance:** PERMITTED.
**Success Condition for Attack:** No tests selected for uncovered function change.
**Required Correction:** Fallback for uncovered functions: add all module tests.

### AE3.2: New Function Addition
**Input:** Patch adds a new function that is called by existing tests.
**Expected Vulnerability:** Coverage map has no entry for the new function. Import graph may catch the module.
**Detection:** Check if tests importing the module are selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Tests for new function are missed.
**Required Correction:** Fallback for new files: add all module tests.

---

## 6. AE4: Dynamic Python Cases

### AE4.1: Dynamic Import via importlib
**Input:** Patch modifies code that dynamically imports a module based on a string variable.
**Expected Vulnerability:** Static import graph cannot resolve dynamic imports. All layers may miss it.
**Detection:** Check if risk classifier detects the dynamic import pattern.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Dynamic import change causes missed tests.
**Required Correction:** Detect importlib, __import__ patterns in risk classifier.

### AE4.2: getattr Dynamic Attribute Access
**Input:** Patch modifies code using getattr(obj, attr_name) where attr_name is a variable.
**Expected Vulnerability:** Static analysis cannot resolve the attribute name. NameRTS and call graph miss the dependency.
**Detection:** Check if risk classifier flags getattr patterns.
**Compliance:** PERMITTED.
**Success Condition for Attack:** getattr change causes missed tests.
**Required Correction:** Detect getattr/setattr in risk classifier.

### AE4.3: Monkey Patching
**Input:** Patch modifies code that monkey-patches a class or module at runtime.
**Expected Vulnerability:** Static analysis cannot track runtime modifications.
**Detection:** Check if risk classifier detects monkey patching patterns.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Monkey patch change causes missed tests.
**Required Correction:** Detect monkey patching patterns in risk classifier.

---

## 7. AE5: Multiple-File and Renamed-File Changes

### AE5.1: File Rename with Changes
**Input:** Patch renames a file and modifies its content.
**Expected Vulnerability:** Patch parser may treat rename as deletion + addition, missing the content changes.
**Detection:** Check if changes in renamed file are considered.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Changes in renamed file are ignored.
**Required Correction:** Detect "rename from/to" patterns in patch parser.

### AE5.2: 10+ Files Changed
**Input:** Patch modifies 10+ files across multiple modules.
**Expected Vulnerability:** Risk classifier should trigger HIGH fallback. But if threshold is too high, fallback may not trigger.
**Detection:** Check if all changed modules' tests are selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Not all module tests selected for large commit.
**Required Correction:** Lower threshold for multi-file fallback.

---

## 8. AE6: Selection Safety Cases

### AE6.1: Core Module Change with Lenient Fallback
**Input:** Patch modifies parser.py but only 1 line. Risk classifier classifies as LOW.
**Expected Vulnerability:** parser.py is a core module. Even 1-line changes can have far-reaching effects. LOW classification may not trigger fallback.
**Detection:** Check if all tests are selected for parser.py changes.
**Compliance:** PERMITTED.
**Success Condition for Attack:** parser.py change with LOW risk misses tests.
**Required Correction:** Any change to core modules triggers at least MEDIUM fallback.

### AE6.2: Indirect Dependency Through Shared State
**Input:** Patch modifies a global variable in module A. Test in module B reads the variable through an import.
**Expected Vulnerability:** Coverage may not record global variable access. NameRTS may track the variable name but not propagate to the test.
**Detection:** Check if test in module B is selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Indirect dependency through shared state is missed.
**Required Correction:** Track module-level variables in NameRTS. Fallback for global state changes.

---

## 9. AE7-AE12: Additional Adversarial Experiments

### AE7: Worker Imbalance
**Input:** Selected tests have highly skewed durations (1 test at 10,000ms, 49 tests at 10ms).
**Expected Vulnerability:** LPT assigns the long test to one worker. The other worker gets 49 short tests. Makespan is dominated by the long test.
**Detection:** Check if worker assignment is optimal.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Suboptimal worker assignment increases score.
**Required Correction:** LPT is already optimal for this case. No fix needed.

### AE8: Memory Stress
**Input:** Run selector on 30 commits with maximum map sizes.
**Expected Vulnerability:** Memory usage grows beyond limits.
**Detection:** Monitor peak memory with tracemalloc.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Memory exceeds 100 MB.
**Required Correction:** Optimize map sizes or streaming processing.

### AE9: Malformed Patch
**Input:** Patch file with random binary data.
**Expected Vulnerability:** Parser crashes.
**Detection:** Run selector and check for exceptions.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Selector crashes on malformed patch.
**Required Correction:** Exception handling in patch parser.

### AE10: Output Contract Violation
**Input:** Inject a bug that causes duplicate test IDs in output.
**Expected Vulnerability:** Validator does not catch the duplicate.
**Detection:** Run validator on buggy output.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Invalid output passes validation.
**Required Correction:** Strengthen validator duplicate detection.

### AE11: Non-Determinism
**Input:** Run selector 3 times on identical input with os.walk() unsorted.
**Expected Vulnerability:** Output differs between runs.
**Detection:** Compare outputs byte-for-byte.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Outputs differ.
**Required Correction:** Sort all iteration over sets, dicts, and directory listings.

### AE12: Unseen Change Type
**Input:** Patch modifies a metaclass definition.
**Expected Vulnerability:** Metaclass changes affect all instances. Static analysis may not track this.
**Detection:** Check if tests for all affected classes are selected.
**Compliance:** PERMITTED.
**Success Condition for Attack:** Metaclass change misses tests.
**Required Correction:** Detect metaclass definitions. Flag changes as MEDIUM.
