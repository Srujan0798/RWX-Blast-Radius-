# P10 — Graph Engineering Failure Analysis

A combined graph is not automatically safer. Unless every edge has typed direction, provenance, scope and reliability, one bad relationship can propagate transitively.

| Failure | Consequence | Correction |
|---|---|---|
| Wrong edge direction | Traversal selects wrong side | Specify edge semantics; golden query tests |
| Missing node | Relevant path disappears silently | Track unresolved node; widen |
| Alias collision | Bindings collapse to one node | Fully qualified scope identity; multi-owner edges |
| Re-export chain | Intermediate package omitted | Preserve import chain |
| Cycles | Recursion loops or truncates traversal | Visited set/SCC handling; cycle widens |
| Shared fixture | Broad test-state relation omitted | Fixture→test many-to-many index |
| Stale map | Base and map disagree | Source SHA/hash validation |
| Common-name explosion | Unrelated elements connect | Avoid global bare-name nodes; scope/visibility |
| Over-pruning | Essential edge removed | Disable pruning until held-out safety gate |
| Initialization overhead | CPU exceeds savings | Compact indices; measure load/query separately |
| Transitive closure | Memory/time blow-up | On-demand bounded traversal; no full closure |

## First-candidate representation

Use separate provenance-preserving indexes, not a monolithic graph:

1. `test_by_covered_path_or_element` — coverage relation;
2. `test_by_imported_module` / `module_imports` — import relation;
3. `test_by_fixture` / `fixture_uses` — fixture relation;
4. `test_id_by_exact_test_path` — exact test inventory;
5. `changed_path_to_candidate_tests` — transient query result only.

Each map records pinned commit, generator/version, source evidence and content hash. Union lookup results. A later typed graph must preserve these edge types.

## Complexity

Build is approximately `O(V+E)` plus parsing/instrumentation; bounded traversal is `O(V_r+E_r)`; inverted-index lookups are proportional to returned postings. Constants, memory and speed are unknown until Phase 2.
