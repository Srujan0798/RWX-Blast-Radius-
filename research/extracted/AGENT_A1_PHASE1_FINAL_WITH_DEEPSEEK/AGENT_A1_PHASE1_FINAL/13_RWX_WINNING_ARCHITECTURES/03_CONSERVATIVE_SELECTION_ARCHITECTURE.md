# 03 — Architecture A: Conservative File/Coverage/Import/Fixture Selector

## Purpose

Create the simplest auditable selector and comparator. It relies on changed paths and the officially named baseline-derived map categories: coverage, imports and fixtures. This is the required control baseline against which all additional logic must be tested.

## Pipeline

```mermaid
flowchart TD
  A[Unified diff] --> B[Parse file paths and hunks]
  B --> C{Parser and paths supported?}
  C -- No --> Z[Select all valid tests]
  C -- Yes --> D[Normalize changed paths]
  D --> E[Direct test-file matches]
  D --> F[Test-to-source coverage postings]
  D --> G[Reverse import dependency postings]
  D --> H[Fixture consumer postings]
  E --> I[Union and deduplicate]
  F --> I
  G --> I
  H --> I
  I --> J{No candidates or high-risk scope?}
  J -- Yes --> Z
  J -- No --> K[Candidate test set]
  Z --> K
  K --> L[Pass set to scheduler]
```

## Inputs

- Unified diff for one commit.
- `/data/tests.json`.
- Baseline-derived maps:
  - test number ↔ test file.
  - test ↔ covered source files (coverage map).
  - source module/file ↔ importer/test postings (import map).
  - test ↔ fixture and fixture ↔ consumers (fixture map).
- A small set of global/high-risk paths identified from pinned baseline configuration and documented rules.

## Data structures

- `test_by_file: dict[Path, sorted[int]]`
- `covered_tests_by_source: dict[Path, sorted[int] or bitset]`
- `importers_by_module: dict[ModuleId, sorted[ModuleId]]`
- `tests_by_module: dict[ModuleId, sorted[int]]`
- `fixture_consumers: dict[FixtureId, sorted[int]]`
- `test_duration_ms: array[int]`
- `all_tests: bitset or range(n)`

For small test counts, Python `set[int]` is simplest. For repeated unions at larger scale, sorted integer arrays or bitsets reduce allocation and make deterministic deduplication straightforward.

## Candidate algorithm

```text
select_A(patch):
    parsed = parse_unified_diff(patch)
    if parsed.invalid or parsed.has_unmapped_path:
        return ALL_TESTS

    candidates = empty bitset
    for path in parsed.changed_paths:
        candidates |= tests_in_same_test_file(path)
        candidates |= coverage_tests_for_source(path)
        modules = import_reverse_closure(path)
        candidates |= tests_for_modules(modules)
        if path_is_fixture_or_conftest(path):
            candidates |= fixture_consumers_for(path)

    if parsed.touches_global_config_registry_or_critical_package_init:
        return ALL_TESTS
    if candidates.empty:
        return ALL_TESTS
    return candidates
```

## Safety analysis

Strengths:
- Coarse evidence is explainable.
- Coverage, imports and fixtures are directly named as allowed baseline-derived maps in the official page.
- Parser failure and unknown paths widen rather than silently omit.
- No patch-specific failure answers are stored.

Potential false negatives:
- Coverage from baseline cannot show a newly introduced path not executed in baseline.
- File/import relationships may not expose runtime reflection or dynamically registered behavior.
- Incomplete fixture metadata may miss indirect/dynamic fixture requests.
- A change can alter global semantics in a way not captured by direct file mappings.

Therefore, A is conservative only relative to its map-generation and fallback assumptions; it is not a formal universal safety proof.

## Cost

- Build-time: generate maps, run tests for coverage as permitted by official build docs; build limit is 4 CPUs, 8 GB RAM, 10 minutes.
- Runtime: parse diffs and query postings. Expected low CPU; actual CPU must be measured.
- Memory: maps can be stored as compact sorted postings/bitsets. Keep repo ≤20 MB and runtime memory ≤4 GB.
- Test selection overhead: candidate unions are approximately linear in the touched postings.

## Compliance

- Coverage/import/fixture maps are explicitly named as permitted in the challenge page.
- Never store `patch_id -> failing_test_ids`, `edit_kind -> failing_test_ids`, or answer-derived maps.
- Sample `answers` are only for local scorer evaluation, never copied into runtime metadata.
- Exact status of any extended test-specific dynamic trace data must be checked against official rules; coarse maps have the clearest stated permission.

## Phase 2 experiment

1. Reproduce starter score.
2. Build A using only permitted maps.
3. Run local sample scorer.
4. Record miss commits, selected tests, simulated seconds and selector CPU.
5. Compare against all-tests and starter baselines.
6. Hold out change kinds or commits when tuning thresholds.

## Reject/retain conditions

Retain as fallback even if not best score, unless it fails compliance or validity. Reject it as sole final solution if it misses a meaningful number of held-out failing commits or leaves score far above alternatives.
