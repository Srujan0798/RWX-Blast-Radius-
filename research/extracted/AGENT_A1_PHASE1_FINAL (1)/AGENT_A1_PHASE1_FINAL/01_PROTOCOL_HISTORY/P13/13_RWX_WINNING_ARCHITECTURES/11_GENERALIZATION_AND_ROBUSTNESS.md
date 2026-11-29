# RWX Blast Radius — Generalization and Hidden-Test Robustness

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. The Hidden-Test Challenge

The final evaluation contains unseen changes not represented in the 30 sample commits. The architecture must generalize to:
- Unseen change types (new features, refactoring, bug fixes)
- Unseen file patterns (new modules, deleted modules)
- Unseen dynamic behavior patterns
- Unseen test-to-code relationships

**Key principle:** A selector that overfits to the 30 sample commits will fail on unseen changes. Generalization requires conservative fallback and defense in depth.

---

## 2. Change Type Generalization Matrix

### Change Type 1: Function Body Modifications
**Description:** Changes inside an existing function (bug fix, optimization, behavior change)
**Detection:** Patch shows changed lines within function boundaries
**Coverage layer handling:** If function was executed in baseline, coverage map catches affected tests
**NameRTS layer handling:** Function name is a defined name; tests that use the function are affected
**Risk:** LOW if function is in coverage map; MEDIUM if function was not in baseline coverage
**Fallback:** If function not in coverage, add all tests in module

### Change Type 2: New Function/Method Addition
**Description:** Adding a new function or method to an existing module
**Detection:** Patch shows new function definition
**Coverage layer handling:** New function not in baseline coverage (never executed)
**NameRTS layer handling:** New function name is a new defined name; tests that use the name are affected
**Import layer handling:** Tests importing the module may be affected
**Risk:** MEDIUM — coverage cannot help; rely on import + name propagation
**Fallback:** Add all tests in changed module

### Change Type 3: Function Signature Changes
**Description:** Changing parameters, return type, or decorators of an existing function
**Detection:** Patch shows changes to function definition line or decorator list
**Coverage layer handling:** Function body may be in coverage; signature change affects all callers
**NameRTS layer handling:** Function name change propagates to all users of the name
**Call graph layer handling:** Direct callers are affected
**Risk:** MEDIUM-HIGH — signature changes can break callers in unexpected ways
**Fallback:** If decorator or parameter pattern changes, add all module tests

### Change Type 4: Class Definition Changes
**Description:** Modifying class body, methods, inheritance, or metaclass
**Detection:** Patch shows changes within class boundaries
**Coverage layer handling:** Class methods in coverage catch affected tests
**NameRTS layer handling:** Class name and method names propagate to users
**Inheritance handling:** Subclasses and method overrides may be affected
**Risk:** MEDIUM — inheritance chains may extend beyond changed module
**Fallback:** If metaclass or base class changes, add all tests in module hierarchy

### Change Type 5: Import Changes
**Description:** Adding, removing, or modifying imports
**Detection:** Patch shows changes to import statements
**Import layer handling:** Direct — tests importing affected modules are selected
**Coverage layer handling:** Indirect — changed import may affect execution flow
**Risk:** LOW-MEDIUM — import changes are deterministic and well-captured
**Fallback:** Add tests importing changed modules (already handled by import layer)

### Change Type 6: Global State / Module-Level Changes
**Description:** Changes to module-level variables, constants, or initialization code
**Detection:** Patch shows changes outside function/class definitions
**Coverage layer handling:** Module-level code executes on import; coverage may catch if executed during test setup
**NameRTS layer handling:** Global names propagate to all users
**Risk:** MEDIUM — module-level code runs on import, affecting all tests that import the module
**Fallback:** Add all tests importing the changed module

### Change Type 7: Decorator / Metaclass Changes
**Description:** Modifying decorator definitions or applying new decorators
**Detection:** Patch shows decorator function changes or new decorator applications
**Coverage layer handling:** May not catch if decorator logic not directly tested
**NameRTS layer handling:** Decorator name propagates to all decorated functions
**Risk:** HIGH — decorators transform function behavior at definition time
**Fallback:** If decorator changes, add all tests in affected modules

### Change Type 8: Dynamic Feature Usage
**Description:** Changes involving eval, exec, getattr, dynamic imports, monkey-patching
**Detection:** Regex pattern matching on changed code content
**Coverage layer handling:** Cannot reliably catch dynamic behavior
**Static analysis handling:** Cannot fully resolve dynamic dependencies
**Risk:** VERY HIGH — dynamic features create unbounded dependency possibilities
**Fallback:** Add ALL tests in changed modules (Tier 3 fallback)

### Change Type 9: conftest.py / Fixture Changes
**Description:** Changes to test fixtures, conftest.py, or test utilities
**Detection:** File path matches conftest.py or fixture patterns
**Coverage layer handling:** Fixtures run before tests; coverage may catch if fixture code is instrumented
**Fixture map handling:** Direct mapping from fixture to affected tests
**Risk:** HIGH — fixtures affect all tests in the directory tree
**Fallback:** Add ALL tests in affected directory and subdirectories (Tier 4)

### Change Type 10: New Module Addition
**Description:** Adding an entirely new Python module
**Detection:** New file in patch
**Coverage layer handling:** No baseline coverage for new module
**Import layer handling:** No existing imports of new module
**NameRTS layer handling:** New names defined but not yet used in baseline
**Risk:** MEDIUM — tests that will use the new module are not in baseline
**Fallback:** Add all tests in modules that import the parent package

### Change Type 11: Module Deletion
**Description:** Removing an existing Python module
**Detection:** Deleted file in patch
**Coverage layer handling:** Tests that imported the module may fail
**Import layer handling:** Reverse import graph catches tests importing deleted module
**Risk:** LOW-MEDIUM — import graph handles this deterministically
**Fallback:** Add all tests that imported the deleted module

### Change Type 12: Refactoring (Move/Rename)
**Description:** Moving functions/classes between modules or renaming
**Detection:** Patch shows deletions in one file and additions in another
**Coverage layer handling:** May miss if tests reference old names
**NameRTS layer handling:** Name changes propagate if aliases maintained
**Import layer handling:** Import paths may change
**Risk:** MEDIUM — refactoring can break implicit dependencies
**Fallback:** Add tests in both old and new modules

---

## 3. Generalization Risk Assessment

| Change Type | Coverage | Import | NameRTS | Call Graph | Fallback Needed | Overall Risk |
|---|---|---|---|---|---|---|
| Function body mod | Strong | Medium | Strong | Medium | Low | LOW |
| New function | None | Medium | Strong | Weak | Medium | MEDIUM |
| Signature change | Medium | Medium | Strong | Strong | Medium | MEDIUM-HIGH |
| Class definition | Strong | Medium | Strong | Medium | Medium | MEDIUM |
| Import changes | Weak | Strong | Medium | Weak | Low | LOW |
| Global state | Medium | Strong | Strong | Weak | Medium | MEDIUM |
| Decorator/metaclass | Weak | Medium | Strong | Weak | High | HIGH |
| Dynamic features | None | Weak | Medium | None | Very High | VERY HIGH |
| conftest/fixture | Weak | Weak | Medium | None | Very High | VERY HIGH |
| New module | None | Weak | Weak | None | Medium | MEDIUM |
| Module deletion | Weak | Strong | Medium | Weak | Low | LOW-MEDIUM |
| Refactoring | Medium | Medium | Medium | Medium | Medium | MEDIUM |

---

## 4. Defense-in-Depth for Unseen Changes

### Layer 1: Coverage (Strong for executed code)
- Catches all change types where changed code was executed in baseline
- Limitation: New code, unexecuted paths, dynamic features
- Mitigation: Supplement with other layers

### Layer 2: Import Graph (Strong for module relationships)
- Catches all tests that import changed modules
- Limitation: Fine-grained dependencies within modules
- Mitigation: Module-level fallback ensures no import-related misses

### Layer 3: NameRTS (Strong for symbol-level propagation)
- Catches symbol-level dependencies including decorators and dynamic dispatch through name usage
- Limitation: Common names cause cascades; may over-select
- Mitigation: Context-aware pruning + coverage filtering

### Layer 4: Uncertainty Fallback (Safety net)
- Catches all change types where static analysis is insufficient
- Dynamic features, core modules, fixtures: add all tests
- Limitation: Over-selection on high-risk commits
- Mitigation: Only applied when evidence is weak

---

## 5. Overfitting Prevention Strategies

### Strategy 1: Conservative Threshold Calibration
- Calibrate risk thresholds on sample set but err on the side of conservatism
- A threshold that over-selects on sample commits is safer than one that misses
- Use cross-validation: calibrate on 20 samples, validate on 10 held-out

### Strategy 2: No Patch-Specific Lookup
- Do not memorize sample commit answers
- Do not build patch-to-failing-test mappings
- All dependencies must be derived from general codebase analysis

### Strategy 3: Generalizable Dependency Types
- Coverage: general execution relationships
- Import: general module dependencies
- NameRTS: general symbol propagation
- These are properties of the codebase, not specific commits

### Strategy 4: Tiered Fallback for Unknown Patterns
- If a change pattern is not recognized, default to conservative fallback
- Unknown = high risk; add all tests in changed modules
- Better to over-select than miss on an unseen pattern

### Strategy 5: Synthetic Patch Testing
- Create synthetic patches for change types not in sample set
- New module, decorator change, dynamic import, empty patch
- Verify selector handles all patterns without crashes or empty selections

---

## 6. Robustness Validation Plan

### Phase 2 Experiment: Synthetic Patch Suite
**Purpose:** Validate selector on change types not in sample set
**Patches:**
1. Empty patch (no changes) — should select no tests or minimal tests
2. Comment-only change — should select no tests
3. New module addition — should select tests importing parent package
4. Function deletion — should select tests calling deleted function
5. Decorator change — should select all decorated function tests
6. conftest.py change — should select all tests in directory
7. Dynamic import addition — should trigger fallback
8. Global variable change — should select importing tests
9. Refactoring (move function) — should select tests in both modules
10. Core module (parser.py) change — should select all tests

**Pass criteria:**
- No crashes on any patch type
- No empty selection for non-empty code changes
- Reasonable selections (not empty, not full suite unless justified)
- All output validation rules pass

---

## 7. Hidden-Test Score Impact Estimation

### Scenario Analysis

**Best case:** Hidden tests are similar to sample tests (function body modifications, import changes)
- Expected recall: > 95%
- Expected score: 400–450s

**Moderate case:** Hidden tests include new features, signature changes, some dynamic features
- Expected recall: 90–95%
- Expected score: 450–550s (if zero misses maintained via fallback)

**Worst case:** Hidden tests include many decorator changes, dynamic features, or core module modifications
- Expected recall with fallback: > 95% (conservative fallback catches edge cases)
- Expected score: 500–700s (over-selection on fallback commits)

**Catastrophic case:** A hidden test has a dependency pattern missed by all layers and not caught by fallback
- One miss: +300s → total > 700s
- Two misses: +600s → total > 1000s (out of first-place contention)

**Conclusion:** The uncertainty-aware fallback is the critical generalization mechanism. Without it, unseen dynamic-feature or decorator changes could cause catastrophic misses.
