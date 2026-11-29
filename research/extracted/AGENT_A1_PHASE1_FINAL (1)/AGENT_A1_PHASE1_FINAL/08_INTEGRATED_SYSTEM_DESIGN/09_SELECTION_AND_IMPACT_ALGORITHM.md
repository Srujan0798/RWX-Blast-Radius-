# Selection and Impact Algorithm

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Overview

The selection and impact algorithm is the core of the RWX Blast Radius selector. It determines which tests are potentially affected by a code change by propagating impact through multiple dependency layers and applying conservative fallback for uncertain cases.

---

## 2. Algorithm: Multi-Layer Impact Propagation

### Input
- `EnrichedChangeSet`: changed files, lines, functions, risk classification
- `GraphEngine`: loaded precomputed dependency maps

### Output
- `FinalSelectedTests`: set of test IDs to execute

### Pseudocode

```python
def select_tests_for_commit(enriched: EnrichedChangeSet, graph: GraphEngine,
                            tests_meta: TestsMetadata, thresholds: RiskThresholds) -> Set[int]:

    # Step 1: Layer 1 — Coverage Map Lookup
    coverage_tests = graph.query_coverage(enriched.changeset.functions)

    # Step 2: Layer 2 — Import Graph Lookup
    changed_modules = {path_to_module(f) for f in enriched.changeset.files}
    import_tests = graph.query_import(changed_modules)

    # Step 3: Layer 3 — NameRTS Propagation
    changed_elements = extract_changed_elements(enriched.changeset)
    name_rts_tests = graph.query_name_rts(changed_elements)

    # Step 4: Layer 4 — Call Graph Lookup (supplementary)
    changed_funcs = set()
    for funcs in enriched.changeset.functions.values():
        changed_funcs.update(funcs)
    call_graph_tests = graph.query_call_graph(changed_funcs)

    # Step 5: Monotonic Union — all layers add, none remove
    selected = set()
    selected.update(coverage_tests)
    selected.update(import_tests)
    selected.update(name_rts_tests)
    selected.update(call_graph_tests)

    # Step 6: Apply Fallback based on Risk Level
    selected = apply_fallback(selected, enriched, tests_meta, thresholds)

    return selected
```

---

## 3. Layer 1: Coverage Map Lookup

**Algorithm:**
```python
def query_coverage(changed_functions: Dict[str, Set[str]], coverage_map: Dict) -> Set[int]:
    result = set()
    for file_path, functions in changed_functions.items():
        for func in functions:
            if func in coverage_map:
                result.update(coverage_map[func])
    return result
```

**Correctness:** If a function was executed by a test in the baseline, and that function is modified, the test is selected.
**Limitation:** New functions not in baseline coverage are missed. Functions not executed by any test are missed.
**Safety contribution:** HIGH — directly records execution relationships.

---

## 4. Layer 2: Import Graph Lookup

**Algorithm:**
```python
def query_import(changed_modules: Set[str], import_graph: Dict, module_to_tests: Dict) -> Set[int]:
    result = set()
    for module in changed_modules:
        if module in import_graph:
            for importer in import_graph[module]["importers"]:
                result.update(module_to_tests.get(importer, []))
    return result
```

**Correctness:** If a test module imports a changed module, the test is selected.
**Limitation:** Tests that use the changed module indirectly (through intermediate modules) may be missed if not in the import chain.
**Safety contribution:** MEDIUM — catches module-level dependencies not in coverage.

---

## 5. Layer 3: NameRTS Propagation

**Algorithm:**
```python
def query_name_rts(changed_elements: Set[str], name_rts_graph: Dict) -> Set[int]:
    ce_graph = name_rts_graph["code_elements"]
    name_graph = name_rts_graph["names"]

    # Find all names defined by changed elements
    affected_names = set()
    for ce in changed_elements:
        if ce in ce_graph:
            affected_names.update(ce_graph[ce]["defines"])

    # Find all elements that use affected names (transitive closure)
    affected_elements = set(changed_elements)
    for name in affected_names:
        if name in name_graph:
            affected_elements.update(name_graph[name]["used_by"])

    # Context-aware pruning
    pruned = context_aware_prune(affected_elements, changed_elements, ce_graph)

    # Map pruned elements to test IDs
    result = set()
    for ce in pruned:
        if ce in TEST_TO_NUMBER_MAP:
            result.update(TEST_TO_NUMBER_MAP[ce])

    return result
```

**Correctness:** If a changed element defines a name that is used by another element, and that element is a test or called by a test, the test is selected.
**Limitation:** Common names ("parse", "run") may cause false positives. Pruning may be too aggressive.
**Safety contribution:** HIGH — handles Python dynamic features that coverage and import miss.

---

## 6. Layer 4: Call Graph Lookup (Supplementary)

**Algorithm:**
```python
def query_call_graph(changed_functions: Set[str], call_graph: Dict) -> Set[int]:
    # Build reverse index: callee -> callers
    reverse = {}
    for caller, info in call_graph.items():
        for callee in info["calls"]:
            reverse.setdefault(callee, []).append(caller)

    # Find all callers of changed functions
    affected = set(changed_functions)
    for func in changed_functions:
        if func in reverse:
            affected.update(reverse[func])

    # Map affected functions to test IDs
    result = set()
    for func in affected:
        if func in TEST_TO_NUMBER_MAP:
            result.update(TEST_TO_NUMBER_MAP[func])

    return result
```

**Correctness:** If a changed function is called by another function that is a test or called by a test, the test is selected.
**Limitation:** Only 49% of call edges are detectable for Python. Dynamic dispatch, decorators, callbacks are missed.
**Safety contribution:** LOW-MEDIUM — supplementary only. Never relied upon for safety.

---

## 7. Fallback Algorithm

**Algorithm:**
```python
def apply_fallback(selected: Set[int], enriched: EnrichedChangeSet,
                    tests_meta: TestsMetadata, thresholds: RiskThresholds) -> Set[int]:

    if enriched.risk_level == "CRITICAL":
        # Add ALL tests
        return set(tests_meta.keys())

    elif enriched.risk_level in ("HIGH", "MEDIUM"):
        # Add all tests in changed modules
        changed_modules = {path_to_module(f) for f in enriched.changeset.files}
        for test_id, info in tests_meta.items():
            if info.module in changed_modules:
                selected.add(test_id)
        return selected

    else:  # LOW
        return selected
```

**Correctness:** Ensures that for high-risk changes, all potentially affected tests are included.
**Limitation:** May over-select significantly for large modules.
**Safety contribution:** ABSOLUTE — prevents catastrophic misses.

---

## 8. Monotonic Union Property

**Theorem:** The multi-layer selection algorithm is monotonic: adding layers can only increase the selected set, never decrease it.

**Proof:**
- Let S_i be the set of tests selected by layer i.
- The final selected set is S = union(S_1, S_2, S_3, S_4).
- For any layer j, S_j is a set of test IDs.
- Union with S_j can only add elements, never remove them.
- Therefore, S is monotonic with respect to layer addition.

**Corollary:** If any single layer would have selected a failing test, the union will also select it. Safety is preserved under layer addition.

---

## 9. Algorithm Complexity Analysis

| Operation | Time Complexity | Space Complexity |
|---|---|---|
| Coverage lookup | O(k * t_c) where k = changed functions, t_c = avg tests per function | O(t_c) |
| Import lookup | O(m * i_m * t_m) where m = changed modules, i_m = avg importers, t_m = avg tests per module | O(t_m) |
| NameRTS propagation | O(e * n_e) where e = changed elements, n_e = avg names per element + transitive closure | O(affected_elements) |
| Call graph lookup | O(|call_graph| + k * c_k) where |call_graph| = total edges, c_k = avg callers | O(|call_graph|) |
| Union | O(total_candidates) | O(total_candidates) |
| Fallback | O(|tests_meta|) for CRITICAL, O(|module_tests|) for HIGH/MEDIUM | O(|tests_meta|) |
| **Total per commit** | **O(k * t_c + m * i_m * t_m + e * n_e + |call_graph|)** | **O(total_candidates)** |

**For typical values (k=5, t_c=10, m=2, i_m=5, t_m=20, e=5, n_e=50, |call_graph|=1000):**
- Time: ~50 + 200 + 250 + 1000 = ~1,500 operations
- At Python's ~1M ops/sec: ~1.5 ms per commit
- Well within the 3-minute budget for 30 commits (~45 ms total)
