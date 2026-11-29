# Product-Time Boundary

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Purpose

The product-time boundary defines what runs during Docker build time versus what runs at evaluation time. This distinction is critical for compliance, performance, and correctness. Only permitted baseline-derived information can be precomputed at build time.

---

## 2. Build-Time Operations (Docker Build)

### Permitted Operations
- Clone sqlglot repository at pinned commit
- Install Python dependencies (pytest, pytest-cov)
- Run full test suite with coverage recording
- Parse all Python source files (AST analysis)
- Build import graph
- Build NameRTS bipartite graph
- Build call graph
- Build fixture map
- Serialize all maps to JSON
- Calibrate risk thresholds on sample commits

### Build-Time Artifacts
| Artifact | Size | Purpose |
|---|---|---|
| coverage_map.json | 100-500 KB | Function-to-test execution mapping |
| import_graph.json | 50-100 KB | Module import relationships |
| name_rts_graph.json | 200-500 KB | Bipartite code element/name graph |
| call_graph.json | 100-300 KB | Function caller-callee relationships |
| fixture_map.json | 10-50 KB | Test-to-fixture dependencies |
| risk_thresholds.json | < 1 KB | Calibrated risk classification rules |

### Build-Time Constraints
- Must complete within 10 minutes
- Must use only the pinned commit of sqlglot
- Must not access external network (no pip install after initial setup)
- Must not include sample commit answers or patch-specific data

---

## 3. Runtime Operations (Evaluation)

### Permitted Operations
- Read patch files from /patches/
- Read tests.json
- Load precomputed JSON maps from maps/
- Parse patches
- Look up tests in maps
- Run graph propagation algorithms
- Apply risk classification rules
- Assign tests to workers using greedy LPT
- Validate and write results.json

### Runtime Artifacts
| Artifact | Size | Purpose |
|---|---|---|
| results.json | < 100 KB | Selected tests and worker assignments per commit |

### Runtime Constraints
- Must complete within 3 minutes (practice) / 4.5 minutes (final) for 30 commits
- Must use only Python standard library
- Must not access network
- Must not write to /tmp beyond 64 MB
- Must use < 4 GB RAM and 2 CPUs
- Must produce deterministic output

---

## 4. Boundary Diagram

```
+------------------+        +------------------+
|   BUILD TIME     |        |   RUNTIME        |
|   (Docker Build) |        |   (Evaluation)   |
+------------------+        +------------------+
| - Clone repo     |        | - Read patches   |
| - Run tests      |        | - Load maps      |
| - Record coverage|        | - Parse patches  |
| - AST parse      |        | - Select tests   |
| - Build graphs   |        | - Schedule workers|
| - Serialize maps |        | - Validate output|
| - Calibrate risk |        | - Write results  |
+------------------+        +------------------+
         |                            |
         v                            v
+------------------+        +------------------+
|  maps/*.json     |------->|  maps/*.json     |
|  (precomputed)   |        |  (loaded)        |
+------------------+        +------------------+
```

---

## 5. What Is NOT Permitted at Build Time

1. Analyzing evaluation commit patches (not available at build time)
2. Building patch-to-failing-test lookup tables
3. Training ML models on sample commit outcomes
4. Accessing the internet to download additional data
5. Modifying the sqlglot source code
6. Including sample commit answers in any form

---

## 6. What Is NOT Permitted at Runtime

1. Network access
2. Writing files beyond /tmp (64 MB limit)
3. Using non-standard-library dependencies
4. Non-deterministic behavior (randomness, time-dependent logic)
5. Accessing build-time only tools (pytest, pytest-cov)
6. Modifying precomputed maps
