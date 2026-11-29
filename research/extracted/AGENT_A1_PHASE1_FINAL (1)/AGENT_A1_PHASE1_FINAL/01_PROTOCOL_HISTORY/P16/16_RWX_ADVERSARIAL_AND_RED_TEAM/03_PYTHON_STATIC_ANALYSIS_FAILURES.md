# Python Static Analysis Failures

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — STATIC ANALYSIS LIMITATIONS

---

## 1. Purpose

Challenge every proposed static-analysis assumption. Python is a dynamic language with features that fundamentally resist static analysis. The red team must identify which analysis techniques are safe, which are approximate, and which are fundamentally limited.

---

## 2. Parsing Problems

### P1: Syntax Changes in Patches
**Issue:** A patch may introduce syntax that is valid Python but uses features not present in the baseline AST parser's assumptions.
**Example:** Pattern matching (match/case) introduced in Python 3.10. If the baseline parser was written for 3.9, it may fail.
**Impact:** Parse error causes fallback to safe mode. Not catastrophic if fallback works.
**Mitigation:** Use Python 3.11+ for AST parsing. Handle SyntaxError gracefully.
**Risk Level:** LOW

### P2: Incomplete Fragments in Diffs
**Issue:** Unified diffs show fragments of code, not complete files. A changed line may reference a variable defined elsewhere in the file, making it impossible to determine the changed symbol from the patch alone.
**Example:** Patch changes `return helper(x)` but `helper` is defined 500 lines earlier. The patch parser sees the call but not the definition.
**Impact:** Symbol extraction from patches is inherently incomplete. We cannot reliably determine which function is changed from a diff alone.
**Mitigation:** Parse the full file from the repository to determine context. The patch tells us which file and line changed; the full file tells us the containing function/class.
**Risk Level:** MEDIUM — This is a real limitation. The architecture must parse full files, not just diffs.

### P3: Multiline Constructs
**Issue:** Decorators, function definitions, and class definitions can span multiple lines. A diff may show only part of the construct.
**Example:**
```python
@decorator(
    arg1,
    arg2
)
def func():
```
A patch changing `arg2` may not clearly indicate that `func` is the affected function.
**Impact:** Symbol extraction may miss the containing function.
**Mitigation:** Parse the full file, use line numbers to map changes to containing functions.
**Risk Level:** MEDIUM

### P4: Nested Definitions
**Issue:** Functions defined inside other functions, or methods inside classes inside functions.
**Example:** A closure or factory function. The qualified name depends on nesting depth.
**Impact:** Qualified name construction may be incorrect.
**Mitigation:** Track nesting during AST traversal. Use `__qualname__`-style naming.
**Risk Level:** LOW

### P5: Async Functions and Generators
**Issue:** `async def`, generators, and coroutines have different execution semantics but appear as normal FunctionDef nodes in the AST.
**Impact:** No special handling needed for dependency analysis, but test discovery may need to distinguish them.
**Risk Level:** VERY LOW

---

## 3. Binding Problems

### B1: Shadowed Variables
**Issue:** A local variable shadows a module-level name. Static analysis may incorrectly associate a name usage with the wrong definition.
**Example:**
```python
parse = "string"  # shadows the function parse()
def func():
    return parse  # refers to the string, not the function
```
**Impact:** NameRTS may incorrectly propagate the string assignment to tests using `parse()`.
**Mitigation:** This causes over-selection, not misses. Over-selection is safe.
**Risk Level:** LOW — Safe over-selection.

### B2: Wildcard Imports
**Issue:** `from module import *` imports all names from a module without explicitly listing them.
**Impact:** Static analysis cannot determine which names are imported.
**Mitigation:** Conservative approach: assume all exported names from the module are imported. This over-selects but is safe.
**Risk Level:** LOW — Safe over-selection.

### B3: Conditional Definitions
**Issue:** A function or class may be defined conditionally.
**Example:**
```python
if sys.version_info >= (3, 10):
    def new_feature(): ...
else:
    def new_feature(): ...
```
**Impact:** Static analysis sees both definitions. NameRTS may propagate both.
**Mitigation:** Over-selection is safe.
**Risk Level:** LOW

### B4: Dynamic Assignment
**Issue:** Names can be created dynamically at runtime.
**Example:** `globals()[name] = value`, `setattr(obj, name, value)`.
**Impact:** Static analysis cannot track dynamic name creation.
**Mitigation:** Risk classifier detects `globals()`, `setattr()`, `exec()` patterns and flags HIGH risk.
**Risk Level:** MEDIUM — Dynamic assignment bypasses all static analysis.

### B5: Class Attributes and Inheritance
**Issue:** A class may inherit from another class. Changes to the parent affect the child. Static analysis must track inheritance chains.
**Example:** `class Child(Parent): pass`. Change to `Parent.method` affects `Child().method()`.
**Impact:** If inheritance is not tracked, tests for Child may be missed when Parent changes.
**Mitigation:** Build class hierarchy graph during AST analysis. When a parent class changes, add tests for all child classes.
**Risk Level:** HIGH — Inheritance is common in Python. This is a genuine gap.

### B6: Descriptor Protocol
**Issue:** `__get__`, `__set__`, `__delete__` define descriptor behavior. Changes to descriptors affect all attribute access.
**Impact:** Static analysis cannot fully track descriptor effects.
**Mitigation:** Risk classifier flags descriptor changes as MEDIUM/HIGH.
**Risk Level:** MEDIUM

---

## 4. Runtime Problems

### R1: Dynamic Imports
**Issue:** `importlib.import_module()`, `__import__()`, `eval("import X")` bypass static import analysis.
**Impact:** Tests that use dynamically imported modules are not selected.
**Mitigation:** Risk classifier detects dynamic import patterns. Flags HIGH risk.
**Risk Level:** HIGH — Dynamic imports are a known blind spot.

### R2: getattr and setattr
**Issue:** `getattr(obj, "method_name")` resolves attribute access at runtime. Static analysis cannot determine which attribute is accessed.
**Impact:** NameRTS and call graph miss the dependency.
**Mitigation:** Risk classifier detects getattr/setattr patterns. Flags MEDIUM/HIGH risk.
**Risk Level:** MEDIUM

### R3: Monkey Patching
**Issue:** Code modifies classes or modules at runtime: `SomeClass.method = new_method`.
**Impact:** Static analysis cannot track runtime modifications.
**Mitigation:** Risk classifier detects monkey patching patterns. Flags HIGH risk.
**Risk Level:** MEDIUM

### R4: Reflection and Introspection
**Issue:** `inspect`, `vars()`, `dir()`, `hasattr()` enable runtime introspection.
**Impact:** Dependencies discovered through introspection are invisible to static analysis.
**Mitigation:** Risk classifier detects reflection patterns. Flags MEDIUM risk.
**Risk Level:** LOW — Reflection rarely causes test failures directly.

### R5: Shared Mutable State
**Issue:** Module-level variables, singletons, and shared caches. A change to a shared variable in one module affects tests in another module that reads it.
**Impact:** Static analysis cannot track data flow through shared mutable state.
**Mitigation:** Risk classifier flags changes to module-level variables as MEDIUM. Coverage may catch it if tests executed the variable.
**Risk Level:** MEDIUM

---

## 5. NameRTS-Specific Challenges

### N1: No Multi-Revision Traces
**Issue:** The original NameRTS paper uses multi-revision execution traces to calibrate pruning. The competition provides only the baseline commit.
**Impact:** Context-aware pruning may be inaccurate without calibration data.
**Mitigation:** Disable pruning. Use full transitive propagation. Over-selection is safe.
**Risk Level:** HIGH — This is the red team's primary concern about NameRTS.

### N2: Common Name Explosion
**Issue:** Names like "parse", "run", "test", "value" are used throughout the codebase. Propagating these names causes massive over-selection.
**Impact:** Without pruning, NameRTS may select 80%+ of tests for every commit.
**Mitigation:** Filter built-ins and very common names. But filtering risks missing dependencies.
**Risk Level:** MEDIUM — Over-selection is safe but inflates score.

### N3: Name vs Object Identity
**Issue:** NameRTS tracks name usage, not object identity. Two different functions with the same name in different modules are treated as the same name.
**Impact:** False positive propagation across modules.
**Mitigation:** Over-selection is safe. Use qualified names where possible.
**Risk Level:** LOW — Safe over-selection.

---

## 6. Static Analysis Verdict

**Python static analysis is fundamentally incomplete for a dynamic language.** The red team concludes:

1. **Coverage is the only layer with execution evidence.** All other layers are speculative.
2. **NameRTS without multi-revision traces is risky.** Pruning should be disabled or made extremely conservative.
3. **Inheritance tracking is essential.** Missing this is a genuine gap.
4. **Dynamic features (imports, getattr, monkey patching) require fallback.** No static analysis can fully capture them.
5. **Over-selection from static analysis errors is always safe.** The danger is under-selection (misses).

**Recommendation:** Treat static analysis layers (import, NameRTS, call graph) as supplementary safety nets only. Never rely on them for primary selection. Coverage + aggressive fallback is the safest combination.
