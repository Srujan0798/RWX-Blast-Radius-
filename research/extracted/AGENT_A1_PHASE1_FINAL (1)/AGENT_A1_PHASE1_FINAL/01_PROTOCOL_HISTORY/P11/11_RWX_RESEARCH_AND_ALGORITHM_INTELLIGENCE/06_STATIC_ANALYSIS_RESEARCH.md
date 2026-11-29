# RWX Blast Radius — Static Analysis Research

**Protocol:** P05 — Research Area D
**Date:** 2026-11-21

---

## 1. Python AST-Based Analysis

Python's `ast` module provides a standard, robust way to parse Python source code into an abstract syntax tree. This is the foundation of all static analysis for Python RTS.

### AST Node Types Relevant to RTS

| Node Type | Information Extracted | RWX Application |
|---|---|---|
| `Import` / `ImportFrom` | Module imports | Import graph construction |
| `FunctionDef` / `AsyncFunctionDef` | Function name, arguments, decorators | Call graph nodes, name extraction |
| `ClassDef` | Class name, bases, methods | Class hierarchy, method resolution |
| `Call` | Called function/attribute | Call graph edges |
| `Attribute` | Attribute access (obj.attr) | Name usage extraction |
| `Name` / `NameConstant` | Variable references | Name usage extraction |
| `Global` / `Nonlocal` | Global/nonlocal declarations | Global variable dependency |
| `Assign` / `AugAssign` | Variable assignments | Definition tracking |

### Limitations of AST Analysis for Python

1. **Dynamic dispatch:** `obj.method()` cannot be statically resolved to a specific function without type information
2. **Dynamic imports:** `__import__(name)`, `importlib.import_module(name)` resolve modules at runtime
3. **Decorators:** Function transformation happens at definition time; the AST shows the decorator but not the transformed function
4. **Metaprogramming:** `type()`, `exec()`, `eval()` create/modify code at runtime
5. **Conditional imports:** `if condition: import X` — the AST shows both branches but not which executes
6. **Star imports:** `from module import *` — the AST doesn't show which names are imported

**Implication for RWX:** AST-based static analysis is incomplete for Python. It must be supplemented with dynamic analysis (coverage) for safety-critical applications.

---

## 2. Call Graph Construction for Python

### PyCG (Salis et al., ICSE 2021)
**Paper:** "PyCG: Practical Call Graph Generation in Python" <source-chip title="arXiv" url="https://arxiv.org/abs/2103.00587" />
**Repository:** https://github.com/vitsalis/PyCG

**Approach:** PyCG performs a static analysis that tracks the flow of values through a Python program to resolve call targets. It builds an assignment graph and uses it to resolve call expressions to their possible targets.

**Limitations (from NameRTS paper):**
- Fails on 11 of 50 real-world projects (timeouts, memory exhaustion, crashes)
- Detects only 49% of call edges observed by DynaPyt at runtime
- Does not support `eval`, `exec`, dynamic code generation
- Cannot resolve attribute calls dependent on built-in types (e.g., `list.append()`)

**RWX Application:** PyCG's limitations confirm that call graphs should be a supplementary layer, not the primary selection mechanism. However, the call edges that ARE detected can improve precision for function-level dependencies.

---

## 3. Name-Based Dependency Propagation (NameRTS)

NameRTS uses a fundamentally different static analysis approach that avoids call-graph construction entirely:

### Name Extraction from AST
For each code element (function, class, module), NameRTS extracts:
1. **Defined names:** Names defined within the code element (functions, classes, variables)
2. **External names used:** Names referenced but not defined locally (non-local variables, imported names, attribute accesses)

### Bipartite Graph Construction
- **Definition edges:** name → code_elements_with_that_name
- **Usage edges:** code_element → external_names_it_uses

### Why This Works for Python
- No type inference needed — any name could resolve to any code element with that name
- Handles dynamic dispatch conservatively — `obj.method()` is treated as potentially calling ANY `method`
- Handles eager importing — the test's names include all transitively available names
- Complete but imprecise — never misses a dependency but may include false positives

---

## 4. Static Analysis Granularity Comparison

| Granularity | Information | Completeness | Precision | RWX Value |
|---|---|---|---|---|
| File-level | Which files import which files | High | Low | Strong baseline; handles eager importing |
| Module-level | Which modules depend on which modules | High | Low | Similar to file-level for Python |
| Class-level | Which classes reference which classes | Medium | Medium | Useful for object-oriented code |
| Function-level | Which functions call which functions | Low | High | Supplementary; incomplete for Python |
| Name-level | Which names reference which definitions | High | Medium | NameRTS approach; conservative but complete |
| Line-level | Which lines are executed by which tests | High (for executed code) | High | Coverage map; most precise for executed code |

**RWX Strategy:** Combine all granularities. File-level (import graph) for broad safety. Line-level (coverage map) for precise execution-based selection. Name-level (NameRTS) for symbol-level dependencies. Function-level (call graph) for supplementary precision where available.

---

## 5. Program Slicing for Python

Program slicing identifies all statements that could affect the value of a variable at a specific program point. While theoretically powerful for change impact analysis, program slicing for Python faces significant challenges:

1. **Dynamic features:** Slicing requires control-flow and data-flow analysis, which is incomplete for Python's dynamic features
2. **Complexity:** Whole-program slicing is computationally expensive (often O(n³) where n is program size)
3. **Build-time budget:** The 10-minute build limit makes whole-program slicing impractical for a project the size of sqlglot
4. **Limited evidence:** No major Python RTS technique uses program slicing as its primary mechanism

**RWX Decision:** Program slicing is not recommended for RWX. The engineering cost is high, the build-time budget is tight, and the evidence for its effectiveness in Python RTS is limited. The coverage map + name-based propagation combination provides similar precision with lower cost.

---

## 6. Static Analysis Tools Inventory

| Tool | Purpose | License | RWX Relevance |
|---|---|---|---|
| Python `ast` module | AST parsing | Standard library | ESSENTIAL — core of all static analysis |
| `inspect` module | Runtime introspection | Standard library | LOW — not usable at build time for RTS |
| `modulefinder` | Module dependency tracking | Standard library | LOW — superseded by custom AST parsing |
| PyCG | Call graph generation | Unknown | REFERENCE — informs call graph limitations |
| NameRTS parser | Name extraction from AST | Apache 2.0 | REFERENCE — informs name-based approach |
| pytest-diff-selector | AST-based test selection | Unknown | REFERENCE — simple call-graph approach |
| pytest-impacted | Import-based test selection | Unknown | REFERENCE — import graph approach |

**RWX Decision:** Use only Python standard library (`ast`, `re`, `json`, `pathlib`). All static analysis is implemented from scratch based on research understanding, not by importing research tools.
