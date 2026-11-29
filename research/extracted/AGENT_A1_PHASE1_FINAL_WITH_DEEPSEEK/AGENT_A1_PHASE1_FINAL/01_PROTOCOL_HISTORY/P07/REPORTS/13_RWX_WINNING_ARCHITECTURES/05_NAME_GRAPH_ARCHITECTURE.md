# 05 — Architecture C: NameRTS-Inspired Bipartite Name/Element Graph

## Research basis

NameRTS models Python as a bipartite graph of code elements and names, with definition and usage edges. The paper reports 69.90% average test-file skipping, 45.59% end-to-end testing-time reduction and 99.6% commit-level affected-test safety on its own dataset. It also documents two unsafe commits. These are paper-reported results, not RWX results.

Original paper: https://arxiv.org/abs/2605.25356  
Repository: https://github.com/ZJU-CTAG/NameRTS

## Graph representation

Code-element node types:
- Module
- Class
- Function/method
- Shared variable (module globals and class-level state)

Name nodes:
- identifiers and externally referenced names, with conservative scope/visibility identity where possible.

Directed relationships:
- `DEFINES(element, name)`
- `USES(element, name)`
- `IMPORTS(module, module)`
- `TEST_ACCESSES(test, name)` where this metadata is permitted and collected from baseline coverage/runtime contexts
- optionally `COVERS(test, element/span)` from permitted coverage map

Conceptual graph:

```mermaid
flowchart LR
  T[Test node] --> N1[Name node: parse]
  T2[Test node] --> N2[Name node: Dialect]
  N1 --> E1[Function element: parse]
  N2 --> E2[Class element: Dialect]
  E1 --> N3[Name node: Tokenizer]
  E2 --> N4[Name node: registry]
  N3 --> E3[Module/element: tokenizer]
  N4 --> E4[Shared variable: registry]
```

The actual graph is bipartite for code-element/name dependency relationships; test relations and import/coverage indexes are auxiliary metadata.

## NameRTS mechanics observed in the paper

The paper describes:
- source-level extraction of modules, classes, functions and shared variables;
- used external names extracted by compiling source and inspecting Python bytecode name operands associated with source-line ranges;
- checksums of code elements to detect modifications;
- import/visibility information;
- per-test accessed-name metadata, including dynamically accessed names;
- dependency propagation from test-accessed names toward potentially modified elements;
- critical-function pruning for names causing large dependency cascades;
- context-aware name-element matching.

The paper performs an initialization run and uses runtime metadata gathered by subsequent test executions. This is an important adaptation barrier: do not silently assume every runtime-derived artifact is covered by the RWX permission for “coverage maps”. Ask/verify the boundary before using accessed-name or dynamic-import traces in the submission.

## RWX adaptation variants

### C-static (compliance-conservative)
- Build the element/name graph from the pinned baseline only.
- Use imports and explicitly permitted coverage/fixture maps as separate evidence.
- Do not require test-failure histories.
- Do not store patch-specific test answers.
- Mark advanced per-test name access metadata as unresolved unless authorized.

### C-hybrid (higher fidelity, clarification required)
- Add per-test accessed names from a baseline initialization run.
- Use `pytest-cov --cov-context=test` or a comparable documented mechanism only if the organizers accept that form as an allowed coverage map.
- Add dynamically observed imports only if explicitly permitted as baseline-derived dependency metadata.
- No later commit-specific failing-test labels are allowed.

## Reachability concept

Given changed elements `ΔE`, traverse definition/use relationships in reverse-impact direction:
1. Find names defined by changed elements.
2. Find elements that use those names within the appropriate import/visibility context.
3. Recursively consider names used by those dependent elements if they establish further dependency propagation.
4. Identify tests by test-accessed names and/or permitted coverage links.
5. Widen for critical/dynamic/global elements.

A simple implementation should use adjacency postings and integer element/name IDs rather than a heavyweight graph database.

## Pseudocode

```text
select_C(patch, graph, test_access):
    delta = changed_elements_from_patch(patch)
    if delta.invalid_or_unmapped:
        return ALL_TESTS

    reached_elements = reverse_name_reachability(delta, graph)
    candidates = tests_linked_to(reached_elements, test_access)

    if delta.intersects_dynamic_or_critical_element:
        candidates |= broad_test_scope(delta)

    candidates |= baseline_file_import_fixture_candidates(delta)
    if candidates.empty:
        return ALL_TESTS
    return candidates
```

## Limitations

- Name matching can over-expand due to common names and name collisions.
- Context/pruning improves precision but introduces assumptions and can be unsafe.
- Runtime accessed names are richer than static name usage, but permission must be clarified.
- Python bytecode/opcode behavior is interpreter-version specific.
- Affected-test-file ground truth from the paper differs from RWX's failing-test ground truth.
- The paper's 99.6% safety includes rare misses; it is not enough to guarantee zero RWX misses.

## Phase 2 experiment

1. Implement C-static as an additive source, not an exclusion filter.
2. Compare candidate set and missed-commit count with A.
3. Add pruning only behind a flag.
4. Evaluate each pruning rule on held-out commits and edge cases.
5. Test graph size, build time, query CPU and memory.
6. Only test C-hybrid runtime-derived metadata after organizer clarification.

## Reject conditions

Reject C as the primary selector if it causes new misses, exceeds build/runtime/repository constraints, requires unapproved metadata, or fails to improve total official score after including selector CPU.
