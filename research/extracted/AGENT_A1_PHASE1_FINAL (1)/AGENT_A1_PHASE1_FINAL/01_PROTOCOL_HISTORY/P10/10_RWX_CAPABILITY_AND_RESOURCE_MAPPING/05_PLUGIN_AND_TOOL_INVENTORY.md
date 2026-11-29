# RWX Blast Radius — Plugin and Tool Inventory

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Investigation Scope

This document inventories tools, plugins, and libraries relevant to RWX Blast Radius engineering. It distinguishes between:
- **Development-time tools:** Used during local development and iteration
- **Build-time tools:** Used during the Docker build (10-minute window)
- **Product-time tools:** Embedded in the submitted container
- **Research tools:** Used for investigation and analysis

---

## 2. Python Standard Library (Product-Time Permitted)

**Status:** VERIFIED AVAILABLE — Python 3.9+ standard library is available in the competition environment.

**Relevant Modules:**

| Module | RWX Use | Product-Time? |
|---|---|---|
| `json` | Output generation, map loading | YES |
| `re` | Patch parsing (hunk headers, file names) | YES |
| `ast` | Call graph construction (build-time) | Build-time only |
| `importlib` | Import graph analysis (build-time) | Build-time only |
| `pathlib` | File path manipulation | YES |
| `sys` | Process limits, stdout/stderr | YES |
| `collections` | defaultdict, Counter for graph structures | YES |
| `typing` | Type hints for maintainability | YES (no runtime effect) |
| `math` | Bin-packing calculations | YES |
| `itertools` | Combinatorial worker scheduling | YES (if used) |
| `functools` | Caching, partial functions | YES |
| `heapq` | Greedy bin-packing priority queue | YES |

**Assessment:** The Python standard library provides sufficient functionality for the selector without external dependencies. `json`, `re`, `collections`, and `pathlib` are the primary modules needed at product-time.

---

## 3. External Python Libraries (Build-Time vs Product-Time)

### 3.1 Coverage.py / pytest-cov

**Purpose:** Record test coverage during build-time test suite execution.

**Usage:** Build-time only. The coverage data is processed into a JSON map and committed to the repository. The selector loads the JSON map at runtime — it does NOT need coverage.py installed.

**Installation:** `pip install pytest-cov` (pinned version) during Docker build.

**RWX Relevance:** CRITICAL — the coverage map is the most precise static analysis layer.

**Product-Time:** NO

**Risk:** Build-time test suite execution may exceed 10-minute limit. Mitigation: parallel execution with pytest-xdist.

---

### 3.2 pytest-xdist

**Purpose:** Parallel test execution to reduce build-time coverage recording duration.

**Usage:** Build-time only. `pytest -n 4 --cov` to run tests across 4 CPUs during build.

**Installation:** `pip install pytest-xdist` (pinned version) during Docker build.

**RWX Relevance:** HIGH — may be necessary to fit coverage recording within 10-minute build limit.

**Product-Time:** NO

---

### 3.3 orjson / ujson

**Purpose:** Faster JSON parsing/serialization than standard library `json`.

**Usage:** Product-time if installed. Could reduce CPU time for loading large map files and generating output.

**Installation:** `pip install orjson` (pinned version) during Docker build.

**RWX Relevance:** MEDIUM — map files may be large; faster JSON could save 1–5s of CPU time.

**Product-Time:** YES (if included in Docker image)

**Risk:** Adds a dependency. Standard library `json` is sufficient and safer for compliance.

**Recommendation:** Use standard library `json` unless profiling shows JSON parsing is a CPU bottleneck.

---

### 3.4 networkx

**Purpose:** Graph data structures and algorithms for import graph, call graph analysis.

**Usage:** Build-time for graph construction and analysis. Could be used for transitive closure computation, cycle detection, etc.

**Installation:** `pip install networkx` (pinned version) during Docker build.

**RWX Relevance:** MEDIUM — helpful for graph analysis but not strictly necessary. Transitive closure can be computed with standard library data structures.

**Product-Time:** NO (graphs serialized to JSON; selector uses dictionaries/sets)

**Recommendation:** OPTIONAL. Use if it simplifies graph construction significantly. Otherwise, implement transitive closure with standard library.

---

### 3.5 unidiff

**Purpose:** Parse unified diff patches.

**Usage:** Could be used for patch parsing instead of custom parser.

**Installation:** `pip install unidiff` (pinned version).

**RWX Relevance:** LOW — patch format is simple enough to parse with `re` and string operations. Adding a dependency for patch parsing is unnecessary.

**Product-Time:** Could be included but not recommended.

**Recommendation:** NOT USED. Custom patch parser with `re` is sufficient and avoids a dependency.

---

### 3.6 pytest

**Purpose:** Run sqlglot test suite during build-time coverage recording.

**Usage:** Build-time only. `pytest --cov` to execute tests and record coverage.

**Installation:** sqlglot's own dependencies include pytest; may not need explicit installation.

**RWX Relevance:** CRITICAL — required for coverage map generation.

**Product-Time:** NO

---

## 4. Docker and Container Tools (Development-Time)

### 4.1 Docker Desktop

**Purpose:** Build and run linux/amd64 containers on Apple Silicon MacBook.

**Usage:** Development-time. Build selector image, run with competition-equivalent constraints.

**RWX Relevance:** CRITICAL — required for local testing and cross-platform builds.

**Command examples:**
```bash
docker build --platform linux/amd64 -t blast-radius-selector .
docker run --platform linux/amd64 --cpus 2 --memory 4g --read-only --tmpfs /tmp:rw,size=64M blast-radius-selector
```

---

### 4.2 make

**Purpose:** Run starter kit commands (`make sample`).

**Usage:** Development-time. The starter kit includes a Makefile for building and testing.

**RWX Relevance:** HIGH — used for local validation against the sample set.

---

## 5. Version Control (Development-Time)

### 5.1 Git

**Purpose:** Repository management, submission commits.

**Usage:** Development-time. The submitted repository must be public on GitHub with all submitted commits preserved.

**RWX Relevance:** CRITICAL — the submission IS a GitHub repository.

**Important constraints:**
- Repository must be public until results are published
- All submitted commits must remain in the repository
- No force-pushing or deleting submitted commits
- Maximum 20 MB repository size

---

## 6. MCP and Agent Frameworks (Development-Time Only)

**Status:** NOT VERIFIED AS INSTALLED. These are conceptual capabilities, not confirmed installed tools.

**Potential frameworks mentioned in the catalogue:**
- Hermes Agent
- DeepSeek Harness
- Grok Build / xAI CLI
- Claude Code
- Various MCP implementations

**RWX Relevance:** Development-time only. These frameworks may accelerate development but are NOT embedded in the submitted product.

**Product-Time:** ABSOLUTELY NOT — the competition container has no network access and cannot use external APIs or agent frameworks.

**Recommendation:** Use whatever development tools are available and effective, but ensure the final product has zero dependencies on them.

---

## 7. Tool Inventory Summary

### Critical Path Tools (Must Work)

| Tool | Phase | Purpose | Risk Level |
|---|---|---|---|
| Python 3.9+ standard library | Product-time | Selector implementation | LOW |
| pytest + pytest-cov | Build-time | Coverage map generation | MEDIUM (time limit) |
| pytest-xdist | Build-time | Parallel test execution | LOW |
| Docker | Development-time | Container builds and local testing | LOW |
| Git | Development-time | Repository management | LOW |

### Optional Enhancement Tools

| Tool | Phase | Purpose | Risk Level |
|---|---|---|---|
| orjson/ujson | Product-time | Faster JSON processing | LOW (optional) |
| networkx | Build-time | Graph analysis | LOW (optional) |

### Not Recommended Tools

| Tool | Reason |
|---|---|
| unidiff | Unnecessary dependency; custom parser is sufficient |
| Any AI/ML library (torch, tensorflow, sklearn) | Too large for 20 MB repo; unnecessary for static analysis |
| Any web framework | Irrelevant to test selection |
| Any database | Overkill; JSON files are sufficient |

---

## 8. Dependency Pinning Strategy

All build-time dependencies must be pinned to specific versions to ensure reproducible builds during the final rebuild.

**Recommended pinning format (requirements-build.txt):**
```
pytest==8.3.3
pytest-cov==5.0.0
pytest-xdist==3.6.1
# orjson==3.10.6  # Optional; uncomment if profiling shows need
# networkx==3.3    # Optional; uncomment if used
```

**Dockerfile approach:**
```dockerfile
COPY requirements-build.txt .
RUN pip install --no-cache-dir -r requirements-build.txt
```

**Rationale:** Pinned versions ensure the final rebuild (after cutoff) produces an identical environment. The rules explicitly require this: "Pin versions because finalists are rebuilt." [VERIFIED — SRC-002]
