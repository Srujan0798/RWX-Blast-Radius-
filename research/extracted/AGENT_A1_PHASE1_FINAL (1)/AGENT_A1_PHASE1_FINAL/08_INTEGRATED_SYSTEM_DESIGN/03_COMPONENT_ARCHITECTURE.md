# Component Architecture

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Module Overview

The runtime engine consists of 10 modules. Each module has a single responsibility, well-defined inputs and outputs, and no circular dependencies.

---

## 2. Module Specifications

### M1 — Input and Environment Validator

**Responsibility:** Validate that all required input files exist, are readable, and are well-formed before processing begins.

**Inputs:**
- `tests.json` path
- `patches/` directory path
- `maps/` directory path

**Outputs:**
- `ValidatedContext` object containing loaded tests metadata and map file paths
- Or fatal error with diagnostic message

**Python Interface:**
```python
class InputValidator:
    def validate(self, tests_path: str, patches_dir: str, maps_dir: str) -> ValidatedContext:
        ...
```

**Error Behaviour:**
- Missing tests.json: fatal error, exit with non-zero code
- Missing patches: fatal error
- Missing maps: fatal error (maps are required for operation)
- Malformed tests.json: fatal error with parse error details
- Empty patch directory: warning, produce empty results

**Performance:** O(1) file existence checks + O(n) tests.json parsing.

---

### M2 — Patch Parser

**Responsibility:** Parse unified diff files to extract changed files, changed lines, and changed symbols.

**Inputs:**
- Patch file bytes (unified diff format)

**Outputs:**
- `ChangeSet` object: {files, lines, functions, patch_text}

**Python Interface:**
```python
class PatchParser:
    def parse(self, patch_bytes: bytes) -> ChangeSet:
        ...
```

**Error Behaviour:**
- Malformed diff: return empty ChangeSet (no tests selected — safe fallback)
- Binary file diff: skip, log warning
- Rename detection: track old and new file names

**Performance:** O(patch_size) linear scan.

---

### M3 — Change Intelligence Engine

**Responsibility:** Classify the type and risk level of a change based on the ChangeSet and codebase metadata.

**Inputs:**
- `ChangeSet` from M2
- `CodebaseMetadata` (module list, core module list, fixture files)

**Outputs:**
- `EnrichedChangeSet` with risk level, dynamic feature flags, core module flags

**Python Interface:**
```python
class ChangeIntelligence:
    def analyze(self, change_set: ChangeSet, metadata: CodebaseMetadata) -> EnrichedChangeSet:
        ...
```

**Error Behaviour:**
- Any error during analysis: default to HIGH risk (safe fallback)

**Performance:** O(1) rule-based classification.

---

### M4 — Dependency and Graph Engine

**Responsibility:** Load precomputed dependency maps and answer reachability queries.

**Inputs:**
- Map directory path
- Query type (coverage, import, name_rts, call)
- Query parameters (changed files, changed functions, changed names)

**Outputs:**
- `GraphQueryResult` containing sets of candidate test IDs per query type

**Python Interface:**
```python
class GraphEngine:
    def __init__(self, maps_dir: str):
        ...

    def query_coverage(self, changed_functions: Set[str]) -> Set[int]:
        ...

    def query_import(self, changed_modules: Set[str]) -> Set[int]:
        ...

    def query_name_rts(self, changed_elements: Set[str]) -> Set[int]:
        ...

    def query_call_graph(self, changed_functions: Set[str]) -> Set[int]:
        ...
```

**Error Behaviour:**
- Missing map file: skip that layer, log warning, continue with remaining layers
- Corrupt map file: skip layer, log warning

**Performance:** O(1) dictionary lookups per query. Maps loaded once and cached.

---

### M5 — Impact Analysis Engine

**Responsibility:** Propagate change impact through dependency graphs and produce per-layer candidate test sets.

**Inputs:**
- `EnrichedChangeSet` from M3
- `GraphEngine` instance from M4

**Outputs:**
- `ImpactResult` containing:
  - `coverage_tests: Set[int]`
  - `import_tests: Set[int]`
  - `name_rts_tests: Set[int]`
  - `call_graph_tests: Set[int]`

**Python Interface:**
```python
class ImpactAnalyzer:
    def analyze(self, enriched: EnrichedChangeSet, graph: GraphEngine) -> ImpactResult:
        ...
```

**Error Behaviour:**
- Graph query failure for one layer: skip that layer, continue with others
- Total failure: return empty sets (fallback in M7 will handle)

**Performance:** O(|changed_functions| × avg_tests_per_function) for coverage + similar for other layers.

---

### M6 — Test Selection Engine

**Responsibility:** Fuse per-layer candidate sets into a final selected test set, deduplicate, and sort.

**Inputs:**
- `ImpactResult` from M5
- `RiskLevel` from M3

**Outputs:**
- `SelectedTests: Set[int]` — final deduplicated test set before fallback

**Python Interface:**
```python
class TestSelector:
    def select(self, impact: ImpactResult) -> Set[int]:
        ...  # Monotonic union of all layers
```

**Error Behaviour:**
- Empty impact result: return empty set (M7 fallback will add tests if needed)

**Performance:** O(n) set union where n is total candidate tests across all layers.

---

### M7 — Risk and Fallback Engine

**Responsibility:** Apply conservative fallback based on risk classification to ensure zero misses.

**Inputs:**
- `SelectedTests` from M6
- `EnrichedChangeSet` from M3
- `tests.json` metadata (for module-to-test mapping)
- `RiskThresholds` from maps

**Outputs:**
- `FinalSelectedTests: Set[int]` — selected tests after fallback expansion

**Python Interface:**
```python
class FallbackEngine:
    def apply_fallback(self, selected: Set[int], enriched: EnrichedChangeSet,
                       tests_meta: TestsMetadata, thresholds: RiskThresholds) -> Set[int]:
        ...
```

**Error Behaviour:**
- Any error: return ALL tests (safest possible fallback)

**Performance:** O(1) for risk check + O(module_tests) for fallback addition.

---

### M8 — Worker Scheduler

**Responsibility:** Assign selected tests to workers using greedy LPT bin-packing with dynamic worker count selection.

**Inputs:**
- `FinalSelectedTests` from M7
- `TestsMetadata` (durations per test)
- `max_workers = 8`

**Outputs:**
- `WorkerAssignments: List[List[int]]` — non-empty worker test lists

**Python Interface:**
```python
class WorkerScheduler:
    def schedule(self, selected_tests: Set[int], tests_meta: TestsMetadata,
                 max_workers: int = 8) -> List[List[int]]:
        ...
```

**Error Behaviour:**
- Empty selected tests: return empty worker list
- Single test: return [[test_id]]

**Performance:** O(w × n log n) where w <= 8, n = |selected_tests|.

---

### M9 — Output Serializer

**Responsibility:** Produce one valid JSON line per commit in the exact format required by the evaluator.

**Inputs:**
- `FinalSelectedTests` from M7
- `WorkerAssignments` from M8

**Outputs:**
- JSON string: `{"test_ids": [...], "workers": [[...], [...]]}`

**Python Interface:**
```python
class OutputSerializer:
    def serialize(self, test_ids: List[int], workers: List[List[int]]) -> str:
        ...
```

**Error Behaviour:**
- Any serialization error: raise exception (caught by M10)

**Performance:** O(n) where n = |selected_tests|.

---

### M10 — Internal Validation and Error Control

**Responsibility:** Validate all intermediate and final outputs against competition rules.

**Inputs:**
- `test_ids: List[int]`
- `workers: List[List[int]]`
- `tests_meta: TestsMetadata`

**Outputs:**
- `ValidationResult: {valid: bool, errors: List[str]}`

**Python Interface:**
```python
class OutputValidator:
    def validate(self, test_ids: List[int], workers: List[List[int]],
                 tests_meta: TestsMetadata) -> ValidationResult:
        ...
```

**Validation Rules:**
1. test_ids is a list
2. All test_ids are valid integers present in tests.json
3. No duplicate test_ids
4. workers is a list of lists
5. Each worker's tests are a subset of test_ids
6. Union of all workers equals test_ids
7. Workers are non-overlapping
8. At most 8 workers

**Error Behaviour:**
- Validation fails: if possible, fix automatically (e.g., deduplicate, sort). If not, fall back to ALL tests.

**Performance:** O(n + w) where n = |test_ids|, w = number of workers.

---

## 3. Module Dependency Graph

```
M1 (Input Validator)
  |
  v
M2 (Patch Parser) --> M3 (Change Intelligence)
  |                         |
  v                         v
M4 (Graph Engine) <--- M5 (Impact Analysis)
  |                         |
  +----------+--------------+
             |
             v
        M6 (Test Selection) --> M7 (Risk & Fallback)
                                      |
                                      v
                                M8 (Worker Scheduler)
                                      |
                                      v
                                M9 (Output Serializer)
                                      |
                                      v
                                M10 (Validation)
```

**No circular dependencies.** All dependencies flow downward. M4 is loaded once and shared across all commits. M10 can trigger fallback to ALL tests if validation fails.

---

## 4. Module Ownership

| Module | Primary Owner | Secondary | File |
|---|---|---|---|
| M1 | A7 (System) | A4 (Impl) | validator_input.py |
| M2 | A4 (Impl) | A5 (Debug) | patch_parser.py |
| M3 | A6 (Orchestration) | A4 (Impl) | change_intelligence.py |
| M4 | A4 (Impl) | A5 (Debug) | graph_engine.py |
| M5 | A4 (Impl) | A6 (Orchestration) | impact_analyzer.py |
| M6 | A4 (Impl) | A6 (Orchestration) | test_selector.py |
| M7 | A6 (Orchestration) | A4 (Impl) | fallback_engine.py |
| M8 | A6 (Orchestration) | A4 (Impl) | scheduler.py |
| M9 | A4 (Impl) | A7 (System) | serializer.py |
| M10 | A7 (System) | A4 (Impl) | validator_output.py |
