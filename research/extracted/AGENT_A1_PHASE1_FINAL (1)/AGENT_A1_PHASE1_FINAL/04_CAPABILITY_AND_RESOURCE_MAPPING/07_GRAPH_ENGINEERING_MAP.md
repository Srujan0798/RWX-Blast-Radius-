# RWX Blast Radius — Graph Engineering Map

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Graph Engineering Purpose

Graph structures are the core data representation for static analysis in RWX Blast Radius. The quality of our test selection depends directly on the quality of these graphs. This document defines the graph types, data structures, construction methods, and usage patterns for the selector.

---

## 2. Graph Type 1: Import Dependency Graph

### Purpose
Map each Python module to the set of modules that import it (directly or transitively). When a module changes, find all test modules that transitively import it.

### Nodes
- **Type:** Module name (string), e.g., `"sqlglot.parser"`, `"tests.test_parser"`
- **Source modules:** Files in `sqlglot/` directory
- **Test modules:** Files in `tests/` directory

### Edges
- **Direction:** `importer → imported` (A imports B)
- **Type:** Direct import relationship
- **Construction:** Parse `import` and `from ... import` statements in each Python file

### Reverse Graph (for lookup)
- **Direction:** `imported → set of importers`
- **Usage:** Given changed module M, look up `reverse_import_graph[M]` to get all modules that import M
- **Test selection:** Filter to test modules only; map module names to test numbers

### Data Structure
```python
# Forward graph: module -> modules it imports
import_graph: Dict[str, Set[str]] = {}

# Reverse graph: module -> modules that import it
reverse_import_graph: Dict[str, Set[str]] = {}

# Test module -> test numbers in that module
module_to_tests: Dict[str, Set[int]] = {}
```

### Construction Algorithm
```python
for file in all_python_files:
    module_name = path_to_module_name(file)
    imports = parse_import_statements(file)
    import_graph[module_name] = imports
    for imported in imports:
        reverse_import_graph.setdefault(imported, set()).add(module_name)

# Compute transitive closure for test modules
test_modules = {m for m in all_modules if m.startswith("tests.")}
for test_module in test_modules:
    reachable = bfs_transitive_closure(test_module, import_graph)
    # reachable includes all modules transitively imported by test_module
```

### Usage in Selector
```python
def get_import_tests(changed_modules: Set[str]) -> Set[int]:
    affected_test_modules = set()
    for module in changed_modules:
        if module in reverse_import_graph:
            for importer in reverse_import_graph[module]:
                if importer in test_modules:
                    affected_test_modules.add(importer)
    tests = set()
    for tm in affected_test_modules:
        tests.update(module_to_tests.get(tm, set()))
    return tests
```

### Expected Size
- sqlglot has ~50–100 source modules
- ~50–100 test modules
- Import graph: ~500–2,000 edges
- Serialized JSON: ~50–200 KB

### Limitations
- Misses dynamic imports (`__import__`, `importlib.import_module`)
- Misses runtime plugin registration
- Module-level granularity (all tests in a module selected even if only one function changed)

---

## 3. Graph Type 2: Coverage Map

### Purpose
Map each source code line to the set of tests that execute it. When a line changes, find all tests that executed that line during the build-time test run.

### Nodes (Implicit)
- **Source lines:** `(file_path, line_number)` pairs
- **Tests:** Test numbers (integers from tests.json)

### Edges
- **Direction:** `(file, line) → test_number`
- **Type:** Execution relationship (test T executes line L)
- **Construction:** Run full test suite with coverage recording; process coverage data

### Data Structure Options

**Option A: Nested dictionary (most readable)**
```python
coverage_map: Dict[str, Dict[int, Set[int]]]
# coverage_map["sqlglot/parser.py"][42] = {12, 845, 901}
```

**Option B: Flat dictionary with composite keys (more compact)**
```python
coverage_map: Dict[str, Set[int]]
# coverage_map["sqlglot/parser.py:42"] = {12, 845, 901}
```

**Option C: Integer IDs (most compact, fastest lookup)**
```python
# Precompute file_id and line mappings
file_to_id: Dict[str, int]
line_to_tests: Dict[int, Set[int]]  # file_id << 20 | line_number -> test numbers
```

**Recommendation:** Option A for development/debugging; Option C for production if size is a concern.

### Construction Algorithm
```python
# Run: pytest --cov=sqlglot --cov-report=json
# Parse coverage JSON
coverage_data = json.load(open("coverage.json"))

for file_path, file_data in coverage_data["files"].items():
    if not file_path.startswith("sqlglot/"):
        continue
    for line_num, hit_count in file_data["lines"].items():
        if hit_count > 0:
            # Map to test numbers that executed this line
            # This requires per-test coverage, not just aggregate
            pass
```

**Critical Issue:** Standard `pytest-cov` produces aggregate coverage, not per-test coverage. To map lines to tests, we need per-test coverage recording.

**Solutions:**
1. **Context-based coverage (coverage.py 5.0+):** `pytest --cov=sqlglot --cov-context=test` records which test executed each line
2. **Test-by-test execution:** Run each test individually with coverage (very slow)
3. **Test batch execution:** Run tests in batches, record coverage per batch, then refine

**Recommended approach:** Use coverage.py's dynamic contexts with pytest-cov:
```bash
pytest --cov=sqlglot --cov-context=test
```
Then process the SQLite database that coverage.py generates to extract per-test line hits.

### Usage in Selector
```python
def get_coverage_tests(changed_lines: Dict[str, Set[int]]) -> Set[int]:
    tests = set()
    for file_path, line_numbers in changed_lines.items():
        if file_path not in coverage_map:
            continue
        for line_num in line_numbers:
            if line_num in coverage_map[file_path]:
                tests.update(coverage_map[file_path][line_num])
    return tests
```

### Expected Size
- sqlglot source: ~20,000–50,000 lines
- Tests: ~1,000–2,000
- Coverage map: Each line hit by ~1–50 tests
- Estimated entries: ~100,000–500,000 line→test mappings
- Serialized JSON: ~2–10 MB

### Size Optimization
If coverage map exceeds 20 MB repo limit:
1. **Filter to source files only** (exclude tests/ directory from coverage)
2. **Compress JSON with gzip** (may save 50–80%)
3. **Use function-level instead of line-level** (reduce by ~10x)
4. **Store only lines with > 0 coverage** (already implied)
5. **Use integer test IDs instead of full test names**

### Limitations
- Requires build-time test suite execution (may exceed 10-minute limit)
- Misses code paths not exercised by the test suite
- Does not capture side-effect dependencies (a test may fail due to a changed line it never executes, via shared state)

---

## 4. Graph Type 3: Call Graph

### Purpose
Map each function/method to the set of tests that call it (directly or transitively). When a function changes, find all tests that reach it.

### Nodes
- **Type:** Fully qualified function name, e.g., `"sqlglot.parser.Parser._parse_union"`
- **Scope:** All functions and methods in source files + test files

### Edges
- **Direction:** `caller → callee`
- **Type:** Call relationship
- **Construction:** Parse AST of all Python files, extract function calls

### Reverse Graph (for lookup)
- **Direction:** `callee → set of callers`
- **Usage:** Given changed function F, look up `reverse_call_graph[F]` to get all functions that call F
- **Test selection:** Traverse reverse graph from changed functions to test functions

### Data Structure
```python
# Forward graph: function -> functions it calls
call_graph: Dict[str, Set[str]] = {}

# Reverse graph: function -> functions that call it
reverse_call_graph: Dict[str, Set[str]] = {}

# Test function -> test number
test_function_to_test: Dict[str, int] = {}
```

### Construction Algorithm
```python
for file in all_python_files:
    tree = ast.parse(open(file).read())
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            func_name = get_qualified_name(node)
            for child in ast.walk(node):
                if isinstance(child, ast.Call):
                    callee = resolve_call(child)
                    call_graph.setdefault(func_name, set()).add(callee)
                    reverse_call_graph.setdefault(callee, set()).add(func_name)
```

**Challenge:** Static call resolution in Python is incomplete due to:
- Dynamic dispatch (`obj.method()` where `obj` type is unknown)
- `getattr`/`setattr`
- `eval`/`exec`
- Decorators that change function identity

**Mitigation:** Use conservative resolution (include all possible targets for dynamic calls).

### Usage in Selector
```python
def get_call_tests(changed_functions: Set[str]) -> Set[int]:
    affected = set()
    queue = list(changed_functions)
    visited = set()
    while queue:
        func = queue.pop()
        if func in visited:
            continue
        visited.add(func)
        if func in reverse_call_graph:
            for caller in reverse_call_graph[func]:
                if caller in test_function_to_test:
                    affected.add(test_function_to_test[caller])
                queue.append(caller)
    return affected
```

### Expected Size
- Functions in sqlglot: ~500–1,500
- Call graph edges: ~2,000–10,000
- Serialized JSON: ~200–1,000 KB

### Limitations
- Static call resolution is incomplete for dynamic Python
- May miss indirect calls through decorators, callbacks, etc.
- Function-level granularity (all tests calling a function selected even if only one code path changed)

---

## 5. Graph Type 4: Fixture Dependency Map

### Purpose
Map each pytest fixture to the set of tests that depend on it. When a fixture changes, find all dependent tests.

### Nodes
- **Fixture names:** e.g., `"connection"`, `"dialect"`
- **Tests:** Test numbers from tests.json

### Edges
- **Direction:** `fixture → test`
- **Type:** Dependency relationship
- **Construction:** Parse conftest.py files and test files for fixture usage

### Data Structure
```python
fixture_map: Dict[str, Set[int]] = {}
# fixture_map["connection"] = {12, 45, 67, ...}
```

### Construction Algorithm
```python
# Parse conftest.py and test files for:
# 1. @pytest.fixture decorated functions (fixture definitions)
# 2. @pytest.mark.usefixtures("name") decorators
# 3. Function arguments that match fixture names

for file in test_files + conftest_files:
    tree = ast.parse(open(file).read())
    fixtures = extract_fixture_definitions(tree)
    for test_func in extract_test_functions(tree):
        used_fixtures = extract_fixture_usage(test_func)
        for fixture in used_fixtures:
            fixture_map.setdefault(fixture, set()).add(
                test_function_to_number[test_func.name]
            )
```

### Usage in Selector
```python
def get_fixture_tests(changed_fixtures: Set[str]) -> Set[int]:
    tests = set()
    for fixture in changed_fixtures:
        tests.update(fixture_map.get(fixture, set()))
    return tests
```

### Expected Size
- Fixtures in sqlglot: ~10–50
- Tests per fixture: ~5–100
- Serialized JSON: ~10–50 KB

### Limitations
- Fixture names may shadow regular function arguments (false positives)
- Dynamic fixture usage (e.g., `request.getfixturevalue`) is hard to detect statically
- Fixture dependencies (fixtures using other fixtures) require transitive closure

---

## 6. Graph Fusion Strategy

### Union of All Layers
```python
def select_tests(commit_patch) -> Set[int]:
    changed_modules = extract_changed_modules(patch)
    changed_lines = extract_changed_lines(patch)
    changed_functions = extract_changed_functions(patch)
    changed_fixtures = extract_changed_fixtures(patch)

    tests = set()
    tests.update(get_import_tests(changed_modules))
    tests.update(get_coverage_tests(changed_lines))
    tests.update(get_call_tests(changed_functions))
    tests.update(get_fixture_tests(changed_fixtures))

    return tests
```

### Layer Overlap Analysis
To determine if all layers are necessary:
```python
# Measure on sample commits
for commit in sample_commits:
    true_failing = commit.failing_tests
    import_selected = get_import_tests(commit.changed_modules)
    coverage_selected = get_coverage_tests(commit.changed_lines)
    call_selected = get_call_tests(commit.changed_functions)
    fixture_selected = get_fixture_tests(commit.changed_fixtures)

    union = import_selected | coverage_selected | call_selected | fixture_selected

    import_recall = len(import_selected & true_failing) / len(true_failing)
    coverage_recall = len(coverage_selected & true_failing) / len(true_failing)
    call_recall = len(call_selected & true_failing) / len(true_failing)
    fixture_recall = len(fixture_selected & true_failing) / len(true_failing)
    union_recall = len(union & true_failing) / len(true_failing)
```

**Decision rule:** If a layer adds < 1% recall but increases selection by > 10%, consider dropping it.

---

## 7. Graph Storage and Loading

### Serialization Format
All graphs stored as JSON files in the repository:
- `import_graph.json`
- `coverage_map.json`
- `call_graph.json` (optional)
- `fixture_map.json` (optional)

### Loading at Runtime
```python
import json

with open("import_graph.json") as f:
    import_graph = json.load(f)
    # Convert lists back to sets
    import_graph = {k: set(v) for k, v in import_graph.items()}
```

### Size Budget (20 MB repo limit)
| Graph | Estimated Size | Priority |
|---|---|---|
| Import graph | ~100 KB | HIGH (small, high value) |
| Coverage map | ~2–10 MB | HIGHEST (most precise) |
| Call graph | ~500 KB | MEDIUM (supplementary) |
| Fixture map | ~30 KB | MEDIUM (supplementary) |
| **Total** | **~3–11 MB** | **Fits comfortably** |

**Conclusion:** All four graphs should fit within the 20 MB limit without compression. If coverage map exceeds 10 MB, consider function-level granularity or gzip compression.

---

## 8. Graph Validation

### Validation Checklist
- [ ] Every source module appears in import graph
- [ ] Every test module appears in module_to_tests mapping
- [ ] Every test number in module_to_tests exists in tests.json
- [ ] Coverage map includes all source files in sqlglot/
- [ ] Coverage map line numbers are valid (exist in source files)
- [ ] Every test number in coverage map exists in tests.json
- [ ] Call graph functions are resolvable to source locations
- [ ] Fixture map fixtures exist in conftest.py or test files
- [ ] No test numbers appear in graphs that are not in tests.json
- [ ] Graphs can be loaded within 1 second at runtime

### Validation Script
```python
def validate_graphs(tests_json, import_graph, coverage_map, call_graph, fixture_map):
    test_numbers = {t["number"] for t in tests_json["tests"]}

    # Validate import graph
    for module, tests in module_to_tests.items():
        invalid = tests - test_numbers
        if invalid:
            raise ValueError(f"Invalid test numbers in module {module}: {invalid}")

    # Validate coverage map
    for file_path, lines in coverage_map.items():
        for line_num, tests in lines.items():
            invalid = set(tests) - test_numbers
            if invalid:
                raise ValueError(f"Invalid test numbers in coverage {file_path}:{line_num}: {invalid}")

    # Similar for call graph and fixture map...

    print("All graphs validated successfully")
```
