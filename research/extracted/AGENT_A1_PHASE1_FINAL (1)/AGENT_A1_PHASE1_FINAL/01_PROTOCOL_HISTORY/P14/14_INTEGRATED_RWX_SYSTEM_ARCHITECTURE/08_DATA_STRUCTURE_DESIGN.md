# Data Structure Design

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Design Principles

1. **Standard library only.** No external libraries for data structures.
2. **JSON-serializable.** All precomputed artifacts must serialize to compact JSON.
3. **O(1) lookups.** Runtime queries should be constant-time dictionary lookups.
4. **Memory efficient.** Total map size must be < 20 MB (repository limit).
5. **Deterministic.** Data structures must produce the same output for the same input.

---

## 2. Coverage Map

### Purpose
Maps each source function to the set of test numbers that executed it during the baseline test suite run.

### In-Memory Representation
```python
# Python type: Dict[str, Set[int]]
{
    "sqlglot.parser.parse": {1, 5, 10, 15},
    "sqlglot.parser.Parser._parse_select": {1, 5, 20},
    "sqlglot.expressions.Expression.validate": {30, 31, 32},
    "sqlglot.transpile.transpile": {100, 101, 102}
}
```

### JSON Serialization
```json
{
  "sqlglot.parser.parse": [1, 5, 10, 15],
  "sqlglot.parser.Parser._parse_select": [1, 5, 20],
  "sqlglot.expressions.Expression.validate": [30, 31, 32]
}
```

### Design Rationale
- **Key:** Qualified function name (module.Class.method or module.function)
- **Value:** List of test IDs (sorted for determinism)
- **Why not line-level?** Function-level is ~10x smaller with marginal recall loss (E8 will validate)
- **Why not file-level?** File-level is too coarse, over-selects significantly

### Access Pattern
```python
def query_coverage(changed_functions: Set[str], coverage_map: Dict) -> Set[int]:
    result = set()
    for func in changed_functions:
        if func in coverage_map:
            result.update(coverage_map[func])
    return result
```

**Complexity:** O(|changed_functions| × avg_tests_per_function) — effectively O(k) for small k

### Size Estimate
- sqlglot has ~500-1000 functions
- Each function executed by ~5-20 tests on average
- Map size: 100-500 KB JSON

---

## 3. Import Graph

### Purpose
Maps each module to the set of test modules that import it.

### In-Memory Representation
```python
# Python type: Dict[str, Dict[str, List[str]]]
{
    "sqlglot.parser": {
        "importers": ["tests.test_parser", "tests.test_expressions", "tests.test_transpile"]
    },
    "sqlglot.expressions": {
        "importers": ["tests.test_expressions", "tests.test_optimizer", "tests.test_build"]
    }
}
```

### JSON Serialization
Same as in-memory (already JSON-compatible).

### Design Rationale
- **Key:** Module name (e.g., "sqlglot.parser")
- **Value:** List of importing module names
- **Why reverse mapping?** At query time, we know the changed module and need to find importers
- **Why not test IDs directly?** Module names are stable; test IDs may change. A separate module-to-tests mapping resolves at runtime.

### Access Pattern
```python
def query_import(changed_modules: Set[str], import_graph: Dict, module_to_tests: Dict) -> Set[int]:
    result = set()
    for module in changed_modules:
        if module in import_graph:
            for importer in import_graph[module]["importers"]:
                result.update(module_to_tests.get(importer, []))
    return result
```

**Complexity:** O(|changed_modules| × avg_importers × avg_tests_per_module)

### Size Estimate
- sqlglot has ~50-100 modules
- Each module imported by ~3-10 test modules
- Map size: 50-100 KB JSON

---

## 4. NameRTS Bipartite Graph

### Purpose
Bipartite graph of code elements and names with DEFINES and USES relationships.

### In-Memory Representation
```python
# Python types
CodeElement = Dict[str, Any]  # {file, line, type, class, defines: List[str], uses: List[str]}
NameNode = Dict[str, List[str]]  # {defined_by: List[str], used_by: List[str]}

{
    "code_elements": {
        "sqlglot.parser.parse": {
            "file": "sqlglot/parser.py",
            "line": 42,
            "type": "function",
            "class": None,
            "defines": ["parse"],
            "uses": ["Expression", "Tokenizer", "logger"]
        }
    },
    "names": {
        "parse": {
            "defined_by": ["sqlglot.parser.parse"],
            "used_by": [
                "tests.test_parser.TestParser.test_parse",
                "sqlglot.transpile.transpile"
            ]
        }
    }
}
```

### Design Rationale
- **Bipartite structure:** Code elements on one side, names on the other
- **DEFINES edges:** Code element -> name (the element defines this name)
- **USES edges:** Code element -> name (the element uses this name)
- **Why not a single graph?** Bipartite structure makes propagation explicit and reduces false positives
- **Why not call graph?** Name propagation handles Python dynamic features that call graphs miss

### Access Pattern (Propagation)
```python
def propagate_name_rts(changed_elements: Set[str], graph: Dict) -> Set[str]:
    ce_graph = graph["code_elements"]
    name_graph = graph["names"]

    # Find all names defined by changed elements
    affected_names = set()
    for ce in changed_elements:
        if ce in ce_graph:
            affected_names.update(ce_graph[ce]["defines"])

    # Find all elements that use affected names
    affected_elements = set(changed_elements)
    for name in affected_names:
        if name in name_graph:
            affected_elements.update(name_graph[name]["used_by"])

    return affected_elements
```

**Complexity:** O(|changed_elements| × avg_names + |affected_names| × avg_users)

### Size Estimate
- sqlglot has ~1000-2000 code elements
- ~2000-5000 unique names
- ~5000-15000 edges total
- Map size: 200-500 KB JSON

---

## 5. Call Graph

### Purpose
Maps each function to the set of functions it calls.

### In-Memory Representation
```python
# Python type: Dict[str, Dict[str, List[str]]]
{
    "sqlglot.parser.parse": {
        "calls": ["sqlglot.parser.Parser.__init__", "sqlglot.parser.Parser._parse"]
    },
    "tests.test_parser.TestParser.test_parse": {
        "calls": ["sqlglot.parser.parse"]
    }
}
```

### Design Rationale
- **Key:** Qualified function name
- **Value:** List of callee function names
- **Why forward direction?** Easier to build from AST Call nodes
- **Why not reverse?** Reverse computed on demand for reachability queries

### Access Pattern (Reverse Reachability)
```python
def query_call_graph(changed_functions: Set[str], call_graph: Dict) -> Set[str]:
    # Build reverse index on first use (cached)
    reverse = {}
    for caller, info in call_graph.items():
        for callee in info["calls"]:
            reverse.setdefault(callee, []).append(caller)

    # Find all callers of changed functions
    affected = set(changed_functions)
    for func in changed_functions:
        if func in reverse:
            affected.update(reverse[func])

    return affected
```

**Complexity:** O(|call_graph|) to build reverse index (once) + O(|changed_functions| × avg_callers)

### Size Estimate
- ~500-1000 functions
- ~1000-3000 call edges
- Map size: 100-300 KB JSON

---

## 6. Fixture Map

### Purpose
Maps fixture files to the set of test IDs that depend on them.

### In-Memory Representation
```python
# Python type: Dict[str, Dict[str, List[int]]]
{
    "tests/conftest.py": {
        "affected_tests": [1, 2, 3, 4, 5, 10, 11, 12]
    }
}
```

### Design Rationale
- **Key:** Fixture file path
- **Value:** List of affected test IDs
- **Why test IDs directly?** Fixture dependencies are stable and test-specific

### Size Estimate
- ~1-5 conftest.py files
- ~10-50 tests per fixture file
- Map size: 10-50 KB JSON

---

## 7. Risk Thresholds

### Purpose
Calibrated risk classification rules.

### In-Memory Representation
```python
# Python type: Dict[str, Any]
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

### Size Estimate
- ~1 KB JSON

---

## 8. Tests Metadata

### Purpose
Loaded from tests.json at runtime. Maps test IDs to duration and module.

### In-Memory Representation
```python
# Python type: Dict[int, TestInfo]
{
    1: TestInfo(duration_ms=150, module="tests.test_parser"),
    2: TestInfo(duration_ms=80, module="tests.test_expressions"),
    # ...
}
```

### Size Estimate
- ~500 tests
- ~50-100 KB JSON

---

## 9. Data Structure Comparison

| Structure | Type | Size | Query Time | Build Time | Critical? |
|---|---|---|---|---|---|
| Coverage Map | Dict[str, List[int]] | 100-500 KB | O(k) | 5-8 min | YES |
| Import Graph | Dict[str, List[str]] | 50-100 KB | O(k × m) | 1-2 min | YES |
| NameRTS Graph | Dict with 2 sub-dicts | 200-500 KB | O(e) | 2-3 min | YES |
| Call Graph | Dict[str, List[str]] | 100-300 KB | O(n + k) | 1-2 min | NO (supplementary) |
| Fixture Map | Dict[str, List[int]] | 10-50 KB | O(1) | 30 sec | YES |
| Risk Thresholds | Dict | < 1 KB | O(1) | 30 sec | YES |
| Tests Metadata | Dict[int, TestInfo] | 50-100 KB | O(1) | N/A (input) | YES |
| **Total** | | **~0.5-1.5 MB** | | | |

**Total map size is well under the 20 MB repository limit.**

---

## 10. Simplification Opportunities

### If Build Time Is Critical
1. **Drop call graph:** Saves 1-2 min build, 100-300 KB. Only if E9 shows marginal recall < 2%.
2. **Drop fixture map:** Saves 30 sec, 10-50 KB. Fallback (M7) can handle fixtures via conftest.py detection.
3. **Use file-level coverage:** Saves 3-5 min build, but loses precision. Not recommended unless desperate.

### If Runtime Speed Is Critical
1. **Precompute reverse call graph:** Build reverse index at map generation time instead of runtime.
2. **Precompute module-to-tests mapping:** Resolve module names to test IDs at build time.
3. **Use integer sets only:** Avoid string lookups at runtime by precomputing all mappings.

### Recommended Simplifications (Post-E9)
- If call graph marginal recall < 2%: drop call_graph.json and CallGraph query layer
- If fixture map redundant with risk fallback: drop fixture_map.json, detect conftest.py in M3
