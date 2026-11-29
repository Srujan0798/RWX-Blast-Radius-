# Build-Time Pipeline

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Purpose

The build-time pipeline runs during Docker build (10-minute limit) and generates all precomputed dependency maps from the sqlglot baseline codebase. These maps are the foundation of the runtime selector.

---

## 2. Build Pipeline Stages

### Stage 1: Environment Setup (0-1 min)
**Inputs:** Dockerfile, requirements-build.txt
**Outputs:** Python environment with pytest, pytest-cov, pytest-xdist
**Steps:**
1. Install Python 3.11+
2. pip install pytest pytest-cov pytest-xdist
3. Clone sqlglot at pinned commit (eb11aec4be8cb2122afe713a4816662c3f0fb2fa)

---

### Stage 2: Coverage Recording (5-8 min) — CRITICAL PATH
**Inputs:** sqlglot source, test suite
**Outputs:** .coverage database file
**Steps:**
1. cd sqlglot && pytest --cov=sqlglot --cov-context=test -n 4
2. Coverage is recorded with per-test dynamic contexts
3. .coverage SQLite database is generated

**Risk:** This is the longest stage. If it exceeds 8 minutes, the total build may exceed 10 minutes.
**Mitigation:**
- Use pytest-xdist with 4 workers (max available during build)
- Function-level coverage (not line-level) for speed
- If still too slow, pre-build .coverage locally and copy into Docker context

---

### Stage 3: Coverage Map Processing (1-2 min)
**Inputs:** .coverage database
**Outputs:** maps/coverage_map.json
**Steps:**
1. Read .coverage database (SQLite)
2. Extract function-to-test execution mapping
3. For each function, record which tests executed it
4. Serialize to compact JSON

**Data Structure:**
```json
{
  "sqlglot.parser.parse": [1, 5, 10, 15],
  "sqlglot.expressions.Expression.validate": [30, 31, 32]
}
```

---

### Stage 4: AST Parsing — Import Graph (1-2 min)
**Inputs:** All Python source files in sqlglot
**Outputs:** maps/import_graph.json
**Steps:**
1. Find all .py files
2. Parse each file with ast.parse()
3. Extract Import and ImportFrom nodes
4. Build reverse mapping: module -> importers
5. Serialize to JSON

**Data Structure:**
```json
{
  "sqlglot.parser": {
    "importers": ["tests.test_parser", "tests.test_transpile"]
  }
}
```

---

### Stage 5: AST Parsing — NameRTS Graph (2-3 min)
**Inputs:** All Python source files in sqlglot
**Outputs:** maps/name_rts_graph.json
**Steps:**
1. Parse each .py file with ast.parse()
2. First pass: extract all code elements (functions, classes, methods)
3. Record defining file, line, type, class context
4. Second pass: extract all name definitions
5. Third pass: extract all name usages
6. Build bipartite graph: code_elements and names with DEFINES/USES edges
7. Serialize to JSON

---

### Stage 6: AST Parsing — Call Graph (1-2 min)
**Inputs:** All Python source files in sqlglot
**Outputs:** maps/call_graph.json
**Steps:**
1. Parse each .py file with ast.parse()
2. For each function, extract Call nodes
3. Resolve callee names where possible
4. Build caller -> callee mapping
5. Serialize to JSON

---

### Stage 7: Fixture Map Construction (30 sec - 1 min)
**Inputs:** conftest.py, test files
**Outputs:** maps/fixture_map.json
**Steps:**
1. Find all conftest.py files
2. Parse test files to identify fixtures used
3. Map fixture files to affected test directories
4. Serialize to JSON

---

### Stage 8: Risk Threshold Calibration (30 sec - 1 min)
**Inputs:** 30 sample commits (patches and answers), all maps from previous stages
**Outputs:** maps/risk_thresholds.json
**Steps:**
1. For each sample commit, extract change features
2. Test different threshold configurations
3. Find most aggressive thresholds achieving zero misses
4. Cross-validate on held-out samples
5. Serialize threshold rules to JSON

---

### Stage 9: Validation and Packaging (30 sec)
**Inputs:** All generated maps
**Outputs:** Validated map set, Docker image
**Steps:**
1. Verify all map files exist and are valid JSON
2. Check file sizes are within limits (< 20 MB total)
3. Run a quick smoke test: load all maps, verify structure
4. Package maps into Docker image

---

## 3. Build Pipeline Timing Budget

| Stage | Estimated Time | Cumulative | Risk Level |
|---|---|---|---|
| 1. Environment Setup | 30-60 sec | 0.5-1 min | LOW |
| 2. Coverage Recording | 5-8 min | 5.5-9 min | HIGH |
| 3. Coverage Processing | 1-2 min | 6.5-11 min | MEDIUM |
| 4. Import Graph | 1-2 min | 7.5-13 min | LOW |
| 5. NameRTS Graph | 2-3 min | 9.5-16 min | MEDIUM |
| 6. Call Graph | 1-2 min | 10.5-18 min | LOW |
| 7. Fixture Map | 30-60 sec | 11-19 min | LOW |
| 8. Risk Calibration | 30-60 sec | 11.5-20 min | LOW |
| 9. Validation | 30 sec | 12-20.5 min | LOW |

**Total sequential time: 12-20.5 minutes** — This EXCEEDS the 10-minute limit.

**Solution: Parallelization and Pre-building**

### Parallel Build Strategy

Stages 3-8 can run in parallel after Stage 2 (coverage recording) completes. With parallelization:
- Stage 1: 1 min
- Stage 2: 8 min (critical path)
- Stage 3-8 (parallel): 3 min (NameRTS is longest)
- Stage 9: 30 sec
- **Total: ~12.5 minutes** — Still exceeds 10 minutes.

### Solution: Pre-build Maps Locally

**Recommended approach:**
1. Build all maps on the local development machine (not in Docker)
2. Commit the generated map files to the repository
3. Docker build simply copies the pre-built maps (Stage 1 + copy = 1-2 minutes)
4. This is COMPLIANT because maps are derived from the baseline codebase only

**Build script for local pre-build:**
```bash
#!/bin/bash
# build_maps.sh — Run locally, not in Docker

# 1. Setup
pip install pytest pytest-cov pytest-xdist

# 2. Coverage
cd sqlglot
pytest --cov=sqlglot --cov-context=test -n 4
cd ..

# 3-8. Build all maps
python build_coverage_map.py
python build_import_graph.py
python build_name_rts_graph.py
python build_call_graph.py
python build_fixture_map.py
python calibrate_risk_thresholds.py

# 9. Validate
python validate_maps.py
```

**This reduces Docker build time from 12+ minutes to 1-2 minutes.**

---

## 4. Build Artifacts Summary

| Artifact | Generator | Size | Consumer |
|---|---|---|---|
| maps/coverage_map.json | build_coverage_map.py | 100-500 KB | M5 (Impact Analysis) |
| maps/import_graph.json | build_import_graph.py | 50-100 KB | M5 (Impact Analysis) |
| maps/name_rts_graph.json | build_name_rts_graph.py | 200-500 KB | M4 (Graph Engine) |
| maps/call_graph.json | build_call_graph.py | 100-300 KB | M5 (Impact Analysis) |
| maps/fixture_map.json | build_fixture_map.py | 10-50 KB | M7 (Risk & Fallback) |
| maps/risk_thresholds.json | calibrate_risk_thresholds.py | < 1 KB | M3 (Change Intelligence) |
| **Total** | | **~0.5-1.5 MB** | Well under 20 MB limit |

---

## 5. Build Failure Recovery

| Failure | Cause | Recovery |
|---|---|---|
| Coverage recording timeout | Test suite too slow | Pre-build locally; use function-level only |
| AST parse failure | Unusual syntax in source | Skip file, log warning, continue |
| Map serialization error | Memory or disk issue | Retry with smaller batches |
| Risk calibration failure | Sample data missing | Use default conservative thresholds |
| Map validation failure | Corrupt or incomplete map | Regenerate specific map |
| Docker build timeout | Even with pre-built maps | Check Dockerfile for inefficiencies |
