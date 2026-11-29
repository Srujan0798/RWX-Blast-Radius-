# 06 — Architecture D: Coverage + Dependency Graph Hybrids

Two designs are required because safety-oriented evidence union and precision-oriented corroboration have different risk profiles.

## D1 — Safety-oriented union hybrid

### Concept

Candidate tests are the union of independent positive signals:

`S_D1 = S_file ∪ S_coverage ∪ S_import ∪ S_fixture ∪ S_AST ∪ S_name`

No evidence source can remove a test found by another source. Unknown/unsupported changes widen the scope.

### Data flow

```mermaid
flowchart TD
  P[Patch] --> H[Changed paths and hunks]
  H --> F[File/test postings]
  H --> C[Coverage postings]
  H --> I[Import reverse closure]
  H --> X[Fixture consumer map]
  H --> A[AST element impact]
  H --> N[Name graph reachability]
  F --> U[Union candidate sets]
  C --> U
  I --> U
  X --> U
  A --> U
  N --> U
  U --> R[Uncertainty widening]
  R --> V[Validate and deduplicate]
  V --> O[Scheduler]
```

### Why union is safer than intersection

If coverage misses a dependency because the baseline path was not executed, import or static analysis may still identify it. If static analysis misses dynamic dispatch, coverage or file-level maps may still identify tests. An intersection would discard tests supported by only one source and can create false negatives.

### Weakness

Union expands candidate count. Common imports, shared utility modules, `conftest.py`, decorators and global state may connect large parts of the test suite. The scoring consequence is additional worker makespan, not a separate per-test charge.

### Phase 2 experiment

Compare each evidence source independently and then cumulatively:
- A;
- A + AST;
- A + name graph;
- A + fixture refinements;
- union of all permitted sources.

Measure added candidates, new misses, simulated seconds, selector CPU and full run score.

## D2 — Selective corroboration / precision hybrid

### Concept

Use stronger combinations of evidence to prune broad relationships, while preserving direct authoritative hits and applying explicit fallback to unresolved cases.

Example evidence levels:
- Direct test-to-line/file coverage hit.
- Changed code element defines a name used by a test.
- Import/fixture relation.
- Broad module relation.
- Dynamic/unsupported feature flag.

A possible experimental priority:
- Direct evidence: always include.
- Multiple independent structural signals: include.
- One weak signal: include or broaden according to a validated rule.
- Conflicting or absent evidence: widen; never assume no impact merely because there is no graph path.

### Risk

A naive set intersection such as `coverage_tests ∩ graph_tests` is not safe: a test may be absent from coverage because the relevant path was not exercised in baseline, while still being affected by the patch. “No evidence” is not evidence of irrelevance.

### Experimental pruning policy

Only prune a test if a specific structural exclusion rule is established and validated on held-out examples. Keep the direct evidence sets immutable. Treat any model score/confidence as heuristic until calibrated, and do not claim formal safety.

### Phase 2 experiment

Run D2 only as a shadow variant next to D1. For every removed candidate, retain a trace reason. Use the local sample answer file only to assess the miss outcome. Report every commit where D2 removes a failing test, and reject the pruning rule if it cannot be explained and generalized.

## Compliance notes for both hybrids

The official page explicitly names baseline-derived coverage, import and fixture maps as allowed and prohibits precomputed answer tables indexed by patch or edit kind. Fine-grained test-accessed-name maps and more advanced element-level metadata must be treated as unresolved until their status is confirmed.
