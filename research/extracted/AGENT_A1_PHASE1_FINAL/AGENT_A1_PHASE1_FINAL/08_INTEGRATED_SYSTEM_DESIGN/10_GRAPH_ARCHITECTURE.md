# Graph Architecture (Six Lightweight In-Memory Graphs)

We explicitly avoid NetworkX, igraph, Neo4j, or SQLite (`ARCHITECTURAL DECISION`) to preserve `< 150 ms` startup and `< 100 MB` RAM.

| Graph | Nodes | Edges & Direction | Edge Meaning | Construction | Traversal & Pruning |
| --- | --- | --- | --- | --- | --- |
| **1. File Graph** | `file_id` | `file_a -> file_b` (directed) | `file_b` imports/depends on `file_a` | Build-time AST | BFS with `visited` bitset (Tier 3) |
| **2. Module Graph** | `mod_id` | `mod_a -> mod_b` (directed) | Module `b` imports `a` (incl. `__init__.py` re-exports) | Build-time AST | `Visible[t]` visibility check |
| **3. Symbol Graph** | `sym_id` | `sym_a -> sym_b` (directed) | Class/method/function containment & subclassing | Build-time AST | `O(1)` parent/child lookup |
| **4. Name Graph (NameRTS)** | `CodeElement` & `Name` | `CodeElement <-> Name` (bipartite) | Bytecode `co_names` (`dis.hasname`) usage/definition | Build-time `.pyc` | Prune `deg > 500` & `non-attr`/`sure-attr` |
| **5. Coverage Graph** | `(file_id, line)` & `test_id` | `line -> test_bitset` (bipartite) | Line executed during test body (vs collection) | Build-time `pytest` | `O(1)` bitwise OR across hunk lines |
| **6. Fixture Graph** | `fixture_sym` & `test_id` | `fixture -> test_bitset` (bipartite) | `conftest.py` / `autouse` / `setUp` binding | Build-time `pytest` | `O(1)` bitwise OR on fixture edit |

- **Cycle Handling:** Every graph traversal maintains a `visited: int` bitmask (`visited & (1 << node)`), guaranteeing `O(V + E)` termination even on circular Python imports.
- **Incremental Patch Handling:** At runtime, Layer B does **not** rebuild global graphs; it maps diff hunks onto the pinned `eb11aec` graphs and escalates to Tier 3/4 when new/renamed symbols introduce unindexed edges (`HYPOTHESIS` to verify in Phase 2).
