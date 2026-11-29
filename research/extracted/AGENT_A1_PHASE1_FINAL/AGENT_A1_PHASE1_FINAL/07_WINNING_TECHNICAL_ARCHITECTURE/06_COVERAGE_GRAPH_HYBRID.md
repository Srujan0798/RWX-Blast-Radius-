# Architecture Family D — Coverage & Graph Hybrids

- **Hybrid 1 (Safety-First):** Test-body `coverage.py` (`dynamic_context`) + transitive import/fixture fallback on `__init__.py` / `conftest.py` / unexecuted lines.
- **Hybrid 2 (Selectivity + Safety):** Intersects import visibility with `(Test-Body Coverage UNION NameRTS Symbol Reachability)` and applies Tier 3/4 uncertainty expansion.
- **Key Insight:** Separating **import-time coverage** from **test-body coverage** prevents `sqlglot/__init__.py` from polluting every test's coverage footprint.
