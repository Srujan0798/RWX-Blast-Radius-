# RWX Blast Radius — Python-Specific Regression Test Selection

**Protocol:** P05 — Research Area B (Python-Specific)
**Date:** 2026-11-21

---

## 1. Why Python Is Different

Python's dynamic features make regression test selection fundamentally harder than for statically-typed languages like Java. The TSE 2021 paper "Revisiting Test Impact Analysis in CI for Python" and the NameRTS paper (2026) identify the core challenges:

### Challenge 1: Dynamic Typing
Python's lack of static type information makes precise call-graph construction impossible in general. A variable `x` could hold any type at runtime, and which method `x.foo()` resolves to depends on the runtime type.

**Impact on RTS:** Call-graph-based selection (the dominant approach for Java) is inherently incomplete for Python. PyCG detects only 49% of call edges observed by DynaPyt at runtime <source-chip title="arXiv" url="https://arxiv.org/abs/2605.25356" />.

### Challenge 2: Eager Importing
When a submodule is imported (e.g., `sqlglot.expressions`), Python implicitly imports and executes all parent `__init__.py` files. This means a test that imports `sqlglot.expressions` transitively executes code from `sqlglot/__init__.py`, `sqlglot/parser/__init__.py`, etc.

**Impact on RTS:** File-level dependency analysis becomes overly conservative. A test that imports a leaf module is considered dependent on all parent modules, even if it never uses their code. This inflates dependency scopes and leaves little room for meaningful test reduction.

### Challenge 3: Dynamic Features
- Decorators transform functions at definition time
- Monkey-patching modifies objects at runtime
- `getattr`/`setattr` enable dynamic attribute access
- `eval`/`exec` enable runtime code generation
- Dynamic imports (`__import__`, `importlib`) resolve modules at runtime
- Global variables and shared state create implicit dependencies

**Impact on RTS:** Static analysis cannot fully capture these dependencies. Any RTS technique based purely on static analysis risks missing tests affected by changes through dynamic mechanisms.

---

## 2. Python-Specific RTS Approaches

### Approach A: Import Graph Reachability (File-Level)
**Tools:** pytest-impacted, pytest-collection, BabelRTS
**Principle:** If test T imports module M, and M is modified, T is selected.
**Strengths:** Simple, fast, handles eager importing correctly (all transitive imports are tracked)
**Weaknesses:** Overly conservative — selects all tests that transitively import a changed module, even if they don't use the changed code
**Safety:** High (if a test imports a changed module, it could be affected)
**Precision:** Low (many false positives due to eager importing)

**RWX Application:** Import graph is a strong baseline layer. It catches all module-level dependencies deterministically. The TSE 2021 paper found import dependency analysis is a strong baseline for Python.

### Approach B: Coverage-Based Selection
**Tools:** pytest-cov with dynamic contexts, coverage.py
**Principle:** If test T executed line L in a prior run, and L is modified, T is selected.
**Strengths:** Captures actual execution dependencies, not just import relationships; handles dynamic features indirectly (if dynamic code was executed, it's in the coverage map)
**Weaknesses:** Requires prior test execution; coverage can be broad due to eager importing; does not capture dependencies introduced after the coverage was recorded
**Safety:** High for executed code (if a test executed a changed line, it could be affected)
**Precision:** Medium (still includes eager-imported code, but more precise than import-only)

**RWX Application:** Coverage map is the most precise layer. Build-time coverage recording on the pinned commit captures all execution-time dependencies.

### Approach C: Call Graph Reachability (Function-Level)
**Tools:** pytest-diff-selector, PyCG
**Principle:** If test T calls function F (transitively), and F is modified, T is selected.
**Strengths:** Fine-grained; only selects tests that reach changed functions
**Weaknesses:** Incomplete for Python (49% edge detection per PyCG vs DynaPyt); misses dependencies through non-call mechanisms (global variables, shared state, dynamic dispatch)
**Safety:** Medium (misses tests affected through non-call paths)
**Precision:** High when edges are detected (few false positives)

**RWX Application:** Call graph is a supplementary layer. It adds precision for function-level dependencies but must not be relied upon as the sole selection mechanism.

### Approach D: Name-Based Dependency Propagation (NameRTS)
**Tools:** NameRTS (ZJU-CTAG)
**Principle:** Model the program as a bipartite graph of code elements and names. A test is selected if any modified code element is reachable from names used in the test.
**Strengths:** Avoids call-graph construction; handles Python's dynamic typing; fine-grained but conservative; 99.6% safety on benchmark
**Weaknesses:** Can trigger dependency cascades (name matching too many elements); requires pruning strategies; pruning relies on prior test execution traces
**Safety:** Very High (99.6% on 500 commits across 10 projects)
**Precision:** High (skips 69.90% of test files vs BabelRTS baseline)

**RWX Application:** NameRTS is the most promising approach for Python-specific test selection. The core name-based dependency propagation can be implemented at build time. The pruning strategies that rely on execution traces need adaptation for RWX's single-commit context.

---

## 3. The Python RTS Tradeoff Space

| Approach | Granularity | Safety | Precision | Build Cost | Runtime Cost | Python-Specific |
|---|---|---|---|---|---|---|
| Import graph | Module | High | Low | Very Low | Very Low | Yes (eager importing) |
| Coverage map | Line | High | Medium | High (test suite execution) | Very Low | Yes (execution-based) |
| Call graph | Function | Medium | High | Medium | Very Low | No (incomplete for Python) |
| Name-based (NameRTS) | Symbol | Very High | High | Medium | Very Low | Yes (designed for Python) |

**RWX Strategy:** Combine all four approaches. Import graph and coverage map provide the foundation (both are safe and buildable). Call graph adds supplementary precision. Name-based propagation provides the most sophisticated Python-aware analysis.

---

## 4. sqlglot-Specific Considerations

sqlglot is a SQL parser/transpiler with the following characteristics relevant to RTS:

1. **Parser-heavy codebase:** The parser module (`sqlglot/parser.py`) is large and central. Changes here could affect many tests.
2. **Dialect system:** sqlglot supports many SQL dialects. Changes to dialect modules may have localized impact.
3. **Expression system:** The expressions module (`sqlglot/expressions.py`) defines the AST node types. Changes here are widely impactful.
4. **Optimizer:** The optimizer module (`sqlglot/optimizer/`) contains query transformation logic. Changes may affect specific optimization paths.
5. **Test structure:** Tests are likely organized by dialect, feature, and module.

**Implication:** The coverage map will likely show that parser and expressions modules are exercised by most tests. Changes to these core modules will require broader test selection. Changes to dialect-specific modules may allow more selective test selection.

---

## 5. Research Gaps for Python RTS

### Gap 1: Coverage Granularity Tradeoff
**Question:** Is line-level coverage significantly better than function-level coverage for Python test selection?
**Current Knowledge:** Line-level is more precise but produces larger maps. Function-level is more compact but may miss line-specific dependencies.
**Relevance:** HIGH — affects map size and recall
**Resolution:** Compare line-level vs function-level coverage recall on sample commits

### Gap 2: NameRTS Without Execution Traces
**Question:** How much does NameRTS safety degrade without its critical-function pruning (which requires prior test execution traces)?
**Current Knowledge:** NameRTS RQ3 ablation shows that disabling critical-function pruning reduces effectiveness. The exact degradation is paper-reported but not directly applicable to RWX's single-commit context.
**Relevance:** HIGH — determines whether NameRTS principles are usable in RWX
**Resolution:** Implement name-based dependency propagation without pruning and measure recall on sample commits

### Gap 3: Dynamic Feature Frequency in sqlglot
**Question:** How often do Python dynamic features (dynamic imports, decorators, monkey-patching) cause static analysis to miss failing tests in sqlglot specifically?
**Current Knowledge:** TSE 2021 identified this as a general challenge but did not quantify frequency per-project.
**Relevance:** HIGH — affects the miss rate of our static analysis approach
**Resolution:** Analyze sample commits for dynamic feature involvement; measure static analysis recall

### Gap 4: Optimal Layer Fusion
**Question:** What is the optimal way to combine import graph, coverage map, call graph, and name-based analysis for maximum recall with minimum over-selection?
**Current Knowledge:** Union of all layers maximizes recall but may over-select. No research has studied optimal fusion strategies for Python RTS.
**Relevance:** HIGH — directly affects RWX score
**Resolution:** Measure per-layer recall and overlap on sample commits; design fusion strategy based on empirical overlap
