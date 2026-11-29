# Pseudocode & Data Structures (Preferred Hybrid 2)

## Data Structures
- `test_durations_ms: list[int]` (indexed by `test_id`)
- `cov_body: dict[tuple[file_id, lineno], int]` (Python `int` bitset of test IDs)
- `import_rev: dict[file_id, int]` (transitive importer test-ID bitset)
- `def_edges: dict[name, list[CodeElement]]`, `use_edges: dict[elem_id, list[str]]`

## Selection + Packing Pseudocode
```python
def select_and_pack(patch, maps, durations_ms):
    hunks = parse_unified_diff(patch)
    selected_mask = 0
    for h in hunks:
        if h.is_init_or_conftest or h.touches_decorator_or_metaclass or h.unparseable:
            selected_mask |= maps.import_rev.get(h.file_id, ALL_TESTS_MASK)
            continue
        if h.comment_only and h.file_id in maps.source_inspected_files:
            selected_mask |= maps.import_rev.get(h.file_id, ALL_TESTS_MASK)
            continue
        for line in h.changed_lines:
            selected_mask |= maps.cov_body.get((h.file_id, line), 0)
        changed_elems = ast_hunk_to_elements(h, maps)
        selected_mask |= namerts_reverse_reach(changed_elems, maps)
    tests = bitset_to_ids(selected_mask)
    return pack_optimal_k_lpt(tests, durations_ms, max_workers=8, worker_cost_ms=2000)
```
