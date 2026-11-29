# Integrated system — decisions and data structures

## Decision summary

- Initial submitted candidate: A+E+F plus mandatory parser, inventory validation, fallback and serializer glue.
- Primary evidence sources: permitted coverage, import and fixture maps from the pinned baseline.
- Graphs: separate indexes with relation provenance, not one untyped mega-graph.
- Selection: monotone union of positive evidence; uncertainty widens.
- Scheduling: deterministic virtual workers; measure full official objective.
- Optional AST/name/NameRTS: disabled until organizer permission and positive ablation.
- Development stack: separate; no models or agent framework in runtime.

## Suggested data layout

Use canonical path IDs mapped to compact integer IDs. Use sorted arrays or CSR-style offsets for adjacency lists where possible. Keep edge-kind tables separate. Sparse coverage postings should map test ID to executed source locations or files only at the granularity actually present in official input. Store durations as rounded integer milliseconds. Do not assume test paths or IDs can be inferred from filenames alone.

## Deterministic selector policy

1. Validate test inventory and pinned metadata fingerprint.
2. Parse the patch completely and classify every changed path.
3. Start with direct candidate evidence for each changed path.
4. Add permitted reverse-import and fixture relationships.
5. Add positive coverage evidence where a changed source location/path intersects supported baseline coverage.
6. Union candidates across all changed paths and hunks.
7. If any relevant relation is unsupported or uncertain, widen to package / full-suite fallback according to an explicit policy.
8. Deduplicate and sort test IDs.
9. Choose k and worker assignment using integer milliseconds.
10. Validate exact schema, no duplicates, all commits represented and no invalid IDs before writing stdout.

## Complexity policy

Prefer linear passes over source records and compact sparse indexes. Avoid complete transitive closure, Python object-heavy graph nodes, repeated parsing, runtime subprocesses and repeated JSON serialization. A simpler candidate set with a tested fallback is preferred over an elaborate graph whose safety and CPU overhead are unknown.
