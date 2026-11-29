# RWX Blast Radius — Integration Costs

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Purpose

This document estimates the engineering cost of integrating each capability into the RWX Blast Radius solution. Costs are measured in development time, complexity, and risk. This enables prioritization decisions for Phase 2.

---

## 2. Cost Framework

### Dimensions
1. **Implementation Time:** Hours of focused engineering work
2. **Complexity:** Architectural intricacy (LOW / MEDIUM / HIGH)
3. **Debug Risk:** Likelihood of subtle bugs that affect correctness
4. **Maintenance Burden:** Ongoing cost of updates and fixes
5. **Build-Time Risk:** Risk of exceeding 10-minute build limit
6. **Runtime Risk:** Risk of exceeding 3-minute runtime limit or causing invalid output

### Time Estimates
- **LOW:** 0.5–2 hours
- **MEDIUM:** 2–6 hours
- **HIGH:** 6–15 hours

---

## 3. Component Integration Costs

### Component 1: Patch Parser

**Description:** Parse unified diff patches to extract changed files, line numbers, and content.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW (1–2 hours) |
| Complexity | LOW |
| Debug Risk | LOW |
| Maintenance Burden | LOW |
| Build-Time Risk | NONE |
| Runtime Risk | LOW |

**Rationale:** Unified diff format is simple and well-defined. Regex-based parsing of file headers and hunk headers is straightforward. No external dependencies needed.

**Integration effort:** Minimal. Self-contained module with clear input/output contract.

---

### Component 2: Import Graph Construction

**Description:** Parse Python imports from all source and test files, build forward and reverse dependency graphs.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW-MEDIUM (2–3 hours) |
| Complexity | LOW-MEDIUM |
| Debug Risk | LOW |
| Maintenance Burden | LOW |
| Build-Time Risk | LOW |
| Runtime Risk | NONE (build-time only) |

**Rationale:** Python's `ast` module provides reliable import extraction. Transitive closure via BFS/DFS is standard. The graph is small (~100 modules) and builds in seconds.

**Integration effort:** Low. Build-time script that outputs JSON. No runtime dependencies.

---

### Component 3: Coverage Map Construction

**Description:** Run full sqlglot test suite with per-test coverage recording, process into line-to-test mapping.

| Dimension | Assessment |
|---|---|
| Implementation Time | MEDIUM (3–6 hours) |
| Complexity | MEDIUM |
| Debug Risk | MEDIUM |
| Maintenance Burden | LOW |
| Build-Time Risk | HIGH |
| Runtime Risk | NONE (build-time only) |

**Rationale:** The main challenge is coverage.py's dynamic contexts for per-test coverage. Processing the SQLite database into a compact JSON map requires careful data transformation. The HIGH build-time risk is the critical concern: the full test suite may exceed 10 minutes.

**Integration effort:** Medium. Requires understanding coverage.py internals and pytest-cov context recording. The build-time risk may require optimization (pytest-xdist, selective test execution).

**Fallback plan:** If full coverage recording exceeds 10 minutes, use function-level coverage or partial test suite execution.

---

### Component 4: Call Graph Construction

**Description:** Parse ASTs of all Python files to build function call relationships.

| Dimension | Assessment |
|---|---|
| Implementation Time | MEDIUM (3–5 hours) |
| Complexity | MEDIUM-HIGH |
| Debug Risk | MEDIUM |
| Maintenance Burden | MEDIUM |
| Build-Time Risk | LOW |
| Runtime Risk | NONE (build-time only) |

**Rationale:** Static call resolution in Python is inherently incomplete due to dynamic dispatch, decorators, and `getattr`. Building a conservative call graph requires handling edge cases. The graph is moderately sized (~500–1,500 functions).

**Integration effort:** Medium. May use pytest-diff-selector as reference. The incompleteness of static call resolution means this layer provides supplementary value rather than primary recall.

**Decision point:** If build-time budget is tight, call graph can be deferred or omitted (import + coverage may be sufficient).

---

### Component 5: Fixture Map Construction

**Description:** Parse conftest.py and test files to map fixtures to dependent tests.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW (1–2 hours) |
| Complexity | LOW |
| Debug Risk | LOW |
| Maintenance Burden | LOW |
| Build-Time Risk | LOW |
| Runtime Risk | NONE (build-time only) |

**Rationale:** pytest fixture usage patterns are detectable via AST (function arguments matching fixture names, `@pytest.mark.usefixtures` decorators). The map is small (~10–50 fixtures).

**Integration effort:** Low. Straightforward AST analysis. Can be built alongside the import graph.

---

### Component 6: Test Selector Logic

**Description:** Combine map lookups, risk stratification, and conservative over-selection to produce test sets per commit.

| Dimension | Assessment |
|---|---|
| Implementation Time | MEDIUM (3–5 hours) |
| Complexity | MEDIUM |
| Debug Risk | MEDIUM-HIGH |
| Maintenance Burden | MEDIUM |
| Build-Time Risk | NONE |
| Runtime Risk | HIGH |

**Rationale:** The selector is the core algorithm. It must be correct (zero misses) and fast (< 1s per commit). The risk stratification logic requires careful tuning — too conservative wastes simulated seconds; too aggressive risks misses. Debug risk is MEDIUM-HIGH because incorrect selection only shows up as misses, which are costly.

**Integration effort:** Medium. Must integrate with all map types, handle edge cases (empty patches, no changed files), and produce valid output. Extensive validation on sample commits required.

---

### Component 7: Worker Scheduler

**Description:** Distribute selected tests across 1–8 workers using greedy bin-packing to minimize cost.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW (1–2 hours) |
| Complexity | LOW |
| Debug Risk | LOW |
| Maintenance Burden | LOW |
| Build-Time Risk | NONE |
| Runtime Risk | LOW |

**Rationale:** Greedy largest-first bin-packing is a well-understood algorithm. Implementation is straightforward with `heapq` or simple list operations. Per-commit worker count optimization (trying 1–8 workers and selecting minimum cost) is trivial.

**Integration effort:** Minimal. Self-contained module with deterministic behavior.

---

### Component 8: Output Generator and Validator

**Description:** Generate JSON output lines and validate against all 8 scoring rules before printing.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW-MEDIUM (2–3 hours) |
| Complexity | LOW-MEDIUM |
| Debug Risk | MEDIUM |
| Maintenance Burden | LOW |
| Build-Time Risk | NONE |
| Runtime Risk | HIGH |

**Rationale:** Output validation is critical — a single invalid line rejects the entire submission. Must validate all 8 rules correctly. The "atomic output" requirement (build all lines in memory, validate, then print) adds slight complexity but is essential.

**Integration effort:** Low-Medium. Must correctly implement all validation rules as specified in SCORING.md. Edge cases (empty workers, duplicate tests, UTF-8 validity) require careful handling.

---

### Component 9: Dockerfile and Build System

**Description:** Create Dockerfile that clones sqlglot, builds maps, and packages the selector.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW-MEDIUM (2–4 hours) |
| Complexity | LOW-MEDIUM |
| Debug Risk | MEDIUM |
| Maintenance Burden | LOW |
| Build-Time Risk | HIGH |
| Runtime Risk | MEDIUM |

**Rationale:** The Dockerfile must correctly install dependencies, run map generation, and produce a working image within 10 minutes. Build-time coverage recording is the main risk. Cross-platform build (Apple Silicon → linux/amd64) must be tested.

**Integration effort:** Medium. Requires iterative testing of build process. May need optimization to fit within time limit.

---

### Component 10: Local Test Harness

**Description:** Scripts for building, testing, benchmarking, and validating the selector locally.

| Dimension | Assessment |
|---|---|
| Implementation Time | LOW-MEDIUM (2–4 hours) |
| Complexity | LOW |
| Debug Risk | LOW |
| Maintenance Burden | LOW |
| Build-Time Risk | NONE |
| Runtime Risk | NONE |

**Rationale:** The harness accelerates development but is not part of the submission. Simple shell scripts and Python utilities. Low risk, high value.

**Integration effort:** Low. Can be developed incrementally alongside the selector.

---

## 4. Cumulative Integration Cost Estimate

### Minimum Viable Selector (Import Graph + Worker Scheduler + Output)

| Component | Time |
|---|---|
| Patch parser | 1–2 hours |
| Import graph construction | 2–3 hours |
| Test selector (import only) | 1–2 hours |
| Worker scheduler | 1–2 hours |
| Output generator | 2–3 hours |
| Dockerfile | 2–3 hours |
| Local harness | 2–3 hours |
| **Total** | **11–18 hours** |

**Expected score:** 200–400s (competitive tier, possibly elite with good risk stratification)

### Full Multi-Layer Selector (Import + Coverage + Call Graph + Fixture + Risk)

| Component | Time |
|---|---|
| Patch parser | 1–2 hours |
| Import graph construction | 2–3 hours |
| Coverage map construction | 3–6 hours |
| Call graph construction | 3–5 hours |
| Fixture map construction | 1–2 hours |
| Test selector (multi-layer) | 4–6 hours |
| Worker scheduler | 1–2 hours |
| Output generator | 2–3 hours |
| Dockerfile | 2–4 hours |
| Local harness | 2–4 hours |
| **Total** | **21–37 hours** |

**Expected score:** 120–160s (elite tier, first-place contention)

### Time Remaining
- Current time: ~04:30 UTC, Nov 21
- Cutoff: 16:00 UTC, Nov 22
- **Total remaining:** ~35.5 hours

**Feasibility assessment:**
- Minimum viable selector: **HIGHLY FEASIBLE** (11–18 hours << 35.5 hours)
- Full multi-layer selector: **FEASIBLE** (21–37 hours within 35.5 hours, but requires efficient execution)

**Recommendation:** Build the full multi-layer selector. The time budget is sufficient, and the competitive gap analysis shows first place is achievable with this approach.

---

## 5. Integration Risk by Component

| Component | Critical Path? | Single Point of Failure? | Fallback Available? |
|---|---|---|---|
| Patch parser | YES | NO | N/A (simple, low risk) |
| Import graph | YES | NO | N/A (simple, reliable) |
| Coverage map | YES | YES | Function-level coverage; import+call graph only |
| Call graph | NO | NO | Omit if time/budget constrained |
| Fixture map | NO | NO | Omit if time constrained |
| Test selector | YES | YES | Simpler risk model; more conservative selection |
| Worker scheduler | YES | NO | Fixed 2-worker strategy (simpler, slightly worse) |
| Output validator | YES | YES | More conservative validation (validate everything) |
| Dockerfile | YES | YES | Simplify build (pre-commit maps, skip coverage) |

**Highest risk components:** Coverage map construction (build-time limit), test selector (miss risk), output validator (invalid output risk), Dockerfile (build failure risk).

---

## 6. Parallelization Opportunities

Components that can be developed in parallel:

1. **Patch parser + Worker scheduler + Output generator:** These are independent modules with clear interfaces. Can be developed in parallel by different agents.

2. **Import graph + Fixture map:** Both use AST parsing of Python files. Can share parsing infrastructure and be built together.

3. **Coverage map + Call graph:** Both require build-time processing of the sqlglot codebase. Coverage map is higher priority; call graph can proceed in parallel if resources allow.

4. **Dockerfile + Local harness:** Can be developed while selector modules are being built.

**Parallel workstream estimate:**
- Stream 1: Patch parser + Worker scheduler + Output generator (A6)
- Stream 2: Import graph + Fixture map (A4)
- Stream 3: Coverage map (A4, with A3 support for build optimization)
- Stream 4: Dockerfile + Harness (A3)
- Stream 5: Test selector integration (A6, after Stream 1 and 2 complete)

**Effective parallel development could reduce total wall-clock time by 30–40%.**
