# Graph Algorithms and Program Slicing

## 1. Candidate graph schema

A candidate hybrid graph can include the following node types:

- `File`: source/test file.
- `Module`: importable module/package.
- `Class`: class definition.
- `Function`: function or method definition.
- `SharedVariable`: module/global/class-shared state where modeled.
- `Name`: identifier spelling / binding abstraction.
- `Test`: numbered RWX test ID.
- `Fixture`: pytest fixture or setup dependency.

Candidate directed edges:

- `DEFINES`: code element → name.
- `USES`: code element → name.
- `IMPORTS`: module → module.
- `CONTAINS`: file/module/class → contained element.
- `COVERS`: test → source element/file/line.
- `USES_FIXTURE`: test → fixture.
- `DEPENDS_ON`: element → prerequisite element.
- `OVERRIDES`: subclass method → base method (when resolved).

These are candidate representations; exact nodes and edges depend on what the pinned repository and test metadata actually expose.

## 2. Direction conventions

Store the direction explicitly. For impact propagation, reverse indexes may be needed: a changed element may reach tests through reverse dependency edges, while a test's observed name set may be queried by name. Avoid storing duplicate semantic edges in both directions unless it simplifies and measurably speeds queries.

## 3. Core algorithms

- BFS/DFS: compute transitive reachability from changed code elements or names; O(V+E) for a traversed subgraph.
- Reverse adjacency: find dependent tests without scanning all edges.
- Strongly connected components: collapse cyclic import/dependency regions when that simplifies condensation DAG traversal. SCC is not required for every selector.
- Bitsets: represent test coverage/impacts compactly; union operations can be faster than repeated per-test traversal for a fixed baseline.
- Incremental update: recalculate only affected source elements/edges at build time if the permitted workflow and patch model warrant it.
- Program slicing: select statements/elements that may affect a criterion, based on data/control dependence. Useful conceptually, but a full Python slicer may be too costly and incomplete.

## 4. Graph vs simpler structures

A graph library is not automatically necessary. For a repository within a small runtime envelope, adjacency lists, dictionaries and integer bitsets may outperform general-purpose graph objects in memory and startup time. Phase 2 must compare representations empirically.

Potential compact structures:
- Integer IDs for nodes and test IDs.
- CSR-like arrays for static adjacency if large.
- Python `dict[int, int]` or `list[list[int]]` for simpler structures.
- Integer bitsets/byte arrays for test sets.
- Flat serialized tables loaded once at startup.

The 20 MB repository limit and 4 GB runtime RAM are not permission to overengineer. Keep generated maps compact and deterministic.

## 5. Program slicing cautions

Static backward/forward slicing can expose data/control dependencies but depends on sound resolution of aliases, globals, dispatch, callbacks and dynamic operations. Any slice that excludes a true dependency can lead to a missed test. A slice is a candidate source of edges; it is not self-authenticating evidence of irrelevance.

## 6. Phase 2 validation

Compare file graph, import graph, NameRTS-style graph, coverage graph and hybrid union on the same permitted samples. Record graph build time, node/edge count, artifact bytes, traversal time, selected tests and missed failures. Use ablation to establish which edge families add useful selectivity without introducing misses.
