# Architecture A — Conservative Baseline Selector

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. Overview

The simplest safe approach to RWX test selection. Uses file-level coverage maps, import graphs, and fixture maps with conservative dependency expansion. Serves as the minimum viable comparator and the fallback if more complex architectures fail.

---

## 2. Algorithm Design

### A. Patch Parsing
**Input:** `patch.diff` (unified diff format)
**Output:** Set of changed files, changed lines per file
**Algorithm:**
1. Parse diff hunks to extract file paths and changed line ranges
2. For each file, record added/deleted line numbers
3. Return `(changed_files: Set[str], changed_lines: Dict[str, Set[int]])`

**Complexity:** O(patch_size) — linear in diff text length

### B. Coverage Map Lookup
**Input:** Changed files/lines, `coverage_map.json`
**Output:** Set of test numbers selected by coverage
**Algorithm:**
1. Load coverage map: `Dict[filename, Dict[line_number, Set[test_number]]]`
2. For each changed file and line, look up tests in coverage map
3. Union all found test numbers

**Complexity:** O(changed_lines × avg_tests_per_line) — constant-time lookups

### C. Import Graph Reachability
**Input:** Changed files, `import_graph.json`
**Output:** Set of test numbers that import changed modules
**Algorithm:**
1. Build reverse import graph: `Dict[module_name, Set[test_module]]`
2. For each changed file, find its module name
3. Look up tests that import that module
4. Union all found test numbers

**Complexity:** O(changed_modules × avg_importers) — constant-time lookups

### D. Fixture Map Lookup
**Input:** Changed files (especially conftest.py, fixtures), `fixture_map.json`
**Output:** Set of test numbers using affected fixtures
**Algorithm:**
1. If conftest.py or fixture files changed, look up all tests in affected directories
2. Union fixture-affected tests

**Complexity:** O(affected_tests) — constant-time lookup

### E. Conservative Fallback
**Input:** Change characteristics (files changed, lines changed, core module involvement)
**Output:** Additional tests to add (possibly all tests)
**Algorithm:**
1. If parser.py or expressions.py changed: add ALL tests
2. If conftest.py or fixtures changed: add all tests in affected directories
3. If > 5 files changed: add all tests in changed modules
4. If dynamic features detected (eval, dynamic import): add all tests in changed modules

**Complexity:** O(1) — rule-based

### F. Union and Deduplication
**Input:** Tests from coverage, import, fixture, fallback
**Output:** Final selected test set
**Algorithm:**
1. Union all test sets
2. Sort by test number (deterministic output)

**Complexity:** O(n log n) for n selected tests

---

## 3. Data Structures

### coverage_map.json
```json
{
  "sqlglot/parser.py": {
    "42": [1, 5, 10],
    "43": [1, 5],
    "100": [20, 30]
  }
}
```

### import_graph.json
```json
{
  "sqlglot.parser": {
    "importers": ["tests.test_parser", "tests.test_expressions"]
  }
}
```

### fixture_map.json
```json
{
  "conftest.py": {
    "affected_tests": [1, 2, 3, 4, 5]
  }
}
```

---

## 4. Correctness Assumptions

1. Coverage map accurately records which tests executed which lines in the baseline
2. Import graph accurately captures all import relationships
3. Fixture map captures all test-to-fixture dependencies
4. Conservative fallback rules are sufficient for high-risk changes
5. File-level granularity is sufficient (may over-select but should not miss)

---

## 5. Failure Modes

| Failure | Cause | Impact | Mitigation |
|---|---|---|---|
| Missed test | Coverage did not execute the changed line in baseline | 300s penalty | Conservative fallback for core modules |
| Missed test | Import graph missed dynamic import | 300s penalty | Fallback for dynamic feature indicators |
| Missed test | Fixture dependency not captured | 300s penalty | Add all tests when conftest.py changes |
| Over-selection | File-level granularity too coarse | Score inflation | Acceptable vs miss penalty |

---

## 6. Scoring Impact Analysis

**Strengths:**
- Very low CPU overhead: negligible contribution to score
- Very low runtime: < 1 second per commit
- Simple and reliable: low implementation risk
- Fast build time: coverage + import extraction is straightforward

**Weaknesses:**
- File-level over-selection inflates test count significantly
- No symbol-level precision: many unnecessary tests selected
- Expected score: 150–250 seconds (safe but not competitive for first place)

**Verdict:** Viable as fallback and comparator. Not sufficient for first place alone.

---

## 7. Mermaid Data Flow

```mermaid
flowchart LR
    A[patch.diff] --> B[Patch Parser]
    B --> C[Changed Files & Lines]
    C --> D[Coverage Map Lookup]
    C --> E[Import Graph Lookup]
    C --> F[Fixture Map Lookup]
    C --> G[Conservative Fallback]
    D --> H[Union & Deduplicate]
    E --> H
    F --> H
    G --> H
    H --> I[Selected Tests]
    I --> J[Worker Scheduler]
    J --> K[results.json]
```
