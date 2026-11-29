# 13 — Pseudocode and Data Structures

## 1. Canonical identifiers

Use integer IDs everywhere in product metadata:
- `TestId`: 0..n-1, exactly matching `tests.json`.
- `FileId`: normalized repository-relative path.
- `ModuleId`: importable module identity.
- `FixtureId`: canonical pytest fixture identity.
- `ElementId`: baseline AST code-element ID.
- `NameId`: normalized name + documented scope/context.
- `CommitId`: opaque string from patch filename.

## 2. Baseline metadata schema

```text
TestMeta:
    number: int
    node_id: str
    file_id: int
    duration_ms: int

FileIndex:
    path_by_id: array[str]
    test_ids_by_test_file: map[FileId, sorted[TestId]]

CoverageIndex (explicitly permitted coverage map):
    test_ids_by_source_file: map[FileId, bitset[TestId]]
    # Optional finer granularity requires compliance check.
    test_ids_by_source_span: optional map[(FileId, Span), bitset[TestId]]

ImportIndex (explicitly permitted import map):
    imports_by_module: map[ModuleId, sorted[ModuleId]]
    importers_by_module: map[ModuleId, sorted[ModuleId]]
    tests_by_module: map[ModuleId, bitset[TestId]]

FixtureIndex (explicitly permitted fixture map):
    fixture_id_by_name: map[str, FixtureId]
    fixtures_by_test: map[TestId, bitset[FixtureId]]
    tests_by_fixture: map[FixtureId, bitset[TestId]]

ASTIndex (compliance to be clarified):
    elements_by_file: map[FileId, sorted[(start_line, end_line, ElementId)]]
    element_parent: array[ElementId]
    element_kind: array[enum]
    element_defined_names: map[ElementId, bitset[NameId]]
    element_used_names: map[ElementId, bitset[NameId]]
    definers_by_name: map[NameId, bitset[ElementId]]
    users_by_name: map[NameId, bitset[ElementId]]
```

## 3. Patch parsing

```text
parse_patch(text):
    state = HEADER
    changed = []
    for line in text:
        recognize ---/+++ paths, /dev/null, rename metadata
        recognize @@ old_start,old_count +new_start,new_count @@
        collect old/new changed ranges
        preserve hunk context only for span mapping
    if malformed or unsupported encoding/path:
        return PARSE_FAILURE
    return ChangedFilesAndHunks
```

Normalize paths by stripping accepted `a/`/`b/` prefixes; reject path traversal and unexpected absolute paths. Treat renames/deletions/new files as uncertain unless mapped safely.

## 4. Architecture G-Lite candidate generation

```text
select_G_lite(patch, meta):
    diff = parse_patch(patch)
    if diff.failure:
        return ALL_TESTS

    flags = classify_uncertainty(diff, meta)
    if flags contains global_or_dynamic_high_risk:
        return ALL_TESTS

    C = empty_bitset(TestId)

    for file in diff.changed_files:
        C |= meta.tests_by_test_file[file]
        C |= meta.coverage_tests_by_source_file[file]
        importer_scope = reverse_import_closure(file, meta.import_index)
        C |= meta.tests_by_module[importer_scope]
        if file is fixture/config:
            C |= meta.fixture_consumers(file)

    if meta.ast_index is authorized_and_valid:
        changed_elements = lookup_changed_elements(diff.hunks, meta.ast_index)
        if changed_elements.has_unmapped_or_new_definition:
            flags.add(UNMAPPED_ELEMENT)
        else:
            reached = reverse_name_reachability(changed_elements, meta.ast_index)
            C |= tests_linked_to(reached, authorized_coverage_or_access_map)

    if flags requires_widening:
        C |= coarse_scope_for(flags)
    if C.empty:
        return ALL_TESTS

    return validate_test_ids(C)
```

## 5. Name graph reachability

Store adjacency as integer arrays or compact CSR-like structures:
- `element_to_defined_names`
- `element_to_used_names`
- `name_to_definers`
- `name_to_users`

Propagation:
1. Start from changed code element IDs.
2. Collect names they define or whose semantics changed.
3. Find elements using these names, respecting available module/import visibility.
4. Add those elements to a queue.
5. Repeat only under the chosen dependency relation and pruning policy.
6. Map reached elements to tests through a permitted baseline coverage relation or authorized test access map.
7. Widen any critical/dynamic context.

Avoid generic string-only matching across all modules if it causes name-collision cascades; scope qualification and context evidence reduce false positives. Do not allow pruning that cannot be justified.

## 6. Candidate union

```text
union_evidence(evidence_sets):
    C = empty bitset
    for E in evidence_sets:
        C |= E
    return C
```

Union is monotone. D2 pruning is applied only in an experimental shadow path and must log which evidence was removed and why.

## 7. Worker scheduler

```text
schedule(selected, duration_ms):
    if selected.empty:
        return []

    best_cost = +infinity
    best_workers = None

    for k in 1..min(8, len(selected)):
        workers = [[], ..., []]  # k lists
        load = [0] * k

        for t in sort(selected, key=(-duration_ms[t], t)):
            j = index_of_minimum(load)  # deterministic tie
            workers[j].append(t)
            load[j] += duration_ms[t]

        drop empty workers
        cost_ms = max(load) + 2000 * len(workers)
        if cost_ms < best_cost:
            best_cost = cost_ms
            best_workers = workers

    return best_workers
```

## 8. Output validation

Before writing:
- every commit input appears once;
- each selected test is valid;
- no duplicate within or across workers;
- ≤8 nonempty worker lists;
- empty workers removed;
- exact two top-level keys;
- numeric test IDs are integers;
- UTF-8 standard JSON;
- exactly one line per commit;
- stdout only JSON; diagnostics stderr;
- total stdout <2 MB.

## 9. Compact representation

Preferred early prototype:
- JSON/CSV metadata during build for auditability.
- Convert to compact sorted arrays/bitsets only after size/CPU profiling.
- Deterministic file ordering and metadata version/hash.
- Avoid embedding Python object-heavy NetworkX structures in product.
- Prefer integer IDs and adjacency arrays for predictable memory.
