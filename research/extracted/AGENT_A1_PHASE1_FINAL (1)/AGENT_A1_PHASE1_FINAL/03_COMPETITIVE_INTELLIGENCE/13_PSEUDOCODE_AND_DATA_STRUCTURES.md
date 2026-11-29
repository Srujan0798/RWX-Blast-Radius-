# Pseudocode and Data Structures

**Protocol:** P07
**Date:** 2026-11-21

---

## 1. Overview

This document provides concrete pseudocode and data structure specifications for the recommended winning architecture: D + E + F (Hybrid Coverage-Graph Selection + Uncertainty-Aware Fallback + Dynamic Worker Scheduling).

All pseudocode uses Python 3 standard library only. All data structures are JSON-serializable.

---

## 2. Precomputed Map Data Structures

### 2.1 Coverage Map (coverage_map.json)

Maps each source function to the set of test numbers that executed it during the baseline test suite run.

```json
{
  "sqlglot.parser.parse": [1, 5, 10, 15],
  "sqlglot.parser.Parser._parse_select": [1, 5, 20],
  "sqlglot.expressions.Expression.validate": [30, 31, 32],
  "sqlglot.transpile.transpile": [100, 101, 102]
}
```

**Python type:** `Dict[str, Set[int]]`

**Build-time generation:**
```python
# Using pytest-cov with dynamic contexts
# pytest --cov=sqlglot --cov-context=test -n 4
# Process .coverage database to build function-to-test mapping
```

---

### 2.2 Import Graph (import_graph.json)

Maps each module to the set of test modules that import it (directly or transitively).

```json
{
  "sqlglot.parser": {
    "importers": ["tests.test_parser", "tests.test_expressions", "tests.test_transpile"]
  },
  "sqlglot.expressions": {
    "importers": ["tests.test_expressions", "tests.test_optimizer", "tests.test_build"]
  }
}
```

**Python type:** `Dict[str, Dict[str, List[str]]]`

---

### 2.3 NameRTS Bipartite Graph (name_rts_graph.json)

Bipartite graph of code elements and names with DEFINES and USES relationships.

```json
{
  "code_elements": {
    "sqlglot.parser.parse": {
      "file": "sqlglot/parser.py",
      "line": 42,
      "type": "function",
      "class": null,
      "defines": ["parse"],
      "uses": ["Expression", "Tokenizer", "logger", "List"]
    },
    "sqlglot.expressions.Expression": {
      "file": "sqlglot/expressions.py",
      "line": 100,
      "type": "class",
      "class": null,
      "defines": ["Expression"],
      "uses": ["object", "typing", "Enum"]
    }
  },
  "names": {
    "parse": {
      "defined_by": ["sqlglot.parser.parse"],
      "used_by": [
        "tests.test_parser.TestParser.test_parse",
        "sqlglot.transpile.transpile"
      ]
    },
    "Expression": {
      "defined_by": ["sqlglot.expressions.Expression"],
      "used_by": [
        "tests.test_parser.TestParser.test_parse",
        "sqlglot.parser.parse",
        "sqlglot.optimizer.optimizer.optimize"
      ]
    }
  }
}
```

**Python types:**
- `code_elements: Dict[str, CodeElement]`
- `names: Dict[str, NameNode]`

---

### 2.4 Call Graph (call_graph.json)

Maps each function to the set of functions it calls.

```json
{
  "sqlglot.parser.parse": {
    "calls": ["sqlglot.parser.Parser.__init__", "sqlglot.parser.Parser._parse"]
  },
  "tests.test_parser.TestParser.test_parse": {
    "calls": ["sqlglot.parser.parse"]
  }
}
```

**Python type:** `Dict[str, Dict[str, List[str]]]`

---

### 2.5 Fixture Map (fixture_map.json)

Maps fixture files to the set of test files that depend on them.

```json
{
  "tests/conftest.py": {
    "affected_tests": [1, 2, 3, 4, 5, 10, 11, 12]
  }
}
```

**Python type:** `Dict[str, Dict[str, List[int]]]`

---

### 2.6 Risk Thresholds (risk_thresholds.json)

Calibrated risk classification thresholds.

```json
{
  "version": "1.0",
  "calibrated_on": "30_sample_commits",
  "rules": {
    "CRITICAL": {
      "files_exact": ["sqlglot/parser.py", "sqlglot/expressions.py"],
      "files_prefix": ["sqlglot/optimizer/", "tests/conftest.py"],
      "action": "ALL_TESTS"
    },
    "HIGH": {
      "min_files_changed": 4,
      "min_lines_changed": 100,
      "dynamic_feature_patterns": ["eval", "exec", "getattr", "setattr", "__import__"],
      "action": "MODULE_TESTS"
    },
    "MEDIUM": {
      "min_files_changed": 2,
      "min_lines_changed": 20,
      "action": "MODULE_TESTS"
    },
    "LOW": {
      "action": "NONE"
    }
  }
}
```

**Python type:** `Dict[str, Any]`

---

## 3. Runtime Pseudocode

### 3.1 Main Selector Entry Point

```python
def main():
    # Load precomputed maps (once, cached for all commits)
    maps = load_maps()

    # Load test durations
    tests = load_tests_json()

    results = []

    for patch_file in get_patches():
        patch_text = read(patch_file)

        # Step 1: Parse patch
        changed = parse_patch(patch_text)

        # Step 2: Multi-layer selection
        selected = select_tests(changed, maps)

        # Step 3: Uncertainty-aware fallback
        selected = apply_fallback(selected, changed, maps, tests)

        # Step 4: Worker scheduling
        workers = schedule_workers(selected, tests)

        # Step 5: Validate and output
        result = build_output(selected, workers, tests)
        validate_output(result)
        results.append(result)

    write_results_json(results)
```

---

### 3.2 Patch Parser

```python
def parse_patch(patch_text):
    """Parse unified diff to extract changed files, lines, and functions."""
    changed_files = []
    changed_lines = {}      # file -> set of line numbers
    changed_functions = {}  # file -> set of function names

    current_file = None
    current_hunk_old_start = None
    current_hunk_new_start = None

    for line in patch_text.split("\n"):
        if line.startswith("diff --git"):
            parts = line.split()
            current_file = parts[-1][2:]  # b/path
            changed_files.append(current_file)
            changed_lines[current_file] = set()

        elif line.startswith("@@"):
            # Parse hunk header
            match = re.match(r"@@ -(\d+),?\d* \+(\d+),?\d* @@", line)
            if match:
                current_hunk_old_start = int(match.group(1))
                current_hunk_new_start = int(match.group(2))

        elif line.startswith("+") and not line.startswith("+++"):
            if current_file:
                changed_lines[current_file].add(current_hunk_new_start)
                current_hunk_new_start += 1

        elif line.startswith("-") and not line.startswith("---"):
            if current_file:
                changed_lines[current_file].add(current_hunk_old_start)
                current_hunk_old_start += 1

        elif not line.startswith("\"):
            if current_hunk_new_start:
                current_hunk_new_start += 1
            if current_hunk_old_start:
                current_hunk_old_start += 1

    # Map changed lines to functions
    for file_path, lines in changed_lines.items():
        changed_functions[file_path] = map_lines_to_functions(file_path, lines)

    return {
        "files": changed_files,
        "lines": changed_lines,
        "functions": changed_functions,
        "patch_text": patch_text
    }
```

---

### 3.3 Multi-Layer Test Selection

```python
def select_tests(changed, maps):
    """Run all selection layers and return union of selected tests."""
    selected = set()

    # Layer 1: Coverage map lookup
    coverage_selected = select_by_coverage(changed, maps["coverage"])
    selected.update(coverage_selected)

    # Layer 2: Import graph lookup
    import_selected = select_by_import(changed, maps["import_graph"])
    selected.update(import_selected)

    # Layer 3: NameRTS propagation
    name_selected = select_by_name_rts(changed, maps["name_rts"])
    selected.update(name_selected)

    # Layer 4: Call graph lookup (supplementary)
    call_selected = select_by_call_graph(changed, maps["call_graph"])
    selected.update(call_selected)

    return selected


def select_by_coverage(changed, coverage_map):
    """Look up tests that executed changed functions."""
    selected = set()
    for file_path, functions in changed["functions"].items():
        for func in functions:
            if func in coverage_map:
                selected.update(coverage_map[func])
    return selected


def select_by_import(changed, import_graph):
    """Look up tests that import changed modules."""
    selected = set()
    for file_path in changed["files"]:
        module = path_to_module(file_path)
        if module in import_graph:
            for importer in import_graph[module]["importers"]:
                selected.update(tests_in_module(importer))
    return selected


def select_by_name_rts(changed, name_rts_graph):
    """Propagate dependencies through bipartite name graph."""
    ce_graph = name_rts_graph["code_elements"]
    name_graph = name_rts_graph["names"]

    # Identify changed code elements
    changed_elements = set()
    for file_path, functions in changed["functions"].items():
        for func in functions:
            changed_elements.add(func)

    # Also include changed classes
    for file_path in changed["files"]:
        for ce_id, ce in ce_graph.items():
            if ce["file"] == file_path and ce["type"] == "class":
                changed_elements.add(ce_id)

    # Propagate: find all names defined by changed elements
    affected_names = set()
    for ce_id in changed_elements:
        if ce_id in ce_graph:
            affected_names.update(ce_graph[ce_id]["defines"])

    # Find all code elements that use affected names
    affected_elements = set(changed_elements)
    for name in affected_names:
        if name in name_graph:
            affected_elements.update(name_graph[name]["used_by"])

    # Context-aware pruning
    pruned = context_aware_prune(affected_elements, changed, ce_graph)

    # Map affected elements to test numbers
    selected = set()
    for ce_id in pruned:
        if ce_id in TEST_TO_NUMBER_MAP:
            selected.update(TEST_TO_NUMBER_MAP[ce_id])

    return selected


def context_aware_prune(affected_elements, changed, ce_graph):
    """Filter out false positives based on defining context."""
    pruned = set()
    changed_modules = {path_to_module(f) for f in changed["files"]}

    for ce_id in affected_elements:
        if ce_id not in ce_graph:
            continue
        ce = ce_graph[ce_id]
        ce_module = path_to_module(ce["file"])

        # Keep if in same module as any changed file
        if ce_module in changed_modules:
            pruned.add(ce_id)
            continue

        # Keep if element is a test function
        if is_test_function(ce_id):
            pruned.add(ce_id)
            continue

        # Keep if element imports any changed module
        if imports_module(ce_id, changed_modules, ce_graph):
            pruned.add(ce_id)
            continue

    return pruned


def select_by_call_graph(changed, call_graph):
    """Reverse reachability in call graph."""
    selected = set()
    changed_funcs = set()
    for funcs in changed["functions"].values():
        changed_funcs.update(funcs)

    # Reverse reachability
    affected = set(changed_funcs)
    for caller, info in call_graph.items():
        for callee in info["calls"]:
            if callee in changed_funcs:
                affected.add(caller)

    for func in affected:
        if func in TEST_TO_NUMBER_MAP:
            selected.update(TEST_TO_NUMBER_MAP[func])

    return selected
```

---

### 3.4 Uncertainty-Aware Fallback

```python
def apply_fallback(selected, changed, maps, tests):
    """Apply risk-stratified conservative fallback."""
    risk_level = classify_risk(changed)

    if risk_level == "CRITICAL":
        return set(tests.keys())

    elif risk_level in ("HIGH", "MEDIUM"):
        for file_path in changed["files"]:
            module = path_to_module(file_path)
            selected.update(tests_in_module(module))
        return selected

    else:  # LOW
        return selected


def classify_risk(changed):
    """Classify commit risk based on change characteristics."""
    num_files = len(changed["files"])
    total_lines = sum(len(lines) for lines in changed["lines"].values())

    # Factor 1: Core module involvement
    core_modules = {
        "sqlglot/parser.py", "sqlglot/expressions.py",
        "sqlglot/optimizer"
    }
    for f in changed["files"]:
        if any(f.startswith(cm) or f == cm for cm in core_modules):
            return "CRITICAL"

    # Factor 2: Infrastructure files
    for f in changed["files"]:
        if "conftest" in f or "fixture" in f:
            return "CRITICAL"

    # Factor 3: Number of files
    if num_files >= 4:
        risk_score = 3
    elif num_files >= 2:
        risk_score = 1
    else:
        risk_score = 0

    # Factor 4: Lines changed
    if total_lines >= 100:
        risk_score += 3
    elif total_lines >= 20:
        risk_score += 1

    # Factor 5: Dynamic features in patch
    dynamic_patterns = ["eval", "exec", "getattr", "setattr", "__import__"]
    patch_text = changed["patch_text"]
    for pattern in dynamic_patterns:
        if pattern in patch_text:
            risk_score += 2
            break

    if risk_score >= 6:
        return "HIGH"
    elif risk_score >= 2:
        return "MEDIUM"
    else:
        return "LOW"
```

---

### 3.5 Worker Scheduling

```python
def schedule_workers(selected_tests, tests):
    """Dynamic worker count selection with greedy LPT bin-packing."""
    if not selected_tests:
        return []

    test_list = sorted(selected_tests)
    n = len(test_list)
    max_workers = min(8, n)

    best_cost = float("inf")
    best_assignment = None
    best_w = 1

    for w in range(1, max_workers + 1):
        assignment = greedy_lpt(test_list, tests, w)
        makespan = max(sum(tests[t]["duration"] for t in worker) for worker in assignment)
        cost = makespan + 2000 * w

        if cost < best_cost:
            best_cost = cost
            best_assignment = assignment
            best_w = w

    return best_assignment


def greedy_lpt(test_list, tests, num_workers):
    """Greedy Longest Processing Time first bin-packing."""
    # Sort by duration descending, then by test number ascending
    sorted_tests = sorted(test_list, key=lambda t: (-tests[t]["duration"], t))

    workers = [[] for _ in range(num_workers)]
    worker_loads = [0] * num_workers

    for test in sorted_tests:
        # Find worker with minimum load
        min_worker = 0
        min_load = worker_loads[0]
        for i in range(1, num_workers):
            if worker_loads[i] < min_load:
                min_load = worker_loads[i]
                min_worker = i

        workers[min_worker].append(test)
        worker_loads[min_worker] += tests[test]["duration"]

    return workers
```

---

### 3.6 Output Generation and Validation

```python
def build_output(selected_tests, workers, tests):
    """Build results.json output structure."""
    test_list = sorted(selected_tests)
    worker_lists = [sorted(worker) for worker in workers if worker]

    return {
        "test_ids": test_list,
        "workers": worker_lists
    }


def validate_output(result):
    """Validate output against all 8 competition rules."""
    test_ids = result["test_ids"]
    workers = result["workers"]

    # Rule 1: test_ids is a list
    assert isinstance(test_ids, list), "test_ids must be a list"

    # Rule 2: All test_ids are valid integers
    for tid in test_ids:
        assert isinstance(tid, int), f"Test ID {tid} is not an integer"

    # Rule 3: No duplicates
    assert len(test_ids) == len(set(test_ids)), "Duplicate test IDs found"

    # Rule 4: workers is a list of lists
    assert isinstance(workers, list), "workers must be a list"

    # Rule 5: Each worker's tests are a subset of test_ids
    all_worker_tests = set()
    for worker in workers:
        assert isinstance(worker, list), "Each worker must be a list"
        for tid in worker:
            assert tid in test_ids, f"Worker test {tid} not in test_ids"
        all_worker_tests.update(worker)

    # Rule 6: Union of all workers equals test_ids
    assert all_worker_tests == set(test_ids), "Worker tests do not cover all test_ids"

    # Rule 7: Workers are non-overlapping
    seen = set()
    for worker in workers:
        for tid in worker:
            assert tid not in seen, f"Test {tid} assigned to multiple workers"
            seen.add(tid)

    # Rule 8: At most 8 workers
    assert len(workers) <= 8, "More than 8 workers"
```

---

## 4. File Layout for Submission

```
repository/
├── Dockerfile
├── requirements.txt          # Empty or minimal (stdlib only)
├── selector.py               # Main entry point
├── patch_parser.py          # Patch parsing module
├── selection.py             # Multi-layer test selection
├── risk_stratifier.py     # Uncertainty-aware fallback
├── scheduler.py             # Worker scheduling (LPT)
├── validator.py             # Output validation
├── loader.py                # Map loading and caching
├── maps/
│   ├── coverage_map.json
│   ├── import_graph.json
│   ├── name_rts_graph.json
│   ├── call_graph.json
│   ├── fixture_map.json
│   └── risk_thresholds.json
└── tests/
    └── test_selector.py     # Unit tests for selector components
```

---

## 5. Key Invariants

1. **Monotonic selection:** Adding layers can only increase the selected set, never decrease it.
2. **Deterministic output:** Same inputs always produce the same `results.json`.
3. **No layer is primary:** The union of all layers provides safety; no single layer is trusted alone.
4. **Fallback is conservative:** When in doubt, select more tests. Over-selection is always safer than under-selection.
5. **Worker scheduling is optimal for the given selection:** Greedy LPT with dynamic worker count minimizes the scheduling component of the score.
