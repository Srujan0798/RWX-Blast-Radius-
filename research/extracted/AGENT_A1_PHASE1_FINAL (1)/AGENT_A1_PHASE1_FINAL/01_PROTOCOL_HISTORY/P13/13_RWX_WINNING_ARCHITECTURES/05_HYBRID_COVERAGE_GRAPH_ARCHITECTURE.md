# Architecture D — Hybrid Coverage + Static Graph

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. Overview

The hybrid architecture combines coverage-based selection (most precise for executed code) with static analysis layers (import graph, NameRTS graph, call graph) to catch dependencies that coverage misses. This is the recommended core selection architecture when combined with uncertainty-aware fallback (Architecture E).

---

## 2. Design Principle: Defense in Depth

Each layer catches dependencies the others miss:

| Layer | Catches | Misses |
|---|---|---|
| Coverage | Executed code paths | New paths, dynamic features not in baseline |
| Import Graph | Module-level dependencies | Fine-grained symbol dependencies |
| NameRTS Graph | Symbol-level name propagation | May over-select on common names |
| Call Graph | Function-level call relationships | Dynamic dispatch, 49% incomplete for Python |

The union of all layers provides the highest safety while minimizing over-selection through intelligent layering.

---

## 3. Layer Integration Order

### Step 1: Coverage Layer (Primary Precision)
**Input:** Changed functions/lines from patch, coverage_map.json
**Output:** Set of test numbers T_coverage
**Algorithm:**
1. Parse patch to identify changed functions (or lines)
2. For each changed function, look up tests in coverage map
3. Union all found test numbers

**Confidence:** HIGH — These tests definitely executed the changed code in the baseline.

### Step 2: Import Graph Layer (Module-Level Safety)
**Input:** Changed modules, import_graph.json
**Output:** Set of test numbers T_import
**Algorithm:**
1. Map changed files to module names
2. For each changed module, look up tests that import it
3. Union all found test numbers

**Confidence:** MEDIUM — These tests import the changed module but may not use the changed functionality.

### Step 3: NameRTS Layer (Symbol-Level Precision)
**Input:** Changed code elements, name_rts_graph.json
**Output:** Set of test numbers T_name
**Algorithm:**
1. Identify changed code elements from patch
2. Run dependency propagation in bipartite name graph
3. Apply context-aware pruning
4. Map affected code elements to tests

**Confidence:** MEDIUM-HIGH — Symbol-level propagation is precise but may have false positives from common names.

### Step 4: Call Graph Layer (Supplementary Precision)
**Input:** Changed functions, call_graph.json
**Output:** Set of test numbers T_call
**Algorithm:**
1. Identify changed functions from patch
2. Run reverse reachability in call graph
3. Map affected functions to tests

**Confidence:** LOW-MEDIUM — Call graph is incomplete for Python (49% edge detection). Used as supplementary only.

### Step 5: Union with Deduplication
**Input:** T_coverage, T_import, T_name, T_call
**Output:** Final selected test set T_selected = T_coverage ∪ T_import ∪ T_name ∪ T_call
**Algorithm:**
1. Union all test sets
2. Sort by test number (deterministic output)

**Note:** No layer removes tests from the selection. Each layer only adds tests. This ensures safety is never compromised by an incomplete layer.

---

## 4. Layer Overlap Analysis

Understanding overlap helps identify redundancy and justify layer inclusion:

| Overlap Pair | Expected Overlap | Interpretation |
|---|---|---|
| Coverage ∩ Import | High (~70–80%) | Tests that executed changed code likely import the module |
| Coverage ∩ NameRTS | Medium-High (~60–70%) | Name propagation often follows execution paths |
| Coverage ∩ Call Graph | Medium (~50–60%) | Call graph catches some execution paths but misses many |
| Import ∩ NameRTS | Medium (~40–50%) | Import graph is coarser than name propagation |
| Import ∩ Call Graph | Low-Medium (~30–40%) | Different granularity levels |
| NameRTS ∩ Call Graph | Medium (~50–60%) | Both capture function-level relationships differently |

**Key insight:** If two layers have very high overlap (> 90%), one may be redundant. If overlap is low, both contribute unique value.

---

## 5. Computational Cost Analysis

### Build-Time Costs

| Layer | Build Operation | Estimated Time | Map Size |
|---|---|---|---|
| Coverage | Run full test suite with per-test coverage | 5–8 min | 200–800 KB (function-level) |
| Import Graph | AST parse all files, extract imports | 1–2 sec | 50–100 KB |
| NameRTS Graph | AST parse all files, extract names + elements | 2–5 sec | 200–500 KB |
| Call Graph | AST parse all files, extract Call nodes | 1–2 sec | 100–300 KB |
| **Total** | | **6–10 min** | **550 KB – 1.7 MB** |

### Runtime Costs (per commit)

| Layer | Operation | Estimated Time |
|---|---|---|
| Coverage | Function lookup in dict | < 1 ms |
| Import Graph | Module lookup in dict | < 1 ms |
| NameRTS Graph | Reachability propagation | 5–50 ms |
| Call Graph | Reverse reachability | 2–20 ms |
| Union + Sort | Set union + sort | 1–10 ms |
| **Total** | | **10–80 ms per commit** |

For 30 commits: 300 ms – 2.4 seconds total (well within 3-minute limit).

---

## 6. Data Flow Diagram

```mermaid
flowchart TD
    A[patch.diff] --> B[Patch Parser]
    B --> C[Changed Functions]
    B --> D[Changed Modules]
    B --> E[Changed Code Elements]

    C --> F[Coverage Map Lookup]
    D --> G[Import Graph Lookup]
    E --> H[NameRTS Propagation]
    C --> I[Call Graph Lookup]

    F --> J[T_coverage]
    G --> K[T_import]
    H --> L[T_name]
    I --> M[T_call]

    J --> N[Union & Deduplicate]
    K --> N
    L --> N
    M --> N

    N --> O[Uncertainty-Aware Fallback]
    O --> P[Final Selected Tests]
    P --> Q[Worker Scheduler]
    Q --> R[results.json]
```

---

## 7. Correctness Assumptions

1. Coverage map accurately records baseline execution relationships
2. Import graph captures all module-level dependencies
3. NameRTS graph captures symbol-level dependencies with acceptable false positive rate
4. Call graph adds value where edges exist but is not relied upon for safety
5. Union of layers is monotonic (adding layers never removes tests)
6. No single layer is the sole safety mechanism (defense in depth)

---

## 8. Failure Modes

| Failure | Cause | Impact | Mitigation |
|---|---|---|---|
| All layers miss dependency | Common blind spot (e.g., shared state, dynamic eval) | 300s penalty | Uncertainty-aware fallback (Arch E) |
| NameRTS over-selects | Common names cause large cascades | Score inflation | Context-aware pruning + coverage filtering |
| Call graph false confidence | Incomplete edges miss dependencies | 300s penalty | Call graph is supplementary only; never primary |
| Build timeout | Coverage recording exceeds 10 min | Cannot build maps | Use function-level coverage; parallelize; pre-build locally |
| Runtime too slow | Large graph propagation | Score inflation from CPU | Limit propagation depth; optimize data structures |

---

## 9. Scoring Impact Analysis

**Strengths:**
- Defense in depth: multiple layers catch different dependency types
- Coverage provides highest precision for executed code
- Import graph provides module-level safety net
- NameRTS handles Python-specific dynamic features
- Monotonic union ensures safety is never compromised

**Weaknesses:**
- Multiple layers increase build complexity and time
- Union may over-select if layers have independent false positives
- Call graph may add little marginal value (to be validated by E9)
- NameRTS propagation may be slow for large transitive closures

**Verdict:** Best overall selection architecture when combined with uncertainty-aware fallback. The multi-layer approach provides safety that no single layer can achieve alone.
