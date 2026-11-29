# RWX Blast Radius — Architecture Portfolio

**Protocol:** P07
**Date:** 2026-11-21

---

## 1. Seven Architectures Explored

P07 investigates seven distinct technical approaches to the RWX Blast Radius test selection problem. Each architecture is evaluated against eleven criteria on a 1–10 scale. Scores are engineering judgments based on research evidence, technical analysis, and the official scoring function — not fabricated benchmark results.

---

## 2. Architecture A — Conservative Baseline Selector

**Core Mechanism:** File-level coverage maps + import graph + fixture map with conservative dependency expansion.

**Description:** The simplest safe approach. For each commit, identify changed files. Use coverage to find tests that executed changed files. Use import graph to find tests that import changed modules. Add fixture-dependent tests. Apply conservative fallback for uncertain changes.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | 8 | Coverage + import + fixture catches most dependencies; conservative fallback adds safety |
| Precision | 4 | File-level granularity over-selects; many tests selected unnecessarily |
| CPU Cost | 9 | Very low runtime overhead; simple lookups |
| Memory | 9 | Small maps; file-level is compact |
| Build Time | 9 | Coverage recording + import extraction is straightforward |
| Runtime | 9 | < 1 second per commit |
| Complexity | 9 | Simple to implement and debug |
| Compliance | 10 | Fully compliant; no prohibited techniques |
| Generalization | 7 | File-level may miss line/function-specific dependencies |
| Maintainability | 9 | Easy to understand and modify |
| Scoring Potential | 6 | Likely 150–250s; safe but over-selects significantly |

**Total: 89/110 | Weighted (safety 3x, precision 2x): 69/90**

**Verdict:** Viable as a minimum viable comparator and fallback. Not sufficient for first place due to precision limitations.

---

## 3. Architecture B — AST Static Analysis

**Core Mechanism:** Python AST parsing to extract symbols, definitions, references, and call relationships; propagate changes through static dependency graph.

**Description:** Parse all Python files to build a static dependency graph of classes, functions, methods, and their relationships. For each commit, identify changed symbols. Propagate through the graph to find affected tests. Use import relationships for module-level reachability.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | 6 | Static analysis misses dynamic dispatch, decorators, eval, dynamic imports; significant miss risk |
| Precision | 6 | Symbol-level granularity is better than file-level but static analysis is incomplete for Python |
| CPU Cost | 6 | AST parsing all files is O(n); graph construction O(n²) worst case |
| Memory | 6 | Symbol-level graph is larger than file-level |
| Build Time | 6 | AST parsing + graph construction takes time |
| Runtime | 7 | Graph traversal is fast but graph may be large |
| Complexity | 5 | Requires understanding Python AST, symbol resolution, and graph algorithms |
| Compliance | 10 | Fully compliant |
| Generalization | 5 | Static analysis fails on dynamic Python features; unseen changes may expose blind spots |
| Maintainability | 5 | Complex graph logic; hard to debug misses |
| Scoring Potential | 5 | 180–300s; precision gains offset by safety risks |

**Total: 71/110 | Weighted: 53/90**

**Verdict:** Interesting as a supplementary layer but unsafe as primary mechanism due to Python's dynamic nature. PyCG's 49% call edge detection is a warning sign.

---

## 4. Architecture C — NameRTS-Inspired Dependency Graph

**Core Mechanism:** Bipartite graph of code elements and names; definition edges + usage edges; context-aware pruning; dependency propagation from changed names to test-used names.

**Description:** Build a bipartite graph where nodes are code elements (functions, classes, methods) and names (identifiers). Edges connect code elements to the names they define and use. For a commit, extract changed names. Propagate through the graph to find tests whose used names reach changed names. Apply context-aware pruning to reduce false matches.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | 9 | Name-based propagation conservatively handles Python dynamic features; 99.6% safety reported on benchmark |
| Precision | 8 | Context-aware pruning reduces false matches; finer than file-level |
| CPU Cost | 7 | Graph construction O(files × avg_names); runtime O(reachable_edges) |
| Memory | 7 | Bipartite graph is larger than file-level but smaller than line-level coverage |
| Build Time | 7 | Requires AST parsing + name extraction + graph building |
| Runtime | 7 | Reachability analysis per test is fast but graph may be large |
| Complexity | 6 | Bipartite graph + pruning requires careful implementation |
| Compliance | 10 | Fully compliant; general static analysis |
| Generalization | 8 | Name-based approach handles unseen changes well; names are stable across commits |
| Maintainability | 7 | Graph structure is well-defined; pruning logic needs care |
| Scoring Potential | 9 | 120–160s; strong safety + good precision |

**Total: 95/110 | Weighted: 76/90**

**Verdict:** Strongest individual architecture. Name-based propagation is specifically designed for Python's dynamic typing. The 99.6% safety benchmark is compelling.

---

## 5. Architecture D — Hybrid Coverage + Static Graph

**Core Mechanism:** Coverage map as primary precision layer + import graph + NameRTS graph + call graph as supplementary safety layers; union of all selections.

**Description:** Use coverage map to select tests that executed changed code (most precise). Use import graph to catch tests in changed modules not in coverage. Use NameRTS graph for symbol-level dependencies. Use call graph for supplementary precision. Union all layers for final selection.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | 9 | Defense in depth; each layer catches different dependencies; union is safer than any single layer |
| Precision | 8 | Coverage is most precise; other layers add only missing tests |
| CPU Cost | 6 | Loading and unioning multiple maps adds overhead |
| Memory | 6 | Multiple maps increase total size |
| Build Time | 6 | Building all maps at build time is complex |
| Runtime | 6 | Union of 3–4 layers per commit |
| Complexity | 5 | Integration of multiple layers requires careful design |
| Compliance | 10 | Fully compliant |
| Generalization | 8 | Multiple layers provide redundancy for unseen changes |
| Maintainability | 6 | More components to debug; but each layer is independently verifiable |
| Scoring Potential | 9 | 120–150s; best balance of safety and precision |

**Total: 93/110 | Weighted: 75/90**

**Verdict:** Best overall architecture when combined with uncertainty-aware fallback. The multi-layer approach provides defense in depth that single-layer approaches cannot match.

---

## 6. Architecture E — Uncertainty-Aware Conservative Selection

**Core Mechanism:** Tiered confidence system based on evidence strength; conservative fallback for uncertain changes.

**Description:** Classify each changed element by confidence level. Tier 1 (strong evidence): coverage-selected tests — high confidence, include as primary. Tier 2 (indirect evidence): import + name-selected tests — medium confidence, include as supplementary. Tier 3 (uncertain): dynamic features, core module changes — add all tests in changed modules. Tier 4 (critical): parser.py, expressions.py, conftest.py — add ALL tests.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | 10 | Conservative fallback ensures zero misses on high-risk changes |
| Precision | 7 | Over-selects on uncertain changes but preserves safety |
| CPU Cost | 7 | Risk classification is fast; simple rule-based heuristics |
| Memory | 8 | Risk thresholds are small JSON config |
| Build Time | 8 | Threshold calibration on sample set |
| Runtime | 8 | O(1) risk classification per commit |
| Complexity | 6 | Rule-based but requires careful threshold calibration |
| Compliance | 10 | Fully compliant; general heuristics |
| Generalization | 8 | Conservative fallback generalizes to unseen changes |
| Maintainability | 7 | Rules are auditable and adjustable |
| Scoring Potential | 9 | 120–150s; safety guarantee enables aggressive precision elsewhere |

**Total: 98/110 | Weighted: 80/90**

**Verdict:** Essential as a safety overlay on any selection architecture. The 300-second miss penalty makes this the most important component for scoring.

---

## 7. Architecture F — Score-Aware Worker Scheduling

**Core Mechanism:** Greedy LPT bin-packing with dynamic worker count selection based on cost minimization.

**Description:** For selected tests, compute greedy LPT schedule for w = 1 to min(8, num_tests). Cost(w) = max_worker_load_ms + 2000 * w + CPU_overhead_ms. Select w with minimum cost. Assign tests to workers using largest-first greedy bin-packing.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | N/A | Scheduling does not affect safety |
| Precision | N/A | Scheduling does not affect precision |
| CPU Cost | 9 | Greedy LPT is O(n log n); negligible for small n |
| Memory | 9 | Minimal memory footprint |
| Build Time | 9 | No build-time overhead |
| Runtime | 9 | < 1ms for 1000 tests |
| Complexity | 9 | Simple algorithm; well-understood |
| Compliance | 10 | Fully compliant |
| Generalization | 9 | Works for any test set size |
| Maintainability | 9 | Easy to understand and modify |
| Scoring Potential | 8 | 20–60s total savings; meaningful for first place |

**Total: N/A (scheduling only) | Standalone: 81/90 for scoring contribution**

**Verdict:** Important secondary optimization. Saves 20–60 seconds total — meaningful in a race decided by single-digit seconds.

---

## 8. Architecture G — Incremental Hybrid Intelligence

**Core Mechanism:** All layers from D + incremental change propagation + cached baseline metadata + adaptive layer activation.

**Description:** Precompute all baseline metadata (coverage, import, name, call, fixture maps). At runtime, incrementally compute change impact by only analyzing changed files. Activate layers based on change characteristics (e.g., only run NameRTS propagation if changed files contain dynamic features). Cache intermediate results across commits.

**Scoring (1–10):**

| Criterion | Score | Reason |
|---|---|---|
| Safety | 9 | Same as D but with adaptive activation that might miss edge cases |
| Precision | 8 | Same as D; adaptive activation could reduce over-selection |
| CPU Cost | 5 | Incremental analysis adds complexity; caching management overhead |
| Memory | 5 | Cached intermediate results increase memory |
| Build Time | 5 | More complex build with caching infrastructure |
| Runtime | 5 | Incremental computation may not be faster than loading precomputed maps |
| Complexity | 4 | Most complex architecture; many moving parts |
| Compliance | 10 | Fully compliant |
| Generalization | 7 | Adaptive activation might fail on unseen change patterns |
| Maintainability | 4 | Complex caching and adaptive logic; hard to debug |
| Scoring Potential | 8 | 120–150s; marginal improvement over D not worth complexity |

**Total: 77/110 | Weighted: 62/90**

**Verdict:** Over-engineered for the problem. Precomputed maps loaded at runtime are already fast. Incremental analysis adds complexity without proportional benefit. Not recommended.

---

## 9. Comparative Summary Matrix

| Criterion | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| Safety | 8 | 6 | 9 | 9 | 10 | — | 9 |
| Precision | 4 | 6 | 8 | 8 | 7 | — | 8 |
| CPU Cost | 9 | 6 | 7 | 6 | 7 | 9 | 5 |
| Memory | 9 | 6 | 7 | 6 | 8 | 9 | 5 |
| Build Time | 9 | 6 | 7 | 6 | 8 | 9 | 5 |
| Runtime | 9 | 7 | 7 | 6 | 8 | 9 | 5 |
| Complexity | 9 | 5 | 6 | 5 | 6 | 9 | 4 |
| Compliance | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Generalization | 7 | 5 | 8 | 8 | 8 | 9 | 7 |
| Maintainability | 9 | 5 | 7 | 6 | 7 | 9 | 4 |
| Scoring Potential | 6 | 5 | 9 | 9 | 9 | 8 | 8 |
| **Total** | **89** | **71** | **95** | **93** | **98** | **81*** | **77** |

*F score is for scoring contribution only; not directly comparable to selection architectures.

### Weighted Scores (Safety 3x, Precision 2x, Scoring Potential 2x, others 1x)

| Architecture | Weighted Score |
|---|---|
| E — Uncertainty-Aware | 80/90 |
| C — NameRTS-Inspired | 76/90 |
| D — Hybrid Coverage+Static | 75/90 |
| F — Worker Scheduling | 81/90* |
| A — Conservative Baseline | 69/90 |
| G — Incremental Hybrid | 62/90 |
| B — AST Static Analysis | 53/90 |

---

## 10. Architecture Ranking by Role

### Strongest Individual Selection Architecture: C (NameRTS-Inspired)
Highest safety and precision for a single-layer approach. The bipartite name graph is specifically designed for Python.

### Strongest Hybrid Selection Architecture: D+E (Hybrid Coverage+Static + Uncertainty Fallback)
Best balance of safety, precision, and scoring potential. Multi-layer fusion with conservative fallback provides defense in depth.

### Safest Architecture: E (Uncertainty-Aware Conservative Selection)
As an overlay on any selection mechanism, the tiered confidence system with conservative fallback maximizes safety. The 300-second miss penalty makes this the most important component.

### Fastest Plausible Architecture: A (Conservative Baseline)
Simplest to implement with lowest overhead. Could be built and submitted in hours. But likely insufficient for first place due to precision limitations.

### Best Balance of Safety and Score: D+E+F (Hybrid Selection + Uncertainty + Dynamic Scheduling)
The recommended winning architecture. Combines the precision of coverage, the Python-specific safety of NameRTS, the module-level safety of import graph, and the mathematical optimization of dynamic worker scheduling.

### Most Promising Novel Improvement: Adaptive Risk Stratification
Calibrating risk thresholds on the 30 sample commits to find the most aggressive settings that still achieve zero misses. This is a data-driven optimization that directly improves the score without adding algorithmic complexity.

### Strongest Counterargument to Preferred Architecture
The D+E+F hybrid may be over-engineered. A simpler coverage + import + conservative fallback approach (A enhanced with E) might achieve 90%+ recall with significantly less implementation risk. If experiments show that coverage + import + fallback alone achieves > 90% recall, the additional layers (NameRTS, call graph) may not justify their build-time and complexity cost.
