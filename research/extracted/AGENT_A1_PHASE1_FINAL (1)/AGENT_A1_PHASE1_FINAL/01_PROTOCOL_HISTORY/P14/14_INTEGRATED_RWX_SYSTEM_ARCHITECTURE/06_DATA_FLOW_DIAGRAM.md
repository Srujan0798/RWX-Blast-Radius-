# Data Flow Diagram

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Build-Time Data Flow

```
+---------------+     +------------------+     +---------------------+
| sqlglot repo  |---->| AST Parse (.py)  |---->| import_graph.json   |
| (pinned)      |     | (all files)      |     | (module -> tests)   |
+---------------+     +------------------+     +---------------------+
        |             +------------------+     +---------------------+
        |------------>| Name Extraction  |---->| name_rts_graph.json |
        |             | (code elements,  |     | (bipartite graph)   |
        |             |  names, edges)   |     +---------------------+
        |             +------------------+     +---------------------+
        |------------>| Call Extraction  |---->| call_graph.json     |
        |             | (Call nodes)     |     | (caller -> callee)  |
        |             +------------------+     +---------------------+
        |
        |             +------------------+     +---------------------+
        |------------>| pytest --cov       |---->| .coverage DB        |
        |             | (full test suite)  |     | (SQLite)            |
        |             +------------------+     +---------------------+
        |                                              |
        |             +------------------+             |
        |------------>| Fixture Analysis |-------------|
        |             | (conftest.py)    |             |
        |             +------------------+             |
        |                                              v
        |             +------------------+     +---------------------+
        |------------>| Risk Calibration |---->| risk_thresholds.json|
        |             | (30 samples)     |     | (calibrated rules)  |
        |             +------------------+     +---------------------+
        |                                              ^
        |             +------------------+             |
        +------------>| Coverage Process |-------------+
                      | (.coverage ->    |
                      |  coverage_map)     |
                      +------------------+     +---------------------+
                                               | fixture_map.json    |
                                               +---------------------+
```

---

## 2. Runtime Data Flow (Per Commit)

```
+-------------+
| patch.diff  |
+------+------+
       |
       v
+-------------+     +------------------+
| M2 Parse    |---->| ChangeSet        |
|   Patch     |     | {files, lines,   |
+-------------+     |  functions, text}|
       |            +--------+---------+
       |                     |
       v                     v
+-------------+     +------------------+
| M3 Risk     |     | M4 Graph Engine  |
|  Classify   |     | (loaded maps)    |
+------+------+     +--------+---------+
       |                     |
       |   +-----------------+-----------------+
       |   |                 |                 |
       |   v                 v                 v
       | +--------+    +----------+     +------------+
       | |Coverage|    | Import   |     | NameRTS    |
       | |Lookup  |    | Graph    |     | Propagation|
       | +---+----+    +----+-----+     +------+-----+
       |     |              |                   |
       |     |    +--------+---------+         |
       |     +--->| M5 Impact        |<--------+
       |          |  Analysis        |
       |          |  (union all)     |
       |          +--------+---------+
       |                   |
       v                   v
+-------------+     +------------------+
| M7 Fallback |<----| SelectedTests    |
|   Engine    |     | (before fallback)|
+------+------+     +------------------+
       |
       v
+------------------+     +------------------+
| FinalSelected    |---->| M8 Worker        |
|   Tests          |     |   Scheduler      |
+------------------+     +--------+---------+
                                  |
                                  v
+------------------+     +------------------+
| M10 Validation   |<----| WorkerAssignments|
|                  |     +--------+---------+
+------------------+              |
       |                          v
       |                   +------------------+
       +------------------>| M9 Serializer    |
                           |   -> JSON line   |
                           +------------------+
```

---

## 3. Map Loading Data Flow

```
+---------------+     +------------------+     +------------------+
| maps/*.json   |---->| Load at Startup  |---->| _MAPS_CACHE      |
| (precomputed) |     | (first commit)   |     | (dict in memory) |
+---------------+     +------------------+     +--------+---------+
                                                        |
                                          +-------------+-------------+
                                          |             |             |
                                          v             v             v
                                    +---------+  +---------+  +---------+
                                    |Coverage |  | Import  |  |NameRTS  |
                                    | Map     |  | Graph   |  | Graph   |
                                    +---------+  +---------+  +---------+
```

All maps are loaded once at startup and reused for all 30 commits. No reloading between commits.
