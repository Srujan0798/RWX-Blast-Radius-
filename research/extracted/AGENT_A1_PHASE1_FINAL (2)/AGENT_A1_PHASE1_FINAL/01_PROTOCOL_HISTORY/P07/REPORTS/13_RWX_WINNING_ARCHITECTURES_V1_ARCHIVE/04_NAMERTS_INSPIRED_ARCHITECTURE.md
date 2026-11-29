# Architecture C — NameRTS-Inspired Bipartite Dependency Graph

## Research foundation

NameRTS represents code elements and identifiers as a bipartite graph. Definition edges connect a name to elements defined under that name; usage edges connect an element to external names it references. Selection is reachability from names visible/used by a test to modified code elements. The paper identifies dependency cascades and introduces critical-function and context-aware pruning. Its reported evaluation is specific to its own Python benchmark, not RWX.

## RWX adaptation candidate

### Nodes
- `Module`, `Class`, `Function`, `SharedVariable` code-element nodes.
- `Name` nodes, optionally tagged with identifier category and source context.

### Edges
- `DEF(name, element)`.
- `USE(element, name)`.
- `IMPORT(module, imported_module)`.
- Optional `CONTAINS(parent, child)` / `INHERITS(subclass, base)` relations.

### Traversal

For a test file, initialize a frontier with statically extracted external names and visible module/import names. Repeatedly follow `DEF` from names to visible code elements, then `USE` from elements to additional names. If a modified element is reached, select the test. Use visited sets to terminate cycles. Maintain class/file context for possible disambiguation.

## Critical distinction from the paper

NameRTS maintains test-specific runtime accessed-name metadata, augments dynamic imports, and observes invocation of critical functions to support pruning. The RWX rules explicitly allow specified baseline maps but the permission status of these richer artifacts is unresolved in the existing dossier. Therefore:

- **Do not assume runtime accessed-name or invocation traces are permitted.**
- Implement a static-only graph first if evaluated at all.
- Preserve ambiguous attribute edges by default.
- Do not prune a candidate solely because its invocation was not observed in a finite baseline execution.
- Added functions and removed overrides require broadening.
- Treat `eval`/`exec` and unresolved dynamic imports as uncertainty triggers.

## Why it may help

It offers a middle granularity between file-level relations and conventional call graphs. It can avoid some broad file import cascades while not requiring a complete call graph. Its weakness is name over-expansion, which should be measured before applying pruning.

## Complexity

Graph construction `O(V+E)` after extraction. A reachability traversal from a test frontier is `O(V_r+E_r)` in the reachable subgraph; repeated per-test traversal can be expensive. Candidate optimizations include inverted postings from modified element IDs to test IDs, memoized closure only where correct, compact integer IDs and bitset test sets. Do not store all-pairs reachability without a measured size/cost benefit.

## Ablations

- No pruning vs lexical/import-only safe pruning vs context-aware pruning.
- Static names only vs any explicitly permitted runtime metadata (only after written rule confirmation).
- Ambiguous attributes preserved vs restricted (restricted variant must be treated as risky, never default).
- Graph memory/startup vs test count saved.
