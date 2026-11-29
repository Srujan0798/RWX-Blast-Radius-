# P08 — Selection and Impact Algorithm

## Staged positive-evidence selector

### Stage 0: normalize change
1. Parse unified diff.
2. Normalize old/new repository paths.
3. Preserve old/new hunk spans.
4. Detect unknown, binary, unmapped and add/delete/rename forms.
5. Produce categorical risk flags.

Parse failure or path ambiguity → all-tests fallback.

### Stage 1: direct evidence
For every changed path:
- If it is a test file, include all runtime test numbers whose `tests.json.file` matches.
- Query baseline coverage `source_file → test_file` postings.
- Query reverse import closure from changed module to importing/dependent modules and their known test files.
- Query fixture consumers for fixture/provider/config changes.

### Stage 2: optional static evidence
Only if advanced metadata is approved and generated from the exact pinned baseline:
- Map old-side hunk spans to enclosing module/class/function AST elements.
- Resolve definitions and statically discoverable uses.
- Propagate changed elements through reverse dependency relations.
- Union tests reached through approved source/test relationships.
- Any dynamic/unresolved Python construct sets a risk flag and widens scope.

Per-test runtime accessed-name metadata stays disabled without explicit approval. Static call graphs are not assumed complete in dynamic Python.

### Stage 3: evidence union

`Candidates = DirectTestPath ∪ Coverage ∪ ReverseImport ∪ FixtureConsumers ∪ OptionalApprovedAST ∪ OptionalApprovedNameGraph`

No evidence source may subtract a candidate discovered by another source in the primary D1 design. Selective corroboration/pruning is experiment-only.

### Stage 4: categorical fallback

Risk flags:
`PATCH_PARSE_FAILURE`, `UNMAPPED_PATH`, `BINARY_OR_UNKNOWN_CHANGE`, `NEW_OR_DELETED_DEFINITION`, `DYNAMIC_IMPORT`, `REFLECTION_OR_EVAL`, `MONKEY_PATCH_OR_REGISTRATION`, `GLOBAL_OR_SHARED_STATE`, `FIXTURE_OR_CONFIG_CHANGE`, `PACKAGE_INIT_CHANGE`, `COMMENT_ONLY_CHANGE`, `GRAPH_METADATA_MISMATCH`, `NO_CANDIDATES`, `INCOMPLETE_COVERAGE`.

Fallback levels:
- **0 — none:** keep all positive evidence.
- **1 — files:** include all tests in directly changed test/source files plus known import/fixture dependents.
- **2 — module/package:** broaden when dynamic/unresolved relations are localizable.
- **3 — all:** use all valid tests when parsing, metadata, path integrity or global impact is unknown.

Policy is monotone: adding risk flags cannot reduce the selected set.

### Stage 5: final test set
- Convert candidate paths to runtime test numbers.
- Deduplicate integer IDs.
- Validate every number exists.
- Sort for deterministic scheduling.
- Empty candidates without a separately justified no-impact proof trigger `NO_CANDIDATES` and all-tests fallback. Comment-only patches are not assumed harmless.

## Pseudocode

```text
select_for_commit(commit_id, patch_bytes, runtime, indexes):
    change = parse_unified_diff(commit_id, patch_bytes)
    if not change.parse_ok or change.unmapped_paths:
        return all_test_numbers(runtime), FULL_FALLBACK

    facts = classify_change(change, indexes.optional_ast_if_approved)
    positive = empty_evidence()
    for path in changed_paths(change):
        positive += direct_test_file_evidence(path, runtime)
        positive += coverage_postings(path, indexes.coverage)
        modules = reverse_import_closure(path, indexes.imports)
        positive += tests_for_modules(modules, indexes.test_module_map, runtime)
        positive += fixture_consumers(path, indexes.fixtures, runtime)

    if optional_static_metadata_enabled_and_approved:
        elements = ast_interval_lookup(change.hunks, indexes.ast)
        if elements unresolved or dynamic flags:
            facts.risk_flags += relevant_flags
        positive += approved_name_and_element_reachability(elements)

    candidates = UNION(all positive evidence)
    fallback = decide_fallback(change, facts, candidates, runtime.metadata_health)
    if fallback.scope == ALL or candidates.empty:
        return all_test_numbers(runtime)
    if fallback.scope == PACKAGE:
        candidates += all_tests_in_affected_package_scope(...)

    numbers = sorted(unique(numbers_by_file[f] for f in candidates))
    if any number not in runtime.valid_test_numbers:
        return all_test_numbers(runtime)
    return numbers
```

## Non-claims
This is not a formal universal safety proof. Baseline coverage is not proof of semantic dependency or non-dependency. AST/name analysis cannot fully model reflection, monkey patching, metaclasses, dynamic registrations, callbacks or dynamic imports. Zero misses on a small sample is not a guarantee for unseen changes.
