# RWX Blast Radius — Graph Algorithms and Program Slicing Research

**Protocol:** P05 — Research Area E
**Date:** 2026-11-21

---

## 1. Graph Representations for Code Dependencies

### 1.1 File Dependency Graph

**Nodes:** Source files and test files
**Edges:** Import relationships (file A imports from file B)
**Direction:** Directed (A → B means A depends on B)
**Edge semantics:** If file B is modified, all files that transitively depend on B may be affected
**Construction:** Parse import statements from all Python files
**Reachability:** Reverse BFS/DFS from modified files to find all dependent tests
**Memory complexity:** O(F²) worst case, but typically sparse (O(F) edges for F files)
**Processing complexity:** O(F + E) for full graph traversal
**RWX Application:** Import graph layer — strong baseline for module-level dependencies

### 1.2 Import Graph (Module-Level)

**Nodes:** Python modules (e.g., `sqlglot.parser`, `sqlglot.expressions`)
**Edges:** Import relationships (module A imports module B)
**Direction:** Directed
**Edge semantics:** If module B is modified, all tests in modules that transitively import B may be affected
**Construction:** Parse `import` and `from ... import` statements from AST
**Reachability:** Reverse transitive closure from modified modules to test modules
**Memory complexity:** O(M²) worst case, typically O(M) for M modules
**Processing complexity:** O(M + E) for traversal
**RWX Application:** Core layer of the multi-layer fusion approach

### 1.3 Symbol-Definition Graph

**Nodes:** Code elements (classes, functions, global variables) identified by qualified name
**Edges:** Definition relationships (name → code elements with that name)
**Direction:** Many-to-many (one name can define multiple code elements; one code element has one name)
**Edge semantics:** Used in NameRTS to find all code elements that a name could resolve to
**Construction:** Parse all Python files, extract defined names and their qualified names
**Reachability:** Direct lookup (name → set of code elements)
**Memory complexity:** O(N × K) where N is names and K is average code elements per name
**Processing complexity:** O(1) lookup per name
**RWX Application:** NameRTS definition-edge layer

### 1.4 Symbol-Usage Graph

**Nodes:** Code elements
**Edges:** Usage relationships (code element → external names it references)
**Direction:** Directed (code element → names)
**Edge semantics:** Used in NameRTS to propagate dependencies from code elements to new names
**Construction:** Parse all Python files, extract non-local name references from each code element
**Reachability:** Follow usage edges to names, then definition edges to code elements (bipartite traversal)
**Memory complexity:** O(C × U) where C is code elements and U is average external names per element
**Processing complexity:** O(U) per code element traversed
**RWX Application:** NameRTS usage-edge layer

### 1.5 Bipartite Code-Element/Name Graph (NameRTS)

**Nodes:** Two disjoint sets — code element nodes and name nodes
**Edges:** Definition edges (name → code element) and usage edges (code element → name)
**Direction:** Directed across the bipartition
**Edge semantics:** Reachability from test's names to modified code elements determines test selection
**Construction:** Combine symbol-definition and symbol-usage graphs
**Reachability:** Alternating BFS/DFS across the bipartition until fixpoint
**Memory complexity:** O(N + C + E) where E is total edges
**Processing complexity:** O(E) per test reachability query
**RWX Application:** Core NameRTS algorithm for Python-specific test selection

### 1.6 Test-to-Code Coverage Graph

**Nodes:** Tests and source code lines (or functions)
**Edges:** Execution relationship (test T executed line L)
**Direction:** Bipartite (test → line)
**Edge semantics:** If line L is modified, all tests that executed L may be affected
**Construction:** Run tests with per-test coverage recording
**Reachability:** Direct lookup (line → set of tests)
**Memory complexity:** O(T × L) where T is tests and L is lines; sparse in practice
**Processing complexity:** O(1) lookup per changed line
**RWX Application:** Coverage map layer — most precise for executed code

### 1.7 Call Graph

**Nodes:** Functions/methods
**Edges:** Call relationships (function A calls function B)
**Direction:** Directed
**Edge semantics:** If function B is modified, all tests that transitively call B may be affected
**Construction:** Static AST analysis or dynamic tracing
**Reachability:** Reverse transitive closure from modified functions to test functions
**Memory complexity:** O(F²) worst case, typically O(F) for F functions
**Processing complexity:** O(F + E) for traversal
**RWX Application:** Supplementary layer — incomplete for Python but adds precision where available

### 1.8 Test/Fixture Relationship Graph

**Nodes:** Tests and fixtures
**Edges:** Fixture usage (test T uses fixture F)
**Direction:** Bipartite (test → fixture)
**Edge semantics:** If fixture F is modified, all tests using F may be affected
**Construction:** Parse conftest.py and test files for fixture definitions and usages
**Reachability:** Direct lookup (fixture → set of tests)
**Memory complexity:** O(T × F) where F is small (~10–50 fixtures)
**Processing complexity:** O(1) lookup
**RWX Application:** Supplementary layer for test infrastructure changes

---

## 2. Graph Algorithms for RWX

### 2.1 Transitive Closure / Reachability

**Problem:** Given a modified node, find all tests that transitively depend on it.
**Algorithms:**
- BFS/DFS from modified nodes, following edges in reverse direction
- Precomputed transitive closure (faster at runtime, larger memory)
- Incremental reachability (not needed for RWX's static graph)

**RWX Application:**
- Import graph: Reverse BFS from modified modules to test modules
- Call graph: Reverse BFS from modified functions to test functions
- NameRTS graph: Alternating BFS across bipartition from test names to modified code elements

**Complexity:**
- BFS/DFS per query: O(V + E) where V is nodes reachable from start
- Precomputed closure: O(V²) space, O(1) query time
- For RWX: Graphs are small enough that BFS per query is sufficient

### 2.2 Strongly Connected Components (SCC)

**Problem:** Identify groups of nodes that are mutually reachable.
**Algorithm:** Kosaraju's or Tarjan's algorithm — O(V + E)
**RWX Application:**
- SCCs in import graph indicate tightly coupled module clusters
- Changes to any module in an SCC may affect all tests in the SCC
- Can simplify graph by collapsing SCCs to single nodes

**Value for RWX:** Medium — helps understand module coupling but doesn't directly improve selection

### 2.3 Graph Pruning

**Problem:** Remove edges/nodes that don't contribute to meaningful dependencies.
**Techniques:**
- Remove standard library dependencies (not part of project)
- Remove test-to-test dependencies (tests don't affect other tests in RWX context)
- Remove edges to unmodified code (only need paths to modified elements)

**RWX Application:**
- Import graph: Exclude standard library and third-party package imports
- Call graph: Exclude built-in function calls
- NameRTS: Context-aware pruning (NameRTS strategy 2)

### 2.4 Bitset-Based Graph Representation

**Problem:** Efficient storage and traversal of dense reachability information.
**Technique:** Represent each node's reachable set as a bitset (one bit per test/node).
**Advantages:**
- O(1) set union/intersection via bitwise operations
- Compact storage for dense graphs
- Fast transitive closure computation

**RWX Application:**
- For small graphs (< 10,000 nodes), bitsets can speed up reachability queries
- Particularly useful for precomputing "module → tests" reachability

**Decision:** For RWX, simple dictionary-based adjacency lists are sufficient. The graphs are small enough that algorithmic optimization provides marginal benefit.

---

## 3. Program Slicing

### 3.1 Definition
Program slicing identifies all statements that could affect the value of a variable at a specific program point (backward slicing) or all statements affected by a specific statement (forward slicing).

### 3.2 Static Slicing
**Requirements:** Control-flow graph, data-flow analysis, pointer analysis
**Challenges for Python:**
- Dynamic typing makes data-flow analysis imprecise
- Dynamic features (eval, exec, dynamic imports) break static assumptions
- Control flow is implicit in many constructs (generators, context managers, decorators)

### 3.3 Dynamic Slicing
**Requirements:** Execution trace, runtime data dependencies
**Challenges:**
- Requires test execution for each slicing query
- Not feasible for build-time precomputation (would need traces for all possible changes)

### 3.4 RWX Applicability Assessment

| Aspect | Assessment |
|---|---|
| Precision gain over coverage map | LOW — coverage already captures executed dependencies |
| Build-time feasibility | LOW — requires complex whole-program analysis |
| Runtime feasibility | NONE — requires execution traces |
| Engineering cost | HIGH — implementing slicing for Python is complex |
| Evidence of benefit for RTS | LIMITED — no major Python RTS technique uses slicing |

**Decision:** Program slicing is NOT recommended for RWX. The engineering cost is high, the build-time budget is tight, and the precision gain over coverage + name-based propagation is marginal. The coverage map already captures the "which code did this test execute" relationship that slicing would provide.

---

## 4. Graph Construction for RWX

### Recommended Graph Construction Order

1. **Import Graph (Build Time, ~10s):**
   - Parse all .py files with ast
   - Extract import statements
   - Build module → imported_modules mapping
   - Compute reverse mapping: module → tests_that_import_it

2. **Coverage Graph (Build Time, ~5–10 min):**
   - Run test suite with per-test coverage
   - Process coverage database
   - Build line → tests mapping and test → lines mapping

3. **NameRTS Bipartite Graph (Build Time, ~20–30s):**
   - Parse all .py files with ast
   - Extract defined names and qualified names → definition edges
   - Extract external name references from each code element → usage edges
   - Build test → names mapping

4. **Call Graph (Build Time, ~20–30s, optional):**
   - Parse all .py files with ast
   - Extract Call nodes
   - Build function → called_functions mapping
   - Compute reverse reachability

5. **Fixture Graph (Build Time, ~5s, optional):**
   - Parse conftest.py and test files
   - Extract fixture definitions and usages
   - Build fixture → tests mapping

### Runtime Graph Usage

For each commit:
1. Parse patch → changed files, changed lines, changed functions
2. **Import layer:** changed_modules → reverse_import_reachability → tests
3. **Coverage layer:** changed_lines → coverage_map_lookup → tests
4. **NameRTS layer:** changed_code_elements → test_name_reachability → tests
5. **Call layer (optional):** changed_functions → reverse_call_reachability → tests
6. **Fixture layer (optional):** changed_fixtures → fixture_map_lookup → tests
7. **Union all layers:** selected_tests = union(all_layer_results)

---

## 5. Graph Size Estimates for sqlglot

| Graph Type | Estimated Nodes | Estimated Edges | JSON Size |
|---|---|---|---|
| Import graph | ~100 modules | ~200–400 imports | ~20–50 KB |
| Coverage map (line-level) | ~10,000–50,000 lines | ~100,000–500,000 line→test edges | ~2–10 MB |
| Coverage map (function-level) | ~500–1,000 functions | ~5,000–20,000 function→test edges | ~200–800 KB |
| NameRTS bipartite | ~2,000–5,000 code elements + ~1,000–3,000 names | ~10,000–50,000 edges | ~200–800 KB |
| Call graph | ~1,000–2,000 functions | ~2,000–10,000 call edges | ~100–400 KB |
| Fixture graph | ~20–50 fixtures | ~100–500 fixture→test edges | ~5–20 KB |

**Total estimated map size:** ~3–12 MB (line-level coverage) or ~0.5–2 MB (function-level coverage)

**Well within the 20 MB repository limit.**
