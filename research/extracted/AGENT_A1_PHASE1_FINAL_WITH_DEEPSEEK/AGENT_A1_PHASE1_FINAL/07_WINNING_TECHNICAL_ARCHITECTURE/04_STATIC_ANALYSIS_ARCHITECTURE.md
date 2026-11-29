# 04 — Architecture B: Python AST and Symbol-Level Static Impact

## Purpose

Map changed patch hunks to baseline Python code elements and propagate potential impact through statically extracted definitions, usages, imports and selected call relationships.

## Pipeline

```mermaid
flowchart TD
  A[Patch] --> B[Unified diff parser]
  B --> C[Changed files and old/new line spans]
  C --> D[Baseline AST interval lookup]
  D --> E[Changed module/class/function elements]
  E --> F[Definition/use and import indexes]
  F --> G[Reverse dependency propagation]
  G --> H[Test postings through coverage/fixtures]
  H --> I{Dynamic or unresolved constructs?}
  I -- Yes --> J[Widen to file/module/test scope]
  I -- No --> K[Candidate tests]
  J --> K
```

## Build-time baseline analysis

Use the pinned Python source and a parser version pinned to the build. Start with the standard-library `ast` module to minimize dependencies. Build:

- module nodes;
- class and function/method nodes with source spans;
- nested function containment;
- lexical scope and local binding summaries;
- imports and aliases;
- global/nonlocal declarations;
- names loaded/stored/deleted;
- decorators and base classes;
- selected statically recoverable calls;
- test/fixture file associations.

Do not claim full Python name or call resolution. Dynamic dispatch and runtime behavior remain incomplete.

## Runtime changed-span mapping

For each unified diff hunk:
- parse old and new line ranges;
- map deleted/modified old lines to elements in the pinned baseline;
- map added lines to a containing baseline element only when the line mapping is meaningful;
- if a new definition has no baseline element, widen to the changed file and reverse importers;
- if a rename or path mapping is ambiguous, widen to old/new paths and import consumers.

A patch is against the pinned baseline, so runtime analysis must not assume it can build a new complete semantic model of the modified repository unless the source is available and parsing cost is acceptable.

## Data structures

- `element_id -> (path, kind, start_line, end_line, parent_id)`
- `path -> sorted interval array[(start, end, element_id)]`
- `element_id -> defined_name_ids`
- `element_id -> used_name_ids`
- `name_id -> defining_element_ids`
- `name_id -> using_element_ids`
- `module_id -> imported_module_ids`
- `module_id -> importer_module_ids`
- `element_id -> covered_test_bitset` where coverage granularity supports a mapping
- `test_id -> fixture_ids`

## Candidate algorithm

```text
select_B(patch):
    diff = parse_diff(patch)
    if diff.invalid:
        return ALL_TESTS

    changed_elements = map_hunks_to_baseline_ast(diff)
    if changed_elements.has_unmapped_or_new_definition:
        broaden = tests_for_changed_files_and_import_closure(diff.paths)
    else:
        broaden = empty

    impacted = reverse_dependency_closure(changed_elements)
    candidates = tests_covering(impacted)
    candidates |= tests_for_changed_files_and_import_closure(diff.paths)

    if has_dynamic_risk(diff, changed_elements):
        candidates |= uncertainty_scope(diff, changed_elements)

    if candidates.empty:
        return ALL_TESTS
    return candidates
```

## Dynamic Python hazards

- `getattr`, `setattr`, `globals`, `locals`, `eval`, `exec`;
- monkey-patching and assignment to class/module attributes;
- dynamic imports and importlib;
- decorators that register callbacks or alter invocation;
- metaclasses and descriptors;
- inheritance/multiple inheritance and method dispatch;
- callbacks, higher-order functions and closures;
- plugin registries and entry points;
- module-level side effects and import-time code;
- shared global state and test-order interference;
- reflection over names/docstrings/signatures.

Any such construct that intersects a changed dependency path should widen scope, not be pruned by a static call graph.

## Safety and limitations

AST provides a structural map, not a complete runtime dependency model. PyCG demonstrates practical static call-graph construction but reports high precision with lower recall; its reported recall is not sufficient to establish safety for a 300-second miss penalty. A missing call edge can miss an affected test.

## Complexity

For source size `N` AST parsing is approximately linear in source tokens; index construction is proportional to AST nodes plus extracted edges. Query is proportional to changed elements plus reachable dependency edges and candidate postings. Store compact integer IDs; avoid rebuilding full ASTs per commit.

## Phase 2 experiment

Compare:
- A only;
- B changed-span mapping + A fallback;
- B without uncertain constructs;
- B with dynamic-risk widening.

Use sample answer labels only in the offline evaluator. No answer-derived lookup data enters runtime.

## Reject conditions

Reject B as a selection-narrowing layer if it causes any new held-out misses compared with A/E or cannot justify its false-negative envelope. It can still be retained as an additive candidate-expansion source.
