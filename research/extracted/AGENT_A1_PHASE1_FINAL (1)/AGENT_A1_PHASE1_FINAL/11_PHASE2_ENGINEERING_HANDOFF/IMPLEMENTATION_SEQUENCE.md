# Implementation Sequence

**Protocol:** P11
**Date:** 2026-11-21
**Agent:** A1
**Phase:** Phase 2 Handoff

---

## 1. Purpose

Define the exact order in which modules must be implemented during Phase 2. Each module has prerequisites, estimated time, acceptance criteria, and validation steps. The sequence is designed to enable incremental testing and early submission.

---

## 2. Implementation Order

### Phase 2.1: Foundation (Hour 0–1)

#### Module: M9 — Output Serializer
**File:** `serializer.py`
**Time:** 10 minutes
**Prerequisites:** None
**Why first:** The simplest module. Produces valid JSON output. Needed for all testing.

**Implementation:**
```python
def serialize_result(test_ids, workers):
    return json.dumps({
        "test_ids": sorted(test_ids),
        "workers": [sorted(w) for w in workers]
    })
```

**Acceptance Criteria:**
- [ ] Produces valid JSON
- [ ] test_ids are sorted integers
- [ ] workers are list of sorted integer lists
- [ ] All test_ids appear in exactly one worker
- [ ] No empty workers

**Validation:**
```bash
python -c "from serializer import serialize_result; print(serialize_result([1,2,3], [[1,2],[3]]))"
```

---

#### Module: M10 — Output Validator
**File:** `validator.py`
**Time:** 20 minutes
**Prerequisites:** None
**Why second:** Needed to validate every output before writing. Critical for submission safety.

**Implementation:** Validate all 8 official rules.

**Acceptance Criteria:**
- [ ] Validates JSON format
- [ ] Validates field names
- [ ] Validates test_ids are integers in tests.json
- [ ] Validates no duplicates
- [ ] Validates workers structure
- [ ] Validates no overlap
- [ ] Validates union equals test_ids
- [ ] Validates at most 8 workers
- [ ] Auto-fixes recoverable errors
- [ ] Falls back to ALL tests on unrecoverable errors

**Validation:**
```bash
python -m pytest tests/test_validator.py -v
```

---

#### Module: M2 — Patch Parser
**File:** `patch_parser.py`
**Time:** 30 minutes
**Prerequisites:** None
**Why third:** Needed to understand what changed in each commit.

**Implementation:**
- Parse unified diff format
- Extract changed files, functions, lines
- Detect new files, renames, deletions
- Detect decorator definitions
- Return ChangeSet dataclass

**Acceptance Criteria:**
- [ ] Parses standard unified diff
- [ ] Extracts file paths correctly
- [ ] Handles renames (if present)
- [ ] Handles new files
- [ ] Handles deletions
- [ ] Extracts changed line numbers
- [ ] Identifies changed functions (with AST help if needed)
- [ ] Detects decorator definition files
- [ ] Gracefully handles malformed patches

**Validation:**
```bash
python -m pytest tests/test_patch_parser.py -v
```

---

#### Module: Loader
**File:** `loader.py`
**Time:** 15 minutes
**Prerequisites:** None
**Why fourth:** Needed by all graph-dependent modules.

**Implementation:**
- Load all JSON map files
- Cache in memory
- Validate schemas
- Handle missing files gracefully

**Acceptance Criteria:**
- [ ] Loads all map files
- [ ] Validates JSON validity
- [ ] Returns structured data
- [ ] Handles missing files with clear error
- [ ] Loads in < 200ms

---

### Phase 2.2: Core Selection (Hour 1–2)

#### Module: M4 — Graph Engine
**File:** `graph_engine.py`
**Time:** 30 minutes
**Prerequisites:** Loader
**Why:** Queries precomputed dependency maps.

**Implementation:**
- Query coverage_map: function -> tests
- Query import_graph: module -> importers
- Query name_index: name -> tests
- Query decorator_map: file -> decorated functions -> tests
- Query class_hierarchy: class -> children -> tests

**Acceptance Criteria:**
- [ ] All query functions return sets of test IDs
- [ ] Handles missing keys gracefully (returns empty set)
- [ ] Query time < 10ms each
- [ ] Correctly uses reverse indexes

---

#### Module: M5 — Impact Analyzer
**File:** `impact_analyzer.py`
**Time:** 20 minutes
**Prerequisites:** M4 (Graph Engine)
**Why:** Propagates changed elements to affected tests.

**Implementation:**
- For each changed function: query coverage, import, name_index, decorator, hierarchy
- For each changed module: query import graph
- Combine all results into ImpactResult

**Acceptance Criteria:**
- [ ] Returns ImpactResult with all layer results
- [ ] Each layer returns a set of test IDs
- [ ] Handles functions not in any map
- [ ] Handles modules with no importers

---

#### Module: M3 — Change Intelligence
**File:** `change_intelligence.py`
**Time:** 20 minutes
**Prerequisites:** M2 (Patch Parser)
**Why:** Classifies risk level of each commit.

**Implementation:**
- Count changed files, lines
- Check for core module changes
- Check for dynamic feature patterns
- Check for decorator file changes
- Check for new files
- Assign risk level: LOW, MEDIUM, HIGH, CRITICAL

**Acceptance Criteria:**
- [ ] Correctly counts files and lines
- [ ] Identifies core modules
- [ ] Detects dynamic patterns
- [ ] Detects decorator files
- [ ] Assigns correct risk levels per thresholds
- [ ] Unit tests pass

---

#### Module: M6 — Test Selector
**File:** `test_selector.py`
**Time:** 15 minutes
**Prerequisites:** M5 (Impact Analyzer)
**Why:** Computes monotonic union of all layer results.

**Implementation:**
```python
def select_tests(impact_result):
    selected = set()
    selected.update(impact_result.coverage_tests)
    selected.update(impact_result.import_tests)
    selected.update(impact_result.name_index_tests)
    selected.update(impact_result.decorator_tests)
    selected.update(impact_result.hierarchy_tests)
    return selected
```

**Acceptance Criteria:**
- [ ] Union includes all layer results
- [ ] No tests are lost
- [ ] Returns set of test IDs
- [ ] Handles empty layer results

---

#### Module: M7 — Fallback Engine
**File:** `fallback_engine.py`
**Time:** 20 minutes
**Prerequisites:** M3 (Change Intelligence), M6 (Test Selector)
**Why:** Adds conservative test selection based on risk.

**Implementation:**
- LOW risk: no fallback (layers only)
- MEDIUM risk: add all tests in changed modules
- HIGH risk: add all tests in changed modules and their dependencies
- CRITICAL risk: add ALL tests

**Acceptance Criteria:**
- [ ] Correctly applies thresholds
- [ ] Module-level fallback adds correct tests
- [ ] Full-suite fallback adds all tests
- [ ] Does not duplicate tests already selected
- [ ] Unit tests for each risk level

---

### Phase 2.3: Scheduling and Integration (Hour 2–3)

#### Module: M8 — Worker Scheduler
**File:** `scheduler.py`
**Time:** 15 minutes
**Prerequisites:** None (uses tests.json durations)
**Why:** Assigns selected tests to workers.

**Implementation (Fixed 1-Worker Default):**
```python
def schedule_tests(test_ids, tests_meta):
    return [sorted(test_ids)]
```

**Conditional Enhancement (if E16 proves value):**
```python
def schedule_tests_dynamic(test_ids, tests_meta):
    # Greedy LPT with dynamic worker count
    ...
```

**Acceptance Criteria:**
- [ ] Fixed 1-worker: all tests in one worker
- [ ] Dynamic LPT: optimal worker count selected
- [ ] No empty workers
- [ ] No overlapping tests
- [ ] All test_ids assigned

---

#### Module: selector.py (Main Integration)
**File:** `selector.py`
**Time:** 30 minutes
**Prerequisites:** ALL other modules
**Why:** Orchestrates the entire pipeline.

**Implementation:**
```python
def main():
    # 1. Load maps
    # 2. Load tests.json
    # 3. For each patch:
    #    a. Parse patch
    #    b. Classify risk
    #    c. Query graphs
    #    d. Select tests
    #    e. Apply fallback
    #    f. Schedule workers
    #    g. Validate output
    #    h. Serialize and print
```

**Acceptance Criteria:**
- [ ] Runs on all 30 sample commits
- [ ] Produces valid results.jsonl
- [ ] Completes in < 10 seconds
- [ ] No crashes
- [ ] Deterministic output

---

### Phase 2.4: Build Scripts (Hour 2–3, parallel with integration)

#### Build Script: coverage_map
**File:** `build_scripts/build_coverage_map.py`
**Time:** 20 minutes
**Prerequisites:** sqlglot repo, pytest, pytest-cov

**Implementation:**
- Run pytest with dynamic contexts
- Parse coverage JSON
- Build function -> [test_id] mapping

---

#### Build Script: import_graph
**File:** `build_scripts/build_import_graph.py`
**Time:** 15 minutes
**Prerequisites:** sqlglot repo

**Implementation:**
- Parse all Python files with ast
- Extract Import and ImportFrom nodes
- Build module -> [imported_module] mapping
- Build reverse index: module -> [importer_module]

---

#### Build Script: name_index
**File:** `build_scripts/build_name_index.py`
**Time:** 15 minutes
**Prerequisites:** sqlglot repo, tests.json

**Implementation:**
- Parse all test files with ast
- Extract Name and Attribute nodes in Load context
- Build name -> [test_id] mapping
- Filter built-in names

---

#### Build Script: decorator_map
**File:** `build_scripts/build_decorator_map.py`
**Time:** 15 minutes
**Prerequisites:** sqlglot repo

**Implementation:**
- Parse all Python files with ast
- Find Decorator nodes on FunctionDef, ClassDef, AsyncFunctionDef
- Map decorator-defining file -> [decorated_function]
- Map decorated_function -> [test_id] via coverage_map

---

#### Build Script: class_hierarchy
**File:** `build_scripts/build_class_hierarchy.py`
**Time:** 15 minutes
**Prerequisites:** sqlglot repo

**Implementation:**
- Parse all Python files with ast
- Extract ClassDef bases
- Build parent -> [children] mapping
- Build child -> [parents] mapping

---

#### Build Script: fixture_map
**File:** `build_scripts/build_fixture_map.py`
**Time:** 10 minutes
**Prerequisites:** sqlglot repo, tests.json

**Implementation:**
- Parse conftest.py and test files
- Extract fixture definitions
- Map fixture -> [test_id] for tests that use the fixture

---

#### Build Script: calibrate_thresholds
**File:** `build_scripts/calibrate_thresholds.py`
**Time:** 20 minutes
**Prerequisites:** Sample commit analysis

**Implementation:**
- Analyze 30 sample patches
- Compute change features (file count, line count, core module flags)
- Calibrate risk thresholds to achieve zero misses
- Output risk_thresholds.json

---

### Phase 2.5: Build and Validate Maps (Hour 3–4)

#### Step 1: Run All Build Scripts
```bash
./build_scripts/build_all_maps.sh
```

#### Step 2: Validate Maps
```bash
python build_scripts/validate_maps.py
```

#### Step 3: Commit Maps
```bash
git add maps/
git commit -m "Add precomputed dependency maps"
```

---

## 3. Implementation Dependency Graph

```
M9 (Serializer)     M10 (Validator)
      |                    |
      +---------+----------+
                |
          selector.py (Main)
                |
    +-----+-----+-----+-----+
    |     |     |     |     |
   M2    M3    M7    M8   Loader
(Patch) (Risk) (Fall)(Sched) |
    |     |     |            |
    +-----+-----+------------+
          |
         M5 (Impact)
          |
         M4 (Graph Engine)
          |
         M6 (Selector)
```

---

## 4. Critical Path

The shortest path to a working selector:

1. M9 (Serializer) — 10 min
2. M10 (Validator) — 20 min
3. M2 (Patch Parser) — 30 min
4. Loader — 15 min
5. M4 (Graph Engine) — 30 min
6. M5 (Impact Analyzer) — 20 min
7. M3 (Change Intelligence) — 20 min
8. M6 (Test Selector) — 15 min
9. M7 (Fallback Engine) — 20 min
10. M8 (Scheduler) — 15 min
11. selector.py (Integration) — 30 min

**Sequential critical path: ~245 minutes = ~4 hours**

**With parallelization (3 developers):**
- Developer 1: M9, M10, M2, M3 (80 min)
- Developer 2: Loader, M4, M5, M6 (85 min)
- Developer 3: M7, M8, selector.py integration (65 min)
- All together: Build scripts (60 min parallel)

**Realistic timeline: 2.5–3 hours to working selector**

---

## 5. Module Acceptance Criteria Summary

| Module | File | Time | Key Acceptance Test |
|---|---|---|---|
| M9 Serializer | serializer.py | 10m | Produces valid JSON |
| M10 Validator | validator.py | 20m | Catches all 8 invalid cases |
| M2 Patch Parser | patch_parser.py | 30m | Parses all 30 sample patches |
| Loader | loader.py | 15m | Loads all maps < 200ms |
| M4 Graph Engine | graph_engine.py | 30m | All queries return correct test sets |
| M5 Impact Analyzer | impact_analyzer.py | 20m | Combines all layers correctly |
| M3 Change Intelligence | change_intelligence.py | 20m | Correct risk classification |
| M6 Test Selector | test_selector.py | 15m | Monotonic union, no lost tests |
| M7 Fallback Engine | fallback_engine.py | 20m | Correct fallback per risk level |
| M8 Scheduler | scheduler.py | 15m | Valid worker assignment |
| Main | selector.py | 30m | End-to-end on 30 commits |
