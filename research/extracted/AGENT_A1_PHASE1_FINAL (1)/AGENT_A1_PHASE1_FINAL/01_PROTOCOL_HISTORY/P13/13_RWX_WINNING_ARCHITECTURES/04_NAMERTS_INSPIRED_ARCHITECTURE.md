# Architecture C — NameRTS-Inspired Dependency Graph

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS
**Research Basis:** NameRTS (Wang, Pradel, Liu, arXiv:2605.25356) — 99.6% safety, 69.90% test-file skipping on 500 commits/10 Python projects

---

## 1. Overview

The NameRTS-inspired architecture builds a bipartite graph of code elements and names, using definition and usage edges to propagate dependencies. Context-aware pruning reduces false matches. This is the strongest individual-layer architecture because it was specifically designed to handle Python's dynamic typing without requiring call-graph construction.

---

## 2. Core Concept: Bipartite Name Graph

### Nodes

| Node Type | Description | Example |
|---|---|---|
| Code Element | A definable Python entity | Function, class, method, global variable |
| Name | An identifier used in Python code | `parse`, `Expression`, `sqlglot`, `test_parser` |

### Edges

| Edge Type | Direction | Description |
|---|---|---|
| DEFINES | Code Element → Name | The code element defines this name |
| USES | Code Element → Name | The code element uses (references) this name |

### Graph Structure
```
Code Element A --DEFINES--> Name "parse"
Code Element B --USES--> Name "parse"
Code Element C --DEFINES--> Name "Expression"
Code Element D --USES--> Name "Expression"
```

If Name "parse" is modified (in Code Element A), all code elements that USE "parse" (B, and transitively any elements that use names defined by B) are affected.

---

## 3. Algorithm Design

### A. Code Element Extraction
**Input:** All Python source files in sqlglot
**Output:** Set of code elements with metadata
**Algorithm:**
1. Parse each Python file using `ast.parse()`
2. Extract code elements:
   - Module-level functions: qualified name `module.function_name`
   - Classes: qualified name `module.ClassName`
   - Methods: qualified name `module.ClassName.method_name`
   - Module-level variables and constants
3. Record location (file, line, class context, module context)

**Complexity:** O(total_source_lines)

### B. Name Extraction
**Input:** AST of all source files
**Output:** Set of all names used or defined in the codebase
**Algorithm:**
1. For each code element, extract defined names:
   - Function name (local definition)
   - Class name
   - Method name
   - Assigned variable names
2. For each code element, extract used names:
   - `ast.Name` nodes (load context)
   - `ast.Attribute` nodes (attribute access)
   - Imported names (`from X import Y`, `import X`)
3. Normalize names (handle aliases, relative imports)

**Complexity:** O(total_ast_nodes)

### C. Bipartite Graph Construction
**Input:** Code elements, names, definition relationships, usage relationships
**Output:** Bipartite graph G = (CE ∪ N, E_def ∪ E_use)
**Algorithm:**
1. Create nodes for all code elements (CE) and all names (N)
2. For each code element ce and name n where ce defines n: add edge (ce, n) with type DEFINES
3. For each code element ce and name n where ce uses n: add edge (ce, n) with type USES

**Complexity:** O(|CE| × avg_names_per_ce)

### D. Dependency Propagation
**Input:** Changed code elements (from patch), bipartite graph G
**Output:** Set of affected code elements
**Algorithm:**
1. Initialize affected set A with directly changed code elements
2. For each changed code element ce:
   a. Find all names n that ce DEFINES: `defined_names = {n | (ce, n) ∈ E_def}`
   b. For each defined name n, find all code elements ce' that USE n: `users = {ce' | (ce', n) ∈ E_use}`
   c. Add users to affected set A
3. Repeat step 2 for newly added code elements (transitive closure) until fixed point

**Complexity:** O(reachable_edges) — depends on graph density

### E. Context-Aware Pruning
**Input:** Candidate affected code elements, patch context
**Output:** Pruned set of affected code elements
**Algorithm:**
1. For each candidate code element ce:
   a. Get ce's defining module and class context
   b. For each name n that caused ce to be included:
      - Check if n's defining context matches ce's usage context
      - If context mismatch (e.g., name defined in different module, not imported): flag as potential false positive
2. Apply pruning rules:
   - If name is defined in same module as usage: keep
   - If name is explicitly imported: keep
   - If name is a built-in or standard library: discard
   - If name is too common ("parse", "run", "test") and no import relationship: flag for review

**Complexity:** O(|candidates| × avg_names)

### F. Test Selection
**Input:** Affected code elements, test-to-function mapping
**Output:** Selected test numbers
**Algorithm:**
1. Map affected code elements to test functions that call them (from baseline execution traces or coverage proxy)
2. Map test functions to test numbers via `tests.json`
3. Return sorted test numbers

**Complexity:** O(|affected_tests|)

---

## 4. RWX Adaptation from Original NameRTS

### What We Can Reproduce
- Bipartite graph of code elements and names
- DEFINES and USES edge extraction from AST
- Dependency propagation via name reachability
- Context-aware pruning using defining file/class

### What We Cannot Fully Reproduce
- **Critical-function pruning:** Requires multi-revision execution traces. RWX has only the pinned commit. We use baseline test suite execution as a proxy (tests that executed a function in the baseline are likely to call it).
- **Multi-revision graph updates:** NameRTS updates the graph incrementally across commits. RWX has only one commit. We build the full graph at build time.
- **Historical test failure data:** NameRTS may use historical failure patterns. RWX rules prohibit patch-specific lookup tables.

### Adaptation Strategy
1. Build full bipartite graph at Docker build time from AST parsing
2. Record baseline function call traces during test suite execution (proxy for critical functions)
3. Use coverage data as additional proxy for function-to-test relationships
4. Apply context-aware pruning without multi-revision refinement
5. Combine with import graph and coverage map for safety (defense in depth)

---

## 5. Data Structures

### name_rts_graph.json
```json
{
  "code_elements": {
    "sqlglot.parser.parse": {
      "file": "sqlglot/parser.py",
      "line": 42,
      "type": "function",
      "class": null,
      "defines": ["parse"],
      "uses": ["Expression", "tokenizer", "logger"]
    }
  },
  "names": {
    "parse": {
      "defined_by": ["sqlglot.parser.parse"],
      "used_by": [
        "tests.test_parser.TestParser.test_parse",
        "sqlglot.transpile.transpile"
      ]
    }
  }
}
```

---

## 6. Correctness Assumptions

1. AST parsing captures all syntactic name definitions and usages
2. Name normalization correctly handles imports, aliases, and qualified names
3. Context-aware pruning does not remove true dependencies
4. Baseline execution traces are a reasonable proxy for critical functions
5. Transitive propagation converges (graph has no infinite loops — true for finite graphs)

---

## 7. Failure Modes

| Failure | Cause | Impact | Mitigation |
|---|---|---|---|
| False negative | Context-aware pruning too aggressive | 300s penalty | Conservative pruning thresholds; combine with coverage |
| False positive | Common names ("parse", "run") cause large cascades | Score inflation | Pruning + coverage filtering |
| Build failure | AST parsing fails on unusual syntax | Cannot build graph | Fallback to import+coverage only |
| Large graph | Dense name usage creates huge transitive closure | Slow runtime | Limit propagation depth; use coverage as filter |

---

## 8. Scoring Impact Analysis

**Strengths:**
- Highest safety of any single-layer approach (99.6% benchmarked)
- Handles Python dynamic features conservatively
- No call-graph incompleteness issues
- Fine-grained symbol-level precision

**Weaknesses:**
- Pruning degraded without multi-revision traces
- Common names can cause large dependency cascades
- Graph construction and propagation add build/runtime overhead
- Requires careful implementation to avoid false negatives from pruning

**Verdict:** Strongest individual-layer architecture. Essential component of the preferred hybrid D+E+F approach.

---

## 9. Mermaid Data Flow

```mermaid
flowchart LR
    A[Python Source Files] --> B[AST Parse]
    B --> C[Extract Code Elements]
    B --> D[Extract Names]
    C --> E[DEFINES Edges]
    D --> E
    C --> F[USES Edges]
    D --> F
    E --> G[Bipartite Graph]
    F --> G
    H[patch.diff] --> I[Changed Code Elements]
    G --> I
    I --> J[Dependency Propagation]
    G --> J
    J --> K[Context-Aware Pruning]
    K --> L[Affected Tests]
    L --> M[Worker Scheduler]
```
