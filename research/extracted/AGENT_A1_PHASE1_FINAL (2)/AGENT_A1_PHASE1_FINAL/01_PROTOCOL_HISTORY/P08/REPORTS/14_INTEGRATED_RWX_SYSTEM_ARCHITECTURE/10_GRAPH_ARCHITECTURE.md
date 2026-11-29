# P08 — Graph Architecture

## Core graph/indexes

### 1. Import dependency graph
- Nodes: normalized module paths/module IDs.
- Stored edge: `importer → imported_module`.
- For a changed module, traverse reverse edges to importers.
- Complexity: O(V+E) in the visited reverse closure.

### 2. Coverage bipartite graph
- Left nodes: source files.
- Right nodes: test files.
- Edge: baseline test execution covered source file.
- Query changed source → adjacent test files.
- This is a permitted positive relationship map, not a semantic proof of dependency.

### 3. Fixture dependency graph
- Nodes: fixture/provider paths and test files.
- Edge: test consumes fixture/provider.
- Query changed fixture/config → consumers.
- Dynamic fixture selection/autouse behavior may require broad fallback.

## Optional, permission-gated structures

### 4. AST element interval index
- Elements: module/class/function records with path, qualified name, kind and old baseline line interval.
- Query: patch old-line span → enclosing baseline elements.
- First implement as interval index, not full graph.
- Static AST/symbol metadata is not expressly named alongside the permitted maps; clarify before shipping.

### 5. Name/code-element bipartite graph
- Nodes: code elements and normalized names.
- Edges: code element defines name; name is used by code element.
- Propagation: changed element → defined names → elements using names → candidate tests via approved test/source relationship.
- Risks: common-name explosion, lexical shadowing, dynamic attributes, incomplete resolution.
- Context-aware pruning is disabled until separately validated.

## Traversal and representation

Use adjacency lists or reverse indexes with integer node IDs; BFS/DFS with `deque` and visited set/bitset. SCC computation is not needed for conservative reachability; visited set prevents cycle loops. Avoid graph databases. Sort reverse postings for deterministic traversal.

## Direction semantics

- Import graph: `A imports B` means A→B; change in B traverses reverse B→A.
- Coverage: source/test association, not causal proof.
- Fixture: provider→consumer test file.
- Name graph: code element --defines→ name; name --used_by→ code element.

## Incremental processing

Repository baseline is fixed. Precompute indexes at build time; runtime diff processing is per commit. Reuse immutable indexes; do not mutate graph per patch or retain patch-specific outcomes.

## Expansion controls

Prefer module/path-scoped reverse closure. Common name nodes can explode; if safe context pruning is not proven, widen to package/all tests. Any traversal cap that would silently drop reachable nodes is forbidden; if traversal aborts, trigger broad fallback.
