# Graph Architecture

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Graph Types

The RWX selector uses four distinct graph structures, each serving a different purpose in the dependency analysis pipeline.

---

## 2. Graph 1: Import Graph

### Purpose
Capture module-level import relationships. A test module that imports a changed module may be affected by changes in that module.

### Nodes
- **Module nodes:** Python modules (e.g., "sqlglot.parser", "tests.test_parser")

### Edges
- **IMPORTS edge:** Module A -> Module B (A imports B)
- Stored as reverse mapping for query efficiency: B -> [A] (modules that import B)

### Representation
```python
# Forward: module -> modules it imports
forward_imports = {
    "tests.test_parser": ["sqlglot.parser", "sqlglot.expressions"],
    "sqlglot.transpile": ["sqlglot.parser", "sqlglot.dialects"]
}

# Reverse: module -> modules that import it (used for queries)
reverse_imports = {
    "sqlglot.parser": ["tests.test_parser", "sqlglot.transpile"],
    "sqlglot.expressions": ["tests.test_parser", "tests.test_expressions"]
}
```

### Construction
1. Parse all Python files with ast.parse()
2. For each Import and ImportFrom node, record the imported module
3. Build forward mapping: file module -> imported modules
4. Build reverse mapping: imported module -> importing modules

### Query
```python
def get_tests_for_changed_module(changed_module: str, reverse_imports: Dict,
                                  module_to_tests: Dict) -> Set[int]:
    importers = reverse_imports.get(changed_module, [])
    tests = set()
    for importer in importers:
        tests.update(module_to_tests.get(importer, []))
    return tests
```

### Limitations
- Cannot detect dynamic imports (importlib, eval)
- Cannot detect conditional imports (if/try blocks)
- Module-level granularity may over-select

---

## 3. Graph 2: NameRTS Bipartite Graph

### Purpose
Capture symbol-level dependencies through name definitions and usages. Handles Python dynamic features that static call graphs miss.

### Nodes (Two Types)
- **Code Element nodes:** Functions, classes, methods, global variables
  - ID: qualified name (e.g., "sqlglot.parser.parse")
  - Attributes: file, line, type, class context
- **Name nodes:** Identifiers used in the codebase
  - ID: name string (e.g., "parse", "Expression")

### Edges (Two Types)
- **DEFINES edge:** Code Element -> Name (the element defines this name)
- **USES edge:** Code Element -> Name (the element uses this name)

### Representation
```python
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

### Construction
1. Parse all Python files with ast.parse()
2. First pass: extract all definable code elements (FunctionDef, ClassDef, AsyncFunctionDef)
3. Record each element's defined names (function name, class name, assigned variables)
4. Second pass: for each code element, extract all Name and Attribute nodes in Load context
5. Record usage relationships

### Propagation Algorithm
```python
def propagate_name_rts(changed_elements: Set[str], graph: Dict) -> Set[str]:
    ce_graph = graph["code_elements"]
    name_graph = graph["names"]

    # Phase 1: Collect names defined by changed elements
    affected_names = set()
    for ce in changed_elements:
        if ce in ce_graph:
            affected_names.update(ce_graph[ce]["defines"])

    # Phase 2: Find all elements using affected names
    affected_elements = set(changed_elements)
    for name in affected_names:
        if name in name_graph:
            affected_elements.update(name_graph[name]["used_by"])

    # Phase 3: Context-aware pruning
    pruned = context_aware_prune(affected_elements, changed_elements, ce_graph)

    return pruned
```

### Pruning Strategy
```python
def context_aware_prune(affected_elements: Set[str], changed_elements: Set[str],
                        ce_graph: Dict) -> Set[str]:
    pruned = set()
    changed_modules = {get_module(ce) for ce in changed_elements}

    for ce in affected_elements:
        if ce not in ce_graph:
            continue

        ce_module = get_module(ce)
        ce_info = ce_graph[ce]

        # Keep if in same module as changed element
        if ce_module in changed_modules:
            pruned.add(ce)
            continue

        # Keep if element is a test function
        if is_test_function(ce):
            pruned.add(ce)
            continue

        # Keep if element imports any changed module
        if ce_info.get("uses", []):
            for name in ce_info["uses"]:
                if name in changed_modules or name in changed_elements:
                    pruned.add(ce)
                    break

    return pruned
```

### Limitations
- Common names ("parse", "run", "test") cause large cascades
- Pruning without multi-revision traces may be inaccurate
- Name resolution is static; dynamic name binding is missed

---

## 4. Graph 3: Call Graph

### Purpose
Capture function-level caller-callee relationships. Supplementary layer for precision where static resolution succeeds.

### Nodes
- **Function nodes:** Qualified function names (e.g., "sqlglot.parser.parse")

### Edges
- **CALLS edge:** Function A -> Function B (A calls B)

### Representation
```python
{
    "sqlglot.parser.parse": {
        "calls": ["sqlglot.parser.Parser.__init__", "sqlglot.parser.Parser._parse"]
    },
    "tests.test_parser.TestParser.test_parse": {
        "calls": ["sqlglot.parser.parse"]
    }
}
```

### Construction
1. Parse all Python files with ast.parse()
2. For each FunctionDef, traverse its body
3. For each Call node, resolve the function being called
4. Record caller -> callee relationship

### Reverse Reachability Query
```python
def reverse_call_graph(changed_functions: Set[str], call_graph: Dict) -> Set[str]:
    # Build reverse index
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

### Limitations
- Only 49% of call edges detectable for Python (per PyCG)
- Dynamic dispatch (method calls on variables) cannot be resolved
- Decorators and callbacks are often missed
- Never used as primary safety mechanism

---

## 5. Graph 4: Coverage Graph (Implicit)

### Purpose
Map source functions to tests that executed them in the baseline.

### Nodes
- **Function nodes:** Qualified function names
- **Test nodes:** Test IDs (integers)

### Edges
- **EXECUTED_BY edge:** Function -> Test (function was executed by test in baseline)

### Representation
```python
{
    "sqlglot.parser.parse": [1, 5, 10, 15],
    "sqlglot.expressions.Expression.validate": [30, 31, 32]
}
```

### Construction
1. Run pytest with --cov=sqlglot --cov-context=test
2. Process .coverage SQLite database
3. For each function, collect test contexts that executed it
4. Map test context names to test IDs from tests.json

### Query
```python
def query_coverage(changed_functions: Set[str], coverage_map: Dict) -> Set[int]:
    result = set()
    for func in changed_functions:
        if func in coverage_map:
            result.update(coverage_map[func])
    return result
```

### Limitations
- Only captures code paths executed in baseline
- New code paths (new functions, unexecuted branches) are not covered
- Dynamic features not executed in baseline are missed

---

## 6. Graph Comparison Summary

| Graph | Granularity | Strength | Weakness | Safety Role |
|---|---|---|---|---|
| Import | Module | Fast, deterministic | Misses dynamic imports, over-selects | Secondary safety |
| NameRTS | Symbol | Handles Python dynamic features | Common name cascades, pruning risk | Primary Python-specific safety |
| Call | Function | Fine-grained where detectable | 49% complete for Python | Supplementary only |
| Coverage | Function | Most precise for executed code | Misses new/unexecuted paths | Primary precision |

---

## 7. Graph Engine Design

```python
class GraphEngine:
    def __init__(self, maps_dir: str):
        self.coverage_map = load_json(f"{maps_dir}/coverage_map.json")
        self.import_graph = load_json(f"{maps_dir}/import_graph.json")
        self.name_rts_graph = load_json(f"{maps_dir}/name_rts_graph.json")
        self.call_graph = load_json(f"{maps_dir}/call_graph.json")
        self.module_to_tests = build_module_to_tests(self.import_graph)
        self.test_to_number = build_test_to_number_map()

        # Precompute reverse call graph
        self.reverse_call_graph = build_reverse_call_graph(self.call_graph)

    def query_coverage(self, changed_functions: Dict[str, Set[str]]) -> Set[int]:
        result = set()
        for funcs in changed_functions.values():
            for func in funcs:
                result.update(self.coverage_map.get(func, []))
        return result

    def query_import(self, changed_modules: Set[str]) -> Set[int]:
        result = set()
        for module in changed_modules:
            for importer in self.import_graph.get(module, {}).get("importers", []):
                result.update(self.module_to_tests.get(importer, []))
        return result

    def query_name_rts(self, changed_elements: Set[str]) -> Set[int]:
        affected = propagate_name_rts(changed_elements, self.name_rts_graph)
        result = set()
        for ce in affected:
            result.update(self.test_to_number.get(ce, []))
        return result

    def query_call_graph(self, changed_functions: Set[str]) -> Set[int]:
        affected = set(changed_functions)
        for func in changed_functions:
            affected.update(self.reverse_call_graph.get(func, []))
        result = set()
        for func in affected:
            result.update(self.test_to_number.get(func, []))
        return result
```

**Key design decisions:**
- All maps loaded once at initialization and cached
- Reverse call graph precomputed at load time (not per query)
- Module-to-tests mapping precomputed at load time
- All queries are O(1) dictionary lookups plus set unions
