# 10 — Graph Architecture
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Decision [AD D-52/D-53]:** no graph framework (no NetworkX, Graphify or database) in the product. Every graph is either a reverse index from a code location to a test bitset, or an adjacency list keyed by small integer ids. All graphs are built offline (Layer A) and are read-only at runtime. "Incremental operations" are not needed: every patch is against the same pinned commit (SCORING.md; D-47) [VF]. The only runtime "update" is the in-memory application of one patch, which never mutates a graph.

## 1. Graph inventory
| Graph | Nodes | Edges (direction → meaning) | Built from | Runtime traversal | Used by |
| --- | --- | --- | --- | --- | --- |
| **G-COV coverage** | spans (function-body) and test indexes | span → tests: "test executed a body line of the span at baseline" (stored as span → bitset id) | coverage.py 7.17.4 per-test contexts (dynamic_context = test_function), subprocess + multiprocessing aware (S-191) | none (direct lookup + OR) | R1, R2 readers, R5, L1/L2 |
| **G-FILE file users** | source files, tests | file → tests: OR of G-COV over the file's spans | derived from G-COV at build | lookup | L1 widening |
| **G-PKG package users** | package prefixes (`sqlglot/dialects/`, …), tests | prefix → tests | derived | lookup | L2 widening |
| **G-SPAN symbol tree** | module / class / def spans | parent → child: lexical nesting | `ast` on the pinned tree | binary search by line → innermost span | M3 region mapping |
| **G-NAME name readers** | names (strings), spans | name → spans whose bytecode reads it (`LOAD_ATTR`/`LOAD_GLOBAL`/`LOAD_NAME`/`LOAD_METHOD`/`IMPORT_FROM`, and string constants passed to `getattr`/`hasattr`) | `compile` + `dis` of every code object | lookup, 1 hop | R1b, R2, R5 |
| **G-DEF definition dependencies** | def nodes = (module, class-or-"", name) for module- and class-level bindings | A → B: "B's defining expression reads A" (incl. `{**Base.X, …}`, `Base.X | {...}`) and (C, n) → (Sub, n) for inherited-not-overridden class attributes | `ast` of class/module bodies + class hierarchy | bounded BFS | R2 |
| **G-CLS class hierarchy** | classes | base → subclass | `ast` bases resolved by import aliases; unresolved bases recorded as `?name` | BFS to all subclasses | R2 (users), R5 (MRO bases) |
| **G-IMP static imports** | modules (incl. `tests.*`) | importer → imported (forward); stored reversed as well | `ast` import statements | 1-hop reverse lookup; reverse BFS inside `tests/` only | R4c, R6 |
| **G-FIX fixture relations** | files and directories under the repo; tests | path → tests that opened it; dir → tests that listed it | `sys.addaudithook` on `open`, `os.listdir`, `os.scandir` (S-184), per test, loader reads excluded (UE-15) | lookup | R3, T1 condition 4 |
| **G-TEST test structure** | test ids, test classes, test files, conftest dirs | class → subclass (across test files); file → tests; conftest dir → tests | `ast` of `tests/` | lookup | R4 |

The import graph is **not** used for transitive test selection. P05 found that static imports miss 38/60 files reached at run time, because of lazy dialect loading (11/…; S-185 `dialects/__init__.py:120–126`) [VF from P05]. A static import closure is therefore incomplete as a safety argument and, from `sqlglot/__init__`, also nearly the whole package. G-IMP is used only for test-side helpers (R4c) and for the eager/lazy decision in R6.

## 2. Construction (Layer A, deterministic)
Each builder:
1. reads the pinned tree;
2. sorts every key;
3. assigns integer ids in sorted order;
4. serialises with sorted keys and fixed separators.

Rebuilding twice must be byte-identical (K06/K09 acceptance). The coverage run is the one non-deterministic input (once-lines, ordering), so it is run twice: the normal order and a shuffled order (X-07, N-5). Disagreements are recorded as `order_dependent` flags rather than resolved silently.

## 3. Traversal rules
| Traversal | Algorithm | Bound | Cycle handling |
| --- | --- | --- | --- |
| line → span | bisect on sorted span starts per file, then walk to the innermost | O(log s + depth) | tree, no cycles |
| span → tests | dict lookup → bitset id → int | O(1) | — |
| name → readers → tests | dict lookup → OR over reader spans | O(readers); hub names (> `hub_reader_spans`) short-circuit to `users(C)` | — |
| def-graph BFS (R2) | FIFO queue + `visited` set over def-node ids, in sorted id order | `max_def_nodes` (default 2,000) → on overflow emit `WidenRequest(L1)` | `visited` set; cycles are normal (mutually referencing class tables) and terminate |
| subclass BFS | FIFO + `visited` | number of classes (bounded by the tree) | `visited` |
| test helper reverse BFS (R4c) | FIFO + `visited` over `tests.*` modules | modules in `tests/` | `visited` |

## 4. Pruning (what keeps sets small without losing safety)
1. **Function-level, not file-level, evidence (R1).** At the measured shape, 38,220 covered lines collapse to 6,958 distinct line bitsets and 2,414 distinct function-level bitsets (E-P8-1). Function granularity therefore costs little storage, and it is more precise than file granularity. That precision is the only lever on max worker load beyond scheduling. (P05 measured that a random covered line selects 2.89% of tests.)
2. **Readers ∩ executed (R2).** A changed class table affects only tests that executed code reading it, not every user of the module. The exception is import-time readers (metaclass construction), which widen to `users(C)`.
3. **Hub cut-off.** A name read by very many spans (`this`, `args`, `name`, …) gives no precision, so the rule falls back to `users(C)`. The threshold `hub_reader_spans` is a cost/precision parameter (UE-03). It cannot cause misses, because `users(C)` ⊇ the readers' tests restricted to C.
4. **Heavy-test fine evidence (N-2, optional K20).** The top tests (`test_max_nodes` 28.817 s, `test_execute_tpcds` 21.454 s on the sample `tests.json`) dominate the max worker load. Arc-level or argument-level evidence for them is a cost refinement, adopted only if X-03 shows 0 new misses [HY].

"Context-aware pruning" beyond these four items (for example "dialect changes only affect that dialect's tests" without coverage evidence) is **REJECTED** [RJ]. It is a heuristic keyed by a kind of edit, and it is close to the prohibited "table from a kind of edit" (S-174) [VF quote].

## 5. Memory and size (measured where possible)
| Graph | Measured / planned size | Basis |
| --- | --- | --- |
| G-COV (line level) | 1,718,234 B raw binary; 221,463 B zlib-9 | E-P8-1 (sandbox, P05 coverage DB, 1,614 of 1,616 contexts matched to tests.json ids) |
| G-COV (function level) | 2,414 unique bitsets × 203 B ≈ 0.49 MB raw before compression | E-P8-1 |
| G-COV as naive JSON | 12,127,959 B raw; 487,353 B zlib | E-P8-1. This is why JSON lists are not used. |
| G-NAME, G-DEF, G-CLS, G-IMP, G-SPAN | P05 measured the name graph at 1.87 MB built in 2.66 s (11/…); planned ≤ 1 MB compressed | measurement plan K06 |
| G-FIX | planned ≤ 0.3 MB | measurement plan K08 |
| decoded runtime memory | tens of MB (Python ints and dicts); ASTs of the largest touched file pair are transient | measurement plan X-10 (peak RSS) |
