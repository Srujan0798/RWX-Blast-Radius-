# 10 — GRAPH ARCHITECTURE

P08 FILE 10 | AGENT A1 | 2026-11-21 | Protocol §3 Module 4: graph structures, nodes/edges/directions/
meanings/construction/traversal/pruning/incremental operations. Verdict (reaffirmed): **no graph
framework** — six small index structures with one traversal each (P06 D-033; 08_ DS-3..DS-9).

## 1. Graph register

| Graph | Nodes | Edges | Direction | Edge meaning | Built at | Traversed at |
| --- | --- | --- | --- | --- | --- | --- |
| File graph (A1) | source/test files | file → tests | file → test | "a recorded run of this test covered this file" | B4 | runtime L1 lookup (O(1), no walk) |
| Module graph (A3) | modules | module → module | importer → imported | "imports (static; conditional/dynamic flagged separately)" | B3 | closure PRECOMPUTED at build; runtime = lookup |
| Symbol graph (A2) | symbols | symbol → tests | symbol → test | "function range covered by test" | B4 | range intersection per changed file |
| Name graph (A5) | elements + names | Def(e→n), Use(e→n), UseString(e→n) | element ↔ name (bipartite) | "defines"/"references (incl. string-keyed registry literals)" | B3+B4 | reverse BFS from changed elements |
| Coverage graph (A1+A2) | tests ↔ files/symbols | covered-by | test → code | "behavioral record of the baseline" | B4 | lookup + join |
| Fixture graph (A4) | fixtures | fixture → tests | fixture → test | "test resolves/uses this fixture (incl. conftest chains)" | B5 | lookup |

## 2. Name graph (the only real traversal) — exact semantics

- Nodes: elements {module, class, function/method, module-var} × names {identifiers, dotted paths,
  registry string-literals}. Element ids and name ids interned (A5 string table).
- Edges: Def (element defines name), Use (element references name), UseString (element contains a
  string constant equal to a known symbol name — P07 addition for sqlglot's registry dispatch).
- Changed-element detection: A6 bytecode checksum diff + AST recompile compare (M3). Deleted/renamed
  elements are changed elements; their names seed the reverse closure.
- Traversal: from changed elements, reverse over Use edges to names, then forward via name_users to
  user elements (bounded by Visible scoping), then to tests via AN[t] masks. Single BFS, no recursion,
  visited-set bitmasks.
- Pruning: (a) Visible[t] import-scope (NameRTS donor, weakened form); (b) never-prune rules for
  shared-variable paths and external-callback sites (paper's two failure classes); (c) hub-name
  budget — if a name's fan-out exceeds a measured threshold (E-12), demote to module granularity.
- Incremental operations: NONE at runtime. Change detection is a diff against committed checksums;
  the graph itself is never mutated (the pin never changes). Build-time "incremental" = the two-tier
  file-text → element checksum cascade (H-04) so B3 re-runs only recompute what changed between
  calibration rebuilds.

## 3. Why the other five graphs need no traversal engine

Their closures are precomputed at build (module→test importers; fixture→tests; coverage masks). At
runtime they are pure lookups feeding M5 bitset unions. A graph engine (networkx/grimp) would add a
dependency (D-020 violation), CPU, and audit surface for zero capability.

## 4. Cycle handling (protocol §12 pre-empt)

Import cycles among sqlglot modules are possible; the module→test importer closure is computed at
build with a visited-set (SCC-agnostic: closure over reachability is cycle-safe by construction).
Name-graph reverse reachability likewise uses visited masks. No cycle detection needed at runtime;
a build-time assertion logs strongly-connected components to stderr for the audit record only.

## 5. Compliance note

Every graph is built exclusively from the pinned commit + the sanctioned labeled run; none encodes
patch or failure information (artifact register, 04_ §2; boundary rulings D-039/UQ-23).
