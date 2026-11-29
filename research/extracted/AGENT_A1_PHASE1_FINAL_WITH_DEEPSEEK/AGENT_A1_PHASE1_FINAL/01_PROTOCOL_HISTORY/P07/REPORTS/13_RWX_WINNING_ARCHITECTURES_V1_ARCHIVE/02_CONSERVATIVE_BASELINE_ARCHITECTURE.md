# Architecture A — Conservative Baseline Selector

## Design

1. Parse the unified diff and normalize each changed path.
2. Identify changed files and hunk line ranges; preserve deletion/rename/unknown status.
3. Query build-time maps: `file → tests`, `line/range → tests` (where permitted), `imported_file → dependent files/tests`, and `fixture → tests`.
4. Union every positive hit.
5. Apply fixed fallback rules: unsupported diff syntax, path outside indexed repository, deleted/renamed file with unresolved mapping, configuration/entry-point changes, or missing artifact → package/full-suite selection.
6. Emit deterministic test IDs and hand the set to the scheduler.

## Representation

- `file_id → sorted test_id postings`
- `line_id or interval → sorted test_id postings`
- `file_id → imported_file_ids`
- `fixture_id → sorted test_id postings`
- optional package prefix index

Use integer IDs and sorted arrays; no general graph library is required for this baseline.

## Complexity

Let `P` be patch bytes, `H` number of changed hunks, and `R` number of postings emitted. Parsing is `O(P)`; index lookup is approximately `O(H log N + R)` with sorted indexes. Storage is `O(postings + imports + fixtures)`. Exact bounds depend on the starter's path/test inventory.

## Correctness boundary

This is not formally safe merely because it is conservative. It can miss relationships not represented in baseline maps, such as dynamic imports or behavior through shared mutable state. It is an empirical comparator and fallback. Any unsupported construct must widen, not silently disappear.

## Phase 2 experiments

- Full-suite and file-only reference scores.
- Coverage-only, import-only, fixture-only and all-union ablations.
- Added/deleted/renamed file patch fixtures.
- Global configuration and package initialization changes.
- Verify that absent coverage never subtracts a test selected by another map.
