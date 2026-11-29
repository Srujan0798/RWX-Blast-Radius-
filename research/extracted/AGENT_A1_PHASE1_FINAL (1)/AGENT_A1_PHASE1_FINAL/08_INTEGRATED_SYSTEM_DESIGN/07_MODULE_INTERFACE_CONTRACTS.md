# Module Interface Contracts

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Purpose

This document defines the precise Python interface signatures for all 10 runtime modules. These contracts ensure that modules can be developed independently and integrated without circular dependencies.

---

## 2. Data Transfer Objects

### ChangeSet
```python
from dataclasses import dataclass
from typing import Set, Dict, List, Optional

@dataclass(frozen=True)
class ChangeSet:
    files: List[str]                    # Changed file paths
    lines: Dict[str, Set[int]]         # file -> changed line numbers
    functions: Dict[str, Set[str]]     # file -> changed function names
    patch_text: str                    # Raw patch content
```

### EnrichedChangeSet
```python
@dataclass(frozen=True)
class EnrichedChangeSet:
    changeset: ChangeSet
    risk_level: str                     # "LOW", "MEDIUM", "HIGH", "CRITICAL"
    core_module_changed: bool
    dynamic_features: bool
    fixture_changed: bool
    num_files: int
    total_lines: int
```

### ImpactResult
```python
@dataclass(frozen=True)
class ImpactResult:
    coverage_tests: Set[int]
    import_tests: Set[int]
    name_rts_tests: Set[int]
    call_graph_tests: Set[int]
```

### TestsMetadata
```python
@dataclass(frozen=True)
class TestInfo:
    duration_ms: int
    module: str

TestsMetadata = Dict[int, TestInfo]   # test_id -> TestInfo
```

### RiskThresholds
```python
@dataclass(frozen=True)
class RiskThresholds:
    critical_files: List[str]
    critical_prefixes: List[str]
    high_min_files: int
    high_min_lines: int
    medium_min_files: int
    medium_min_lines: int
    dynamic_patterns: List[str]
```

### ValidationResult
```python
@dataclass(frozen=True)
class ValidationResult:
    valid: bool
    errors: List[str]
```

---

## 3. Module Interfaces

### M1 — InputValidator
```python
class InputValidator:
    def validate(self, tests_path: str, patches_dir: str, maps_dir: str) -> TestsMetadata:
        """Validate all required inputs exist and are well-formed.

        Args:
            tests_path: Path to tests.json
            patches_dir: Path to patches/ directory
            maps_dir: Path to maps/ directory

        Returns:
            TestsMetadata: loaded test inventory

        Raises:
            FileNotFoundError: if required files are missing
            ValueError: if tests.json is malformed
        """
        ...
```

### M2 — PatchParser
```python
class PatchParser:
    def parse(self, patch_bytes: bytes) -> ChangeSet:
        """Parse a unified diff into a ChangeSet.

        Args:
            patch_bytes: Raw patch file content

        Returns:
            ChangeSet with files, lines, functions, and patch_text

        Raises:
            ValueError: if patch is severely malformed (returns empty ChangeSet instead)
        """
        ...
```

### M3 — ChangeIntelligence
```python
class ChangeIntelligence:
    def __init__(self, risk_thresholds: RiskThresholds, codebase_meta: Dict):
        ...

    def analyze(self, change_set: ChangeSet) -> EnrichedChangeSet:
        """Classify change risk and extract features.

        Args:
            change_set: Parsed patch information

        Returns:
            EnrichedChangeSet with risk level and flags
        """
        ...
```

### M4 — GraphEngine
```python
class GraphEngine:
    def __init__(self, maps_dir: str):
        """Load and cache all precomputed maps.

        Args:
            maps_dir: Directory containing map JSON files
        """
        ...

    def query_coverage(self, changed_functions: Set[str]) -> Set[int]:
        """Query coverage map for tests that executed changed functions."""
        ...

    def query_import(self, changed_modules: Set[str]) -> Set[int]:
        """Query import graph for tests importing changed modules."""
        ...

    def query_name_rts(self, changed_elements: Set[str]) -> Set[int]:
        """Query NameRTS graph for tests affected by changed elements."""
        ...

    def query_call_graph(self, changed_functions: Set[str]) -> Set[int]:
        """Query call graph for tests calling changed functions."""
        ...
```

### M5 — ImpactAnalyzer
```python
class ImpactAnalyzer:
    def __init__(self, graph_engine: GraphEngine):
        ...

    def analyze(self, enriched: EnrichedChangeSet) -> ImpactResult:
        """Propagate change impact through all dependency graphs.

        Args:
            enriched: EnrichedChangeSet with risk classification

        Returns:
            ImpactResult with per-layer candidate test sets
        """
        ...
```

### M6 — TestSelector
```python
class TestSelector:
    def select(self, impact: ImpactResult) -> Set[int]:
        """Fuse per-layer results into a single selected test set.

        Uses monotonic union: all layers add tests, none remove.

        Args:
            impact: ImpactResult from all graph queries

        Returns:
            Set of selected test IDs (before fallback)
        """
        ...
```

### M7 — FallbackEngine
```python
class FallbackEngine:
    def __init__(self, tests_meta: TestsMetadata, graph_engine: GraphEngine):
        ...

    def apply_fallback(self, selected: Set[int], enriched: EnrichedChangeSet) -> Set[int]:
        """Apply conservative fallback based on risk level.

        Args:
            selected: Currently selected test IDs
            enriched: EnrichedChangeSet with risk classification

        Returns:
            Expanded test set after fallback application
        """
        ...
```

### M8 — WorkerScheduler
```python
class WorkerScheduler:
    def schedule(self, selected_tests: Set[int], tests_meta: TestsMetadata,
                 max_workers: int = 8) -> List[List[int]]:
        """Assign selected tests to workers using greedy LPT bin-packing.

        Args:
            selected_tests: Final selected test IDs
            tests_meta: Test duration metadata
            max_workers: Maximum number of workers (default 8)

        Returns:
            List of worker test assignments (non-empty workers only)
        """
        ...
```

### M9 — OutputSerializer
```python
class OutputSerializer:
    def serialize(self, test_ids: List[int], workers: List[List[int]]) -> str:
        """Serialize test selection and worker assignments to JSON.

        Args:
            test_ids: Sorted list of selected test IDs
            workers: List of worker test assignments

        Returns:
            JSON string for one commit line
        """
        ...
```

### M10 — OutputValidator
```python
class OutputValidator:
    def validate(self, test_ids: List[int], workers: List[List[int]],
                 tests_meta: TestsMetadata) -> ValidationResult:
        """Validate output against all 8 competition rules.

        Args:
            test_ids: Selected test IDs
            workers: Worker assignments
            tests_meta: Test metadata for validation

        Returns:
            ValidationResult with valid flag and error list
        """
        ...
```

---

## 4. Main Entry Point

```python
def main():
    """Main entry point for the RWX Blast Radius selector."""
    # M1: Validate inputs
    tests_meta = InputValidator().validate("tests.json", "patches/", "maps/")

    # M4: Load graph engine (cached maps)
    graph = GraphEngine("maps/")

    # M3: Load risk thresholds and codebase metadata
    risk_thresholds = load_risk_thresholds("maps/risk_thresholds.json")
    codebase_meta = load_codebase_metadata("maps/")
    change_intel = ChangeIntelligence(risk_thresholds, codebase_meta)

    # M5, M7: Create analyzers
    impact_analyzer = ImpactAnalyzer(graph)
    fallback_engine = FallbackEngine(tests_meta, graph)

    # M6, M8: Create selector and scheduler
    selector = TestSelector()
    scheduler = WorkerScheduler()

    # M9, M10: Create serializer and validator
    serializer = OutputSerializer()
    validator = OutputValidator()

    results = []
    for patch_file in sorted(os.listdir("patches/")):
        patch_path = os.path.join("patches/", patch_file)
        patch_bytes = open(patch_path, "rb").read()

        # M2: Parse patch
        change_set = PatchParser().parse(patch_bytes)

        # M3: Classify risk
        enriched = change_intel.analyze(change_set)

        # M5: Analyze impact
        impact = impact_analyzer.analyze(enriched)

        # M6: Select tests
        selected = selector.select(impact)

        # M7: Apply fallback
        final_selected = fallback_engine.apply_fallback(selected, enriched)

        # M8: Schedule workers
        workers = scheduler.schedule(final_selected, tests_meta)

        # M10: Validate
        test_ids = sorted(final_selected)
        result = validator.validate(test_ids, workers, tests_meta)
        if not result.valid:
            # Fallback to ALL tests on validation failure
            test_ids = sorted(tests_meta.keys())
            workers = [test_ids]

        # M9: Serialize
        json_line = serializer.serialize(test_ids, workers)
        results.append(json_line)

    # Write results.jsonl
    with open("results.jsonl", "w") as f:
        for line in results:
            f.write(line + "\n")
```

---

## 5. No Circular Dependencies

The module dependency graph is a DAG:
- M1 has no dependencies
- M2 has no dependencies
- M3 depends on M2's output type (ChangeSet)
- M4 has no runtime dependencies (loads maps)
- M5 depends on M3 and M4
- M6 depends on M5
- M7 depends on M3 and M6
- M8 depends on M7
- M9 depends on M8
- M10 depends on M8 and M9

No module calls back to a module that depends on it. All data flows downward through the pipeline.
