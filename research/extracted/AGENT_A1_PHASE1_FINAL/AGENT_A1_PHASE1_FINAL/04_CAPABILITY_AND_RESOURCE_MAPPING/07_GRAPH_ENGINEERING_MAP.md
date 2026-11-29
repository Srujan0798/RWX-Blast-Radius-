# Graph Engineering Map for RWX

| Graph | Nodes | Edges (Directed) | Weights / Metadata | Construction | Expected Benefit |
| --- | --- | --- | --- | --- | --- |
| **1. Module Import Graph** | Python `.py` files | `importer -> imported` (incl. `__init__.py`) | Static AST import | Build-time AST scan on `eb11aec` | Eliminates unreachable test files safely |
| **2. Coverage Bipartite Graph** | Tests & source lines/funcs | `test_id -> covered_symbol` | Binary / hit count | Build-time `coverage.py` per test | Exact dynamic baseline reachability |
| **3. Fixture / Conftest Graph** | `conftest.py` fixtures & tests | `fixture -> dependent_test_id` | Static pytest AST | Build-time fixture scan | Prevents silent fixture-edit misses |
| **4. NameRTS Symbol Index** | Qualified names & tests | `symbol_name -> test_ids` | `non-attr` / `sure-attr` / `amb-attr` | Build-time bytecode/AST + critical probes | Cuts intra-file false positives |
| **5. Agent Task DAG** | Phase 2 tasks | `upstream_task -> downstream` | Status & acceptance gate | `TASK_GRAPH.md` | Zero merge collisions |
