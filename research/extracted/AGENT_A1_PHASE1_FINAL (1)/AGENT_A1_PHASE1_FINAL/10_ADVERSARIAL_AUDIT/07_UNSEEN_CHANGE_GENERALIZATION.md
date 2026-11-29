# Unseen Change Generalization

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — GENERALIZATION RISK ANALYSIS

---

## 1. Purpose

The final evaluation contains unseen changes not present in the 30 sample commits. The red team must identify change types that the architecture may not handle and determine whether conservative fallback is sufficient for generalization.

---

## 2. Change Type Taxonomy

### Type 1: Simple Function Implementation Change
**Description:** A single function's body is modified. No signature change, no new imports.
**Architecture handling:** Coverage map catches it (function is in map). Import graph may also catch it (module imported by tests).
**Risk:** LOW — Well-handled by coverage.

### Type 2: Function Signature Change
**Description:** A function's parameters are modified (added, removed, renamed, default values changed).
**Architecture handling:** Coverage map catches it (function is in map). Tests that call the function with old signature may fail.
**Risk:** LOW — Coverage handles this.

### Type 3: Class Method Change
**Description:** A method in a class is modified.
**Architecture handling:** Coverage map catches it. Import graph catches module imports. NameRTS catches method name usage.
**Risk:** LOW — Multiple layers handle this.

### Type 4: Inheritance Modification
**Description:** A parent class is modified. Child classes inherit the change.
**Architecture handling:** Coverage map catches parent class methods. BUT: child class tests may not directly execute parent methods. NameRTS may catch inheritance relationships if class hierarchy is tracked.
**Risk:** MEDIUM-HIGH — If child class tests do not directly call parent methods, coverage may miss them.
**Mitigation:** Track class hierarchy in AST analysis. When a parent class changes, add tests for all child classes.

### Type 5: Import Modification
**Description:** Import statements are added, removed, or changed.
**Architecture handling:** Import graph catches module-level changes. NameRTS catches name changes.
**Risk:** LOW — Import graph handles this.

### Type 6: Shared Variable Modification
**Description:** A module-level constant, global variable, or class attribute is modified.
**Architecture handling:** Coverage may not record module-level variable access. NameRTS may catch the variable name. Import graph catches the module.
**Risk:** MEDIUM — Coverage may miss module-level variables if they are not inside functions.
**Mitigation:** NameRTS should track module-level names. Fallback for module-level variable changes.

### Type 7: Global State Modification
**Description:** Changes to singletons, registries, caches, or global configuration.
**Architecture handling:** Coverage may catch functions that access the global state. NameRTS may catch the registry name.
**Risk:** MEDIUM — Global state changes can affect distant tests.
**Mitigation:** Detect singleton/registry patterns in risk classifier. Flag as MEDIUM/HIGH risk.

### Type 8: Multiple-File Change
**Description:** A commit modifies 3+ files across different modules.
**Architecture handling:** Each file is processed independently. Union of all layer results. Fallback triggers for multiple files.
**Risk:** LOW — Fallback handles this.

### Type 9: New Module Addition
**Description:** A completely new Python file is added.
**Architecture handling:** Coverage map has no entry (new code). Import graph may catch if existing tests import it. NameRTS may catch if existing code uses new names.
**Risk:** MEDIUM — Coverage cannot help. Import and NameRTS may catch it.
**Mitigation:** Fallback for new files: add all tests in modules that import the new file's directory.

### Type 10: Module Deletion
**Description:** A file is deleted.
**Architecture handling:** Patch parser detects deletion. No code to analyze. Tests that imported the module may fail.
**Risk:** MEDIUM — Import graph can identify importers of the deleted module.
**Mitigation:** For deleted modules, add all tests that imported them.

### Type 11: File Rename
**Description:** A file is renamed (git mv).
**Architecture handling:** Patch parser must detect rename. Changes in renamed file must be tracked.
**Risk:** LOW-MEDIUM — Rename detection is needed.
**Mitigation:** Detect "rename from/to" in patch parser.

### Type 12: Refactoring
**Description:** Code is moved between files, functions are extracted, classes are reorganized.
**Architecture handling:** Multiple files changed, multiple functions affected. Fallback triggers for multiple files.
**Risk:** LOW — Fallback handles this.

### Type 13: Cross-Module Dependency Change
**Description:** A change in module A affects behavior in module B through an interface, protocol, or shared abstraction.
**Architecture handling:** Coverage catches module A. Import graph catches importers of A. NameRTS may catch interface name usage.
**Risk:** MEDIUM — If the interface is not explicitly named (duck typing), NameRTS may miss it.
**Mitigation:** Detect abstract base classes, protocols, and interface definitions. Flag changes to them as MEDIUM risk.

### Type 14: Decorator Change
**Description:** A decorator definition is modified or a new decorator is applied.
**Architecture handling:** Decorator definition changes may not be in coverage. Decorated functions may be in coverage.
**Risk:** HIGH — See F1.5 in missed test catalogue.
**Mitigation:** Explicit decorator analysis. Flag decorator file changes as MEDIUM/HIGH.

### Type 15: Dynamically Resolved References
**Description:** getattr, setattr, importlib, eval, exec with dynamic strings.
**Architecture handling:** Static analysis cannot resolve dynamic references.
**Risk:** HIGH — All static layers miss these.
**Mitigation:** Risk classifier detects dynamic patterns. Flags HIGH risk.

### Type 16: Metaclass or Descriptor Change
**Description:** Changes to __new__, __init_subclass__, __get__, __set__, or metaclass behavior.
**Architecture handling:** These affect all instances of the class. Coverage may catch the methods. NameRTS may catch the names.
**Risk:** MEDIUM — Affects all class instances broadly.
**Mitigation:** Detect metaclass and descriptor definitions. Flag changes as MEDIUM.

### Type 17: Exception Hierarchy Change
**Description:** Exception classes are added, removed, or modified. Exception handling code is changed.
**Architecture handling:** Coverage catches exception classes if they are raised in tested code. Import graph catches module imports.
**Risk:** LOW-MEDIUM — Exception changes can affect distant try/except blocks.
**Mitigation:** Detect Exception subclasses. Flag changes as MEDIUM.

### Type 18: Test File Change
**Description:** The commit modifies a test file itself.
**Architecture handling:** Test file changes should select the modified test and potentially related tests.
**Risk:** LOW — The modified test should be selected. Coverage may not have test files in the map.
**Mitigation:** Always include tests from changed test files.

---

## 3. Generalization Risk Matrix

| Change Type | Coverage | Import | NameRTS | Fallback | Overall Risk |
|---|---|---|---|---|---|
| Simple function change | HIGH | MEDIUM | LOW | LOW | LOW |
| Signature change | HIGH | MEDIUM | LOW | LOW | LOW |
| Class method change | HIGH | MEDIUM | LOW | LOW | LOW |
| Inheritance modification | MEDIUM | LOW | MEDIUM | MEDIUM | MEDIUM-HIGH |
| Import modification | LOW | HIGH | MEDIUM | LOW | LOW |
| Shared variable | LOW | MEDIUM | MEDIUM | MEDIUM | MEDIUM |
| Global state | LOW | LOW | LOW | MEDIUM | MEDIUM |
| Multiple-file change | MEDIUM | MEDIUM | MEDIUM | LOW | LOW |
| New module | NONE | MEDIUM | MEDIUM | MEDIUM | MEDIUM |
| Module deletion | NONE | HIGH | LOW | MEDIUM | MEDIUM |
| File rename | LOW | MEDIUM | LOW | LOW | LOW-MEDIUM |
| Refactoring | MEDIUM | MEDIUM | MEDIUM | LOW | LOW |
| Cross-module dependency | MEDIUM | MEDIUM | MEDIUM | MEDIUM | MEDIUM |
| Decorator change | LOW | LOW | MEDIUM | HIGH | HIGH |
| Dynamic references | NONE | NONE | NONE | HIGH | HIGH |
| Metaclass/descriptor | MEDIUM | LOW | MEDIUM | MEDIUM | MEDIUM |
| Exception hierarchy | MEDIUM | MEDIUM | LOW | MEDIUM | LOW-MEDIUM |
| Test file change | NONE | LOW | LOW | LOW | LOW |

---

## 4. High-Risk Change Types Requiring Special Handling

### HR1: Decorator Changes
**Risk:** HIGH
**Why:** Decorator definitions may not be in coverage. Decorated functions may be in coverage, but if they are not, the change is missed.
**Required handling:**
- Detect decorator definition files in AST analysis
- If a decorator file changes, add all tests for all decorated functions
- Flag decorator files as core modules

### HR2: Dynamic References (getattr, importlib, eval)
**Risk:** HIGH
**Why:** All static analysis layers miss dynamic references.
**Required handling:**
- Detect dynamic patterns in risk classifier
- Flag as HIGH risk
- Add all tests in affected modules

### HR3: Inheritance Changes
**Risk:** MEDIUM-HIGH
**Why:** Changes to parent classes affect child class tests that may not directly execute parent methods.
**Required handling:**
- Build class hierarchy graph during AST analysis
- When a parent class changes, add tests for all child classes
- Track inheritance relationships in the codebase

### HR4: New Module Addition
**Risk:** MEDIUM
**Why:** Coverage has no entry for new code.
**Required handling:**
- Detect new files in patch parser
- Add all tests in modules that import the new file's package
- Fallback for new files: MEDIUM risk

---

## 5. Generalization Verdict

**The red team concludes that the architecture generalizes well for common change types (function changes, imports, multiple files) but has significant gaps for:**

1. **Decorator changes** — Requires explicit AST handling
2. **Dynamic references** — Requires risk classifier pattern detection
3. **Inheritance changes** — Requires class hierarchy tracking
4. **New modules** — Requires fallback for uncovered code

**The conservative fallback is the primary defense against these gaps.** If the risk classifier is sufficiently aggressive, these high-risk change types will trigger module-level or full-suite fallback, preventing misses.

**Recommendation:** Before Phase 2, add the following to the architecture:
1. Decorator file detection and special handling
2. Dynamic pattern detection (getattr, importlib, eval, setattr)
3. Class hierarchy graph for inheritance tracking
4. New file detection in patch parser
5. Lower thresholds for fallback (more aggressive)
