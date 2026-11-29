# Architecture B — AST Static Analysis

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. Overview

Uses Python AST parsing to extract symbols, definitions, references, inheritance, and call relationships. Propagates changes through a static dependency graph to find affected tests. Serves as a supplementary layer but is unsafe as a primary mechanism due to Python's dynamic features.

---

## 2. Algorithm Design

### A. AST Parsing and Symbol Extraction
**Input:** All Python source files in sqlglot
**Output:** Symbol table: `Dict[qualified_name, SymbolInfo]`
**Algorithm:**
1. For each Python file, parse AST using `ast.parse()`
2. Extract symbols:
   - Module-level functions: `module.function_name`
   - Class definitions: `module.ClassName`
   - Methods: `module.ClassName.method_name`
   - Global variables and constants
3. Record symbol location (file, line, column)

**Complexity:** O(total_source_lines) — linear in codebase size

### B. Reference Extraction
**Input:** AST of all files
**Output:** Reference graph: `Dict[symbol_name, Set[referencing_symbol]]`
**Algorithm:**
1. For each AST node that is a Name or Attribute load:
   - Record the referenced symbol
   - Record the containing function/class as the referrer
2. Handle `from X import Y` by recording Y as referencing X.Y
3. Handle inheritance (`class B(A)`) by recording B as referencing A

**Complexity:** O(total_ast_nodes) — linear in codebase size

### C. Call Relationship Extraction
**Input:** AST of all files
**Output:** Call graph: `Dict[caller, Set[callee]]`
**Algorithm:**
1. For each `ast.Call` node:
   - Extract the function being called (Name or Attribute)
   - Resolve to qualified name where possible
   - Record caller → callee relationship
2. Handle unresolved calls (dynamic dispatch, variable-held functions) as ambiguous

**Complexity:** O(total_ast_nodes)

### D. Decorator and Metaclass Analysis
**Input:** AST of all files
**Output:** Decorator dependencies: `Dict[decorator, Set[decorated_function]]`
**Algorithm:**
1. For each function/class definition with decorators:
   - Extract decorator names
   - Record decorator → decorated relationship
2. If decorator code changes, all decorated functions are affected

**Complexity:** O(number_of_decorated_items)

### E. Change Impact Propagation
**Input:** Changed symbols from patch, reference graph, call graph
**Output:** Set of affected symbols (including transitive dependencies)
**Algorithm:**
1. Identify directly changed symbols from patch
2. Initialize affected set with changed symbols
3. For each affected symbol, add all symbols that reference it (from reference graph)
4. For each affected symbol, add all callers (from call graph)
5. Repeat steps 3–4 until fixed point (transitive closure)
6. Filter affected symbols to test functions only

**Complexity:** O(reachable_symbols) — depends on graph density

### F. Test Identification
**Input:** Affected symbols, test file patterns
**Output:** Selected test numbers
**Algorithm:**
1. Map affected test functions to test numbers via `tests.json`
2. Return sorted test numbers

**Complexity:** O(affected_tests)

---

## 3. Python Constructs Creating Uncertainty

| Construct | Uncertainty | Handling |
|---|---|---|
| `eval()`, `exec()` | Arbitrary code execution | Mark as high-risk; add all tests in module |
| `getattr()`, `setattr()` | Dynamic attribute access | Conservative: assume any attribute access possible |
| `__import__()` | Dynamic imports | Add all tests importing the module |
| Decorators | Code transformation at definition time | If decorator changes, all decorated functions affected |
| Metaclasses | Class behavior modification | If metaclass changes, all derived classes affected |
| Monkey-patching | Runtime behavior modification | Cannot detect statically; rely on coverage fallback |
| `functools.singledispatch` | Dynamic dispatch | Cannot resolve statically; conservative fallback |
| Property getters/setters | Implicit call relationships | Detect via AST but may miss dynamic overrides |
| Class inheritance | Transitive method dependencies | Follow inheritance chain in reference graph |
| Import aliases (`import X as Y`) | Name resolution ambiguity | Track aliases during AST traversal |

---

## 4. Data Structures

### Symbol Table
```python
{
  "sqlglot.parser.parse": {
    "file": "sqlglot/parser.py",
    "line": 42,
    "type": "function",
    "class": None,
    "decorators": []
  },
  "sqlglot.expressions.Expression": {
    "file": "sqlglot/expressions.py",
    "line": 100,
    "type": "class",
    "bases": ["object"],
    "methods": ["__init__", "arg_types"]
  }
}
```

### Reference Graph
```python
{
  "sqlglot.parser.parse": {
    "referenced_by": [
      "tests.test_parser.TestParser.test_parse",
      "sqlglot.transpile.transpile"
    ]
  }
}
```

---

## 5. Correctness Assumptions

1. Static AST analysis captures all syntactic relationships
2. Import aliases are correctly tracked
3. Inheritance chains are fully resolved
4. Decorator and metaclass relationships are correctly identified
5. Dynamic features are handled conservatively via fallback

---

## 6. Failure Modes

| Failure | Cause | Impact | Mitigation |
|---|---|---|---|
| Missed test | Dynamic dispatch not in call graph | 300s penalty | Coverage fallback |
| Missed test | `eval()` / `exec()` dependency | 300s penalty | High-risk fallback |
| Missed test | Monkey-patching not detectable | 300s penalty | Coverage fallback |
| Over-selection | Conservative handling of dynamic features | Score inflation | Acceptable vs miss penalty |
| Build failure | AST parsing fails on unusual syntax | Cannot build maps | Fallback to simpler architecture |

---

## 7. Scoring Impact Analysis

**Strengths:**
- Symbol-level precision reduces over-selection vs file-level
- Captures inheritance and decorator relationships
- Relatively fast runtime once maps are built

**Weaknesses:**
- Static analysis is fundamentally incomplete for Python (49% call edge detection per PyCG)
- Significant miss risk from dynamic features
- Complex implementation with many edge cases
- Build-time AST parsing may be slow for large codebase

**Verdict:** Useful as Layer 2 or 3 in a hybrid architecture. Unsafe as primary mechanism.

---

## 8. Mermaid Data Flow

```mermaid
flowchart LR
    A[Python Source Files] --> B[AST Parse]
    B --> C[Symbol Extraction]
    B --> D[Reference Extraction]
    B --> E[Call Extraction]
    B --> F[Decorator Analysis]
    C --> G[Symbol Table]
    D --> H[Reference Graph]
    E --> I[Call Graph]
    F --> J[Decorator Map]
    K[patch.diff] --> L[Changed Symbols]
    G --> L
    L --> M[Impact Propagation]
    H --> M
    I --> M
    J --> M
    M --> N[Affected Tests]
    N --> O[Worker Scheduler]
```
