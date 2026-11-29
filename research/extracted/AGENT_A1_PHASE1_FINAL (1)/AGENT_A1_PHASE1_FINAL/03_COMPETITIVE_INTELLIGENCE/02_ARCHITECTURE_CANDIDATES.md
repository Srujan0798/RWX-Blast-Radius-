# Architecture Candidates Overview

**Protocol:** P07
**Date:** 2026-11-21

---

## 1. Six Competing End-to-End Architectures

P07 evaluates six fundamentally different approaches to the RWX Blast Radius test selection problem. Each architecture represents a distinct philosophy about how to balance safety, precision, and computational efficiency.

---

## 2. Architecture A — Conservative File-Level Selector

**Philosophy:** Maximize safety through simple, well-understood mechanisms. Accept higher over-selection as the price of zero misses.

**Core Mechanism:**
1. Parse patch to identify changed files
2. Look up file-level coverage: which tests executed changed files in the baseline
3. Look up import graph: which tests import changed modules
4. Look up fixture map: which tests use changed fixtures
5. Apply conservative fallback: for core modules or dynamic features, add all tests in affected modules
6. Union all selected tests and deduplicate

**Precomputed Artifacts:**
- `file_coverage_map.json`: file → set of test numbers
- `import_graph.json`: module → set of importing test modules
- `fixture_map.json`: fixture file → set of affected test numbers

**Strengths:** Simple, fast, reliable, easy to debug, low build-time risk
**Weaknesses:** File-level granularity over-selects significantly; may miss line/function-specific dependencies within unchanged files
**Expected Score Range:** 500–800s (safe but not competitive for first place)
**Compliance:** Fully compliant

---

## 3. Architecture B — AST Symbol-Level Static Analysis

**Philosophy:** Use Python AST parsing to extract fine-grained symbol dependencies and propagate changes at the function/class/method level.

**Core Mechanism:**
1. Parse all Python source files to build AST
2. Extract symbol table: all functions, classes, methods, globals with qualified names
3. Extract reference graph: which symbols reference which other symbols
4. Extract call graph: caller → callee relationships from Call nodes
5. Extract inheritance graph: class → base class relationships
6. For each commit: identify changed symbols from patch, propagate through reference/call/inheritance graphs to find affected tests

**Precomputed Artifacts:**
- `symbol_table.json`: qualified_name → symbol metadata
- `reference_graph.json`: symbol → set of referencing symbols
- `call_graph.json`: function → set of called functions
- `inheritance_graph.json`: class → set of base classes

**Strengths:** Fine-grained precision; captures inheritance and decorator relationships; deterministic
**Weaknesses:** Static analysis is fundamentally incomplete for Python (dynamic dispatch, eval, decorators with runtime behavior); 49% call edge detection per PyCG; significant miss risk from dynamic features
**Expected Score Range:** 400–700s (higher precision but safety risk from dynamic features)
**Compliance:** Fully compliant

---

## 4. Architecture C — NameRTS-Inspired Name-Dependency Graph

**Philosophy:** Names are the universal abstraction in Python. A bipartite graph of code elements and names captures dependencies without requiring type inference or complete call graphs.

**Core Mechanism:**
1. Parse all Python source files to extract code elements (functions, classes, methods) and names (identifiers)
2. Build bipartite graph: code elements define names, code elements use names
3. For each commit: identify changed code elements, find names they define, propagate to all code elements that use those names (transitive closure)
4. Apply context-aware pruning: filter matches by defining file/class context to reduce false positives
5. Use baseline execution traces (or coverage proxy) to identify critical functions for pruning
6. Map affected code elements to tests

**Precomputed Artifacts:**
- `name_rts_graph.json`: code_elements and names with DEFINES/USES edges
- `critical_functions.json`: function → set of tests that call it (from baseline execution)

**Strengths:** Designed specifically for Python dynamic typing; 99.6% safety on 500-commit benchmark; avoids call-graph incompleteness; handles decorators and dynamic dispatch through name propagation
**Weaknesses:** Pruning degraded without multi-revision execution traces; common names ("parse", "run") cause large dependency cascades; requires careful context-aware pruning
**Expected Score Range:** 350–550s (strong individual architecture)
**Compliance:** Fully compliant

---

## 5. Architecture D — Coverage-Graph Hybrid

**Philosophy:** Coverage provides the most precise evidence for executed code. Static analysis layers (import, name, call) provide safety for code not in the baseline coverage. Union all layers for defense in depth.

**Core Mechanism:**
1. **Layer 1 (Coverage):** Function-level coverage map from baseline test execution. Changed functions → look up tests. Highest precision.
2. **Layer 2 (Import):** Module import graph. Changed modules → tests that import them. Module-level safety net.
3. **Layer 3 (NameRTS):** Bipartite name graph. Changed code elements → propagate through name usage. Symbol-level precision for dynamic features.
4. **Layer 4 (Call Graph):** AST Call node analysis. Changed functions → reverse reachability in call graph. Supplementary precision.
5. **Union:** Monotonic union of all layers. No layer removes tests.

**Precomputed Artifacts:**
- `coverage_map.json`: function → set of test numbers
- `import_graph.json`: module → set of importing test modules
- `name_rts_graph.json`: bipartite code_element/name graph
- `call_graph.json`: function → set of callers

**Strengths:** Defense in depth — each layer catches dependencies others miss; coverage provides highest precision; import graph catches module-level relationships; NameRTS handles Python dynamic features
**Weaknesses:** Multiple layers increase build complexity and time; union may over-select if layers have independent false positives; call graph may add little marginal value
**Expected Score Range:** 300–500s (best balance of safety and precision)
**Compliance:** Fully compliant

---

## 6. Architecture E — Uncertainty-Aware Risk-Stratified Selection

**Philosophy:** Not a standalone architecture but an overlay on any selection mechanism. Classify changes by confidence level and apply conservative fallback when evidence is weak. The 300-second miss penalty makes over-selection always preferable to under-selection.

**Core Mechanism:**
1. Analyze each commit patch for risk factors:
   - Number of files changed
   - Number of lines changed
   - Core module involvement (parser.py, expressions.py, optimizer/)
   - Dynamic feature indicators (eval, getattr, dynamic imports, decorators)
   - Infrastructure changes (conftest.py, fixtures)
2. Classify into risk levels: LOW, MEDIUM, HIGH, CRITICAL
3. Apply fallback based on risk level:
   - LOW: no additional tests beyond layer selection
   - MEDIUM: add all tests in changed modules
   - HIGH: add top 20% of tests by duration in changed modules
   - CRITICAL: add ALL tests in the suite
4. Thresholds calibrated on sample set to achieve zero misses with minimum over-selection

**Precomputed Artifacts:**
- `risk_thresholds.json`: calibrated risk classification rules

**Strengths:** Mathematical justification (0.17% break-even probability); enables aggressive precision in other layers because fallback catches edge cases; generalizes to unseen change types
**Weaknesses:** Thresholds may overfit to sample set; conservative fallback can significantly inflate score on high-risk commits; requires calibration experiment
**Expected Score Range:** Overlay — reduces Architecture D from 350–500s to 300–450s by preventing misses
**Compliance:** Fully compliant

---

## 7. Architecture F — Score-Aware Dynamic Worker Scheduling

**Philosophy:** Once tests are selected, the remaining optimization is purely mathematical: assign tests to workers to minimize makespan + worker penalty. This is independent of the selection architecture.

**Core Mechanism:**
1. For selected test set S with known durations d(t):
2. For w = 1 to min(8, |S|):
   a. Compute greedy LPT (Longest Processing Time first) assignment
   b. Calculate makespan M(w) = max worker load
   c. Calculate cost C(w) = M(w) + 2000w
3. Select w* = argmin C(w)
4. Output worker assignments

**Precomputed Artifacts:** None (algorithmic only)

**Strengths:** Near-optimal scheduling (Graham's 11/9 bound); dynamic worker selection saves 60–100s total vs fixed strategy; very low CPU overhead (< 1ms); deterministic
**Weaknesses:** Only effective when test durations are known and accurate; cannot compensate for unsafe selection
**Expected Score Impact:** -60 to -100s total across 30 commits vs fixed 3-worker strategy
**Compliance:** Fully compliant

---

## 8. Architecture Comparison at a Glance

| Aspect | A (Conservative) | B (AST Static) | C (NameRTS) | D (Hybrid) | E (Uncertainty) | F (Scheduling) |
|---|---|---|---|---|---|---|
| **Primary Mechanism** | File coverage + import | Symbol reference + call graph | Bipartite name graph | Coverage + import + name + call | Risk-stratified fallback | Greedy LPT bin-packing |
| **Granularity** | File-level | Symbol-level | Symbol-level | Function-level | Commit-level | Test-level |
| **Safety** | High | Medium | Very High | Very High | Maximum | N/A |
| **Precision** | Low | Medium | High | High | Medium (by design) | N/A |
| **Build Complexity** | Low | Medium | Medium | High | Low | None |
| **Runtime Speed** | Very Fast | Fast | Fast | Medium | Very Fast | Very Fast |
| **Generalization** | Medium | Low | High | High | Very High | High |
| **Expected Score** | 500–800s | 400–700s | 350–550s | 300–500s | Overlay (-50–100s) | -60–100s savings |
| **Compliance** | Full | Full | Full | Full | Full | Full |

---

## 9. Recommended Architectures

### Primary Recommendation: D + E + F
- **D (Hybrid Coverage-Graph):** Multi-layer selection for safety and precision
- **E (Uncertainty-Aware Fallback):** Safety guarantee against edge cases
- **F (Dynamic Scheduling):** Mathematical optimization of worker allocation

**Rationale:** Each component addresses a distinct scoring dimension. D minimizes makespan through precision. E prevents the catastrophic 300-second miss penalty. F minimizes the 2000ms-per-worker penalty. Together they provide the strongest balance of safety, precision, and efficiency.

### Simplified Fallback: A + E + F
If build-time map construction exceeds the 10-minute limit or if experiments show that coverage + import + fallback achieves > 90% recall:
- **A (Conservative Baseline):** File-level coverage + import + fixture
- **E (Uncertainty-Aware Fallback):** Safety net for dynamic features and core modules
- **F (Dynamic Scheduling):** Worker optimization

**Rationale:** Simpler to implement and debug. Lower build-time risk. May be sufficient if the precision loss from file-level granularity is offset by aggressive fallback and scheduling optimization.

### Emergency Fallback: C + F
If coverage recording fails entirely:
- **C (NameRTS-Inspired):** Name-based dependency propagation
- **F (Dynamic Scheduling):** Worker optimization

**Rationale:** NameRTS alone achieves 99.6% safety on benchmark. Without coverage, it becomes the primary precision mechanism. Less precise than the hybrid but still competitive.
