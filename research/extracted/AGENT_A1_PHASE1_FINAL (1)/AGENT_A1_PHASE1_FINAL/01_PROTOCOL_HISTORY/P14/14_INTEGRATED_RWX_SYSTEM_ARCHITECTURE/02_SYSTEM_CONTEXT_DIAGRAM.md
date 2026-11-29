# System Context Diagram

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. System Boundary

The RWX Blast Radius selector is a single Python program that runs inside a Docker container during evaluation. It reads patch files and a test inventory, selects tests, assigns them to workers, and writes JSON output.

```
+---------------------+        +---------------------+
|   COMPETITION       |        |   DOCKER RUNTIME    |
|   ENVIRONMENT       |        |   (2 CPU, 4 GB)     |
+---------------------+        +---------------------+
         |                              |
         |  patches/*.diff              |
         |  tests.json                  |
         |  maps/*.json                 |
         v                              v
+---------------------+        +---------------------+
|   INPUT FILES       |------->|   RWX SELECTOR      |
|   (read-only)       |        |   (Python 3, stdlib)|
+---------------------+        +---------------------+
         ^                              |
         |                              |  results.jsonl
         |                              v
         |                     +---------------------+
         |                     |   OUTPUT FILE       |
         |                     |   (stdout or file)  |
         |                     +---------------------+
         |                              |
         +------------------------------+
                    EVALUATOR
```

---

## 2. Build-Time vs Runtime Boundary

```
+-------------------------------------------------------------+
|                      BUILD TIME                              |
|                  (Docker build, ~10 min)                     |
+-------------------------------------------------------------+
|  1. Clone sqlglot at pinned commit                          |
|  2. Install pytest, pytest-cov                              |
|  3. Run full test suite with coverage                       |
|  4. Parse all Python source files (AST)                     |
|  5. Build import graph                                      |
|  6. Build NameRTS bipartite graph                           |
|  7. Build call graph                                        |
|  8. Build fixture map                                       |
|  9. Calibrate risk thresholds                               |
|  10. Serialize all maps to JSON                             |
|                                                             |
|  OUTPUT: maps/coverage_map.json                            |
|          maps/import_graph.json                            |
|          maps/name_rts_graph.json                          |
|          maps/call_graph.json                              |
|          maps/fixture_map.json                             |
|          maps/risk_thresholds.json                         |
+-------------------------------------------------------------+
                              |
                              v
+-------------------------------------------------------------+
|                      RUNTIME                                 |
|              (Evaluation, 3-4.5 min for 30 commits)         |
+-------------------------------------------------------------+
|  FOR EACH COMMIT:                                           |
|    1. Load maps (cached after first commit)                   |
|    2. Parse patch -> ChangeSet                              |
|    3. Classify risk -> RiskLevel                            |
|    4. Query graphs -> per-layer test candidates             |
|    5. Union candidates -> SelectedTests                     |
|    6. Apply fallback -> FinalSelectedTests                  |
|    7. Schedule workers -> WorkerAssignments                 |
|    8. Validate output -> Valid JSON                         |
|    9. Write results.jsonl line                              |
+-------------------------------------------------------------+
```

---

## 3. Module Interaction Diagram

```
+-------------+     +-------------+     +-------------+
|   M1 Input  |---->|   M2 Patch  |---->|   M3 Change |
|  Validator  |     |   Parser    |     | Intelligence|
+-------------+     +-------------+     +------+------+
                                               |
+-------------+     +-------------+     +------v------+
|   M9 Output |<----|   M8 Worker |<----|   M6 Test   |
|  Serializer |     |  Scheduler  |     |  Selection  |
+------+------+     +-------------+     +------+------+
       ^                                       ^
       |         +-------------+               |
       +---------|  M10 Valid- |<--------------+
                 |   ation     |
                 +-------------+

+-------------+     +-------------+     +-------------+
|   M4 Graph  |<----|   M5 Impact |<----|   M7 Risk & |
|   Engine    |     |   Analysis  |     |   Fallback  |
+-------------+     +-------------+     +-------------+
       ^
       |
+------+------+------+------+------+
| maps/coverage_map.json          |
| maps/import_graph.json          |
| maps/name_rts_graph.json        |
| maps/call_graph.json            |
| maps/fixture_map.json           |
| maps/risk_thresholds.json       |
+----------------------------------+
```

---

## 4. Data Flow Summary

### Per-Commit Data Flow

```
Input: patch.diff + tests.json + maps/*.json
  |
  v
[M1] Validate inputs exist and are well-formed
  |
  v
[M2] Parse patch -> ChangeSet {files, lines, functions, patch_text}
  |
  v
[M3] Classify change -> RiskLevel {LOW, MEDIUM, HIGH, CRITICAL}
  |
  +---> [M4] Query coverage map -> Set[test_ids]
  +---> [M4] Query import graph -> Set[test_ids]
  +---> [M4] Query NameRTS graph -> Set[test_ids]
  +---> [M4] Query call graph -> Set[test_ids]
  |
  v
[M5] Union all layer results -> candidate_tests: Set[test_id]
  |
  v
[M7] Apply fallback based on RiskLevel
     LOW:     no change
     MEDIUM:  add all tests in changed modules
     HIGH:    add all tests in changed modules
     CRITICAL: add ALL tests
  |
  v
[M6] Deduplicate and sort -> final_tests: List[test_id]
  |
  v
[M8] Schedule workers (greedy LPT, dynamic count)
     -> workers: List[List[test_id]]
  |
  v
[M10] Validate output against 8 rules
  |
  v
[M9] Serialize to JSON line
  |
  v
Output: {"test_ids": [...], "workers": [[...], [...]]}
```

---

## 5. External Interfaces

### Input Interface (Competition -> Selector)

| File | Format | Content | Required |
|---|---|---|---|
| patches/*.diff | Unified diff text | One patch per commit | Yes |
| tests.json | JSON | Test inventory with durations | Yes |
| maps/*.json | JSON | Precomputed dependency maps | Yes (generated at build) |

### Output Interface (Selector -> Evaluator)

| File | Format | Content |
|---|---|---|
| results.jsonl | JSON Lines | One line per commit: {test_ids, workers} |

### Build-Time Interface (Build Script -> Maps)

| Artifact | Source | Generation Method |
|---|---|---|
| coverage_map.json | pytest-cov .coverage DB | Process dynamic contexts |
| import_graph.json | AST of all .py files | Extract Import/ImportFrom nodes |
| name_rts_graph.json | AST of all .py files | Extract code elements and names |
| call_graph.json | AST of all .py files | Extract Call nodes |
| fixture_map.json | conftest.py + test files | AST analysis of fixtures |
| risk_thresholds.json | 30 sample commits | Heuristic calibration |
