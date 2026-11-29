# RWX Blast Radius — NameRTS Deep Technical Analysis

**Protocol:** P05 — Research Area B (NameRTS)
**Date:** 2026-11-21
**Paper:** "Names Are All You Need: Effective and Safe Regression Test Selection for Python"
**Authors:** You Wang, Michael Pradel, Zhongxin Liu
**arXiv:** 2605.25356 | **Repository:** https://github.com/ZJU-CTAG/NameRTS (Apache 2.0)

---

## 1. Core Innovation

NameRTS introduces **name-based dependency propagation**, a fundamentally different approach to Python RTS that avoids the two major challenges of Python: incomplete call graphs and overly conservative file-level dependencies.

**Key insight:** While constructing a precise call graph for Python is difficult, constructing an over-approximate dependency structure based on names is comparatively easy. By assuming that any reference to a name may reach all code elements defined under that name, NameRTS builds a complete (though imprecise) dependency graph without type inference or static call resolution.

---

## 2. Bipartite Graph Structure

NameRTS models a Python program as a **bipartite graph** with two node types:

### Node Type 1: Code Element Nodes
- Module nodes (e.g., `sqlglot.parser`)
- Class nodes (e.g., `sqlglot.expressions.Expression`)
- Function nodes (e.g., `sqlglot.parser.Parser._parse_select`)
- Global variable nodes

### Node Type 2: Name Nodes
- Identifiers used to reference code elements (e.g., `parse`, `Expression`, `SELECT`)

### Edge Type 1: Definition Edges
- Connect each name node to the code elements defined under that name
- Example: name `Expression` → class `sqlglot.expressions.Expression`, function `sqlglot.optimizer.normalize.Expression`, etc.

### Edge Type 2: Usage Edges
- Connect each code element node to the external names it references
- Example: function `sqlglot.parser.Parser._parse_select` → names `Expression`, `Select`, `FROM`, etc.

---

## 3. Test Selection as Reachability

**Formulation:** A test is selected if and only if a reachability analysis starting from the test's external names reaches any modified code element.

**Algorithm:**
1. Extract all external names used in test T (from AST analysis of the test file)
2. Start with the set of code elements defined under those names (follow definition edges)
3. From each reached code element, follow its usage edges to new names
4. From each new name, follow definition edges to new code elements
5. Repeat until fixpoint (no new code elements reached)
6. If any reached code element is modified in the patch, select test T

**Why this works for Python:**
- No type inference needed — any name could resolve to any code element with that name
- Handles dynamic dispatch — `obj.method()` is treated as potentially calling ANY method named `method`
- Handles eager importing — the test's names include all names transitively available through imports
- Conservative but safe — over-approximates reachability, never under-approximates

---

## 4. Dependency Cascade Problem and Pruning Strategies

### The Problem
A purely name-based approach triggers dependency cascades:
1. A common name (e.g., `parse`) matches many code elements
2. Each matched code element introduces new names through usage edges
3. These new names match even more code elements
4. The cascade can expand exponentially, far beyond what the test could actually reach

### Pruning Strategy 1: Critical Function Pruning
**Mechanism:** Identify names that tend to cause large expansions ("critical names"). For these names, only include code elements that were actually exercised by the test in prior executions.
**Requirement:** Prior test execution traces (which functions each test called)
**Impact:** Dramatically reduces cascade expansion
**RWX Adaptation Challenge:** RWX has only the pinned commit. No prior execution traces for unseen commits. However, we CAN record which functions each test calls during the build-time test suite execution. This provides the same information as "prior executions" for the baseline.

### Pruning Strategy 2: Context-Aware Name-Element Matching
**Mechanism:** Use the defining file and class of the referencing code element to narrow the set of reachable code elements. A name `method` in class `Parser` is more likely to resolve to `Parser.method` than to `Optimizer.method`.
**Requirement:** Static analysis of the referencing context
**Impact:** Reduces false matches from unrelated modules
**RWX Adaptation:** Can be implemented at build time using AST analysis. The context (defining file, class, module) is statically available.

---

## 5. Repository Structure Analysis

### Key Files in NameRTS Repository

| File | Purpose | RWX Relevance |
|---|---|---|
| `src/namebdp.py` | Core name-based dependency propagation algorithm | HIGHEST — main algorithm |
| `src/parser.py` | Static analysis for Python source files (AST parsing) | HIGH — reference for our parser |
| `src/import_collector.py` | Static import graph extraction | HIGH — reference for import graph |
| `src/bytecode.py` | Bytecode-level analysis utilities | MEDIUM — for critical function identification |
| `src/checksum.py` | Bytecode checksum computation for detecting modifications | LOW — RWX uses unified diff, not checksums |
| `src/framework.py` | EkstaP file-level RTS baseline implementation | MEDIUM — reference for file-level baseline |
| `src/evaluate.py` | Entry point for all experiments (RQ1–RQ4) | LOW — evaluation harness, not core algorithm |
| `src/instrumentor/` | Instrumentation library for capturing critical function invocations | MEDIUM — for critical function pruning |
| `src/config.py` | Global configuration | LOW |

---

## 6. Evaluation Results

### RQ1: Effectiveness and Safety
- **Test-file skipping:** 69.90% average (vs BabelRTS baseline of 28.36%)
- **End-to-end time reduction:** 45.59% (vs BabelRTS 21.93%)
- **Safety:** 99.6% of commits (all affected tests selected)
- **Benchmark:** 500 commits across 10 real-world Python projects

### RQ2: Overhead Analysis
- Build-time analysis overhead: Moderate (one-time per project)
- Runtime selection overhead: Negligible (graph traversal is fast)

### RQ3: Ablation Study
- Disabling critical-function pruning: Reduces effectiveness (more tests selected)
- Disabling context-aware pruning: Reduces precision (more false positives)
- Disabling both: Approaches naive name-based propagation (very conservative)

### RQ4: Parameter Sensitivity
- Parameter N (number of critical functions to track): 100–900 tested; 500 is default
- Higher N improves precision but increases build-time cost

---

## 7. RWX Applicability Assessment

### Directly Applicable
1. **Bipartite graph structure** — Can be built at build time from AST analysis
2. **Definition/usage edge extraction** — Purely static analysis, no runtime needed
3. **Reachability-based selection** — Deterministic graph traversal
4. **Context-aware pruning** — Static context (file, class, module) is available at build time

### Requires Adaptation
1. **Critical-function pruning** — Requires "prior test execution traces." RWX adaptation: Record function call traces during build-time test suite execution. This provides the same information for the baseline commit.
2. **Modification detection** — NameRTS uses bytecode checksums. RWX uses unified diff patches. We need to map patch changes (file, line, content) to code element modifications.
3. **Test granularity** — NameRTS operates at test-file level. RWX operates at individual test level (test numbers). We need to map name reachability to individual test numbers.

### Not Applicable
1. **Multi-revision dependency tracking** — NameRTS tracks dependencies across commits. RWX has only one pinned commit. Our maps are static for all patches.
2. **Incremental update** — NameRTS incrementally updates its graph. RWX requires a one-time build.

---

## 8. RWX Adaptation Plan

### Step 1: Build Name-Element Bipartite Graph (Build Time)
- Parse all Python files in sqlglot source and tests using AST
- Extract all defined names (classes, functions, global variables) → code element nodes
- Extract all external name references from each code element → usage edges
- Build definition edges (name → code elements with that name)
- Serialize as JSON

### Step 2: Record Test Name Usage (Build Time)
- For each test, extract all external names used in the test function
- Store test → names mapping

### Step 3: Record Critical Function Information (Build Time)
- Run test suite with function call tracing (or use coverage data as proxy)
- For each test, record which functions it actually called
- Identify "critical names" (names that match many code elements)
- For critical names, only include code elements exercised by the test

### Step 4: Patch-to-Modification Mapping (Runtime)
- Parse unified diff to extract changed files, lines, functions
- Map changed lines/functions to code element nodes in the bipartite graph

### Step 5: Reachability Analysis (Runtime)
- For each test: start with test's names (pruned by critical function info)
- Run reachability analysis on bipartite graph
- If any reached code element is modified, select the test

### Step 6: Union with Other Layers
- Union name-based selection with import graph and coverage map selections
- This provides maximum recall (all three layers catch different dependency types)

---

## 9. Expected Value for RWX

| Metric | Expected Value | Evidence |
|---|---|---|
| Recall improvement over import-only | +10–20% | NameRTS skips 69.90% vs BabelRTS 28.36% (146.5% improvement) |
| Safety | > 95% | NameRTS achieves 99.6% on benchmark; RWX adaptation may be slightly lower without multi-revision data |
| Build-time cost | Medium | AST parsing + test execution tracing; comparable to coverage map construction |
| Runtime cost | Very Low | Graph traversal is O(E) where E is edges from test's names; typically < 1ms per test |
| Map size | Medium | Bipartite graph with ~1,000–5,000 nodes and ~5,000–20,000 edges; ~100–500 KB JSON |

---

## 10. Limitations and Risks

1. **Dependency cascades without pruning:** Without critical-function pruning, name-based propagation can become overly conservative, selecting many unnecessary tests.
2. **Build-time trace requirement:** Critical-function pruning requires test execution traces. If test suite execution is too slow for the 10-minute build limit, this pruning may need to be simplified or omitted.
3. **Name collision ambiguity:** Common names (e.g., `parse`, `eval`, `run`) match many code elements. Context-aware pruning helps but may not eliminate all false matches.
4. **Dynamic feature blind spots:** Name-based propagation handles dynamic dispatch conservatively (any name could match any code element with that name), but it cannot capture dependencies through `eval`, `exec`, or runtime module loading.
5. **No formal safety proof:** NameRTS safety is empirical (99.6% on benchmark), not formally proven. The 0.4% of commits with misses are "exceptional cases" that may include dynamic features not captured by static analysis.
