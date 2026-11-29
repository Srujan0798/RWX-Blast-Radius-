# Research to Architecture Mapping

**Protocol:** P07
**Date:** 2026-11-21

---

## 1. Purpose

This document maps each research finding from P05 to the specific architectural decisions, algorithms, and components in the winning architecture (D + E + F). Every claim in the architecture must be traceable to a research source or a formally justified technical inference.

---

## 2. Mapping by Research Source

### 2.1 Rothermel & Harrold (1997) — Safe Regression Test Selection

**Research Finding:** Safety is the primary property of RTS. A safe technique selects all tests that could be affected by a change. The miss penalty dominates all optimization.

**Architecture Mapping:**
- **Architecture E (Uncertainty-Aware Selection):** Tiered confidence system with conservative fallback ensures safety is prioritized over precision.
- **Architecture D (Hybrid Coverage-Graph):** Monotonic union of layers ensures adding layers never removes tests, preserving safety.
- **Decision D36:** Core module fallback rule — any change to parser.py or expressions.py triggers full-suite selection.

**Evidence Classification:** VERIFIED FACT — Formal proof in TOSEM 1997.

---

### 2.2 Yoo & Harman (2012) — Regression Testing Survey

**Research Finding:** No single RTS technique is universally superior. The best technique depends on the project characteristics, change types, and cost model.

**Architecture Mapping:**
- **Architecture D (Hybrid):** Multi-layer fusion combines multiple techniques because no single layer is sufficient for all change types.
- **Architecture Portfolio:** Seven architectures evaluated to find the best combination for RWX's specific constraints.

**Evidence Classification:** RESEARCH RESULT — Survey of 201 references.

---

### 2.3 NameRTS (Wang, Pradel, Liu, 2026) — arXiv:2605.25356

**Research Finding:** Name-based dependency propagation achieves 99.6% safety and 69.90% test-file skipping on 500 commits across 10 Python projects. Bipartite graph of code elements and names avoids Python call-graph incompleteness.

**Architecture Mapping:**
- **Architecture C (NameRTS-Inspired):** Bipartite graph with DEFINES and USES edges.
- **Architecture D (Hybrid):** Layer 3 — NameRTS graph for symbol-level precision and Python dynamic feature handling.
- **Decision D27:** NameRTS name-based dependency propagation as core Python-specific layer.
- **Hypothesis H6:** NameRTS pruning with baseline traces provides > 85% recall.

**Evidence Classification:** RESEARCH RESULT — 500 commits, 10 projects. RWX-specific validation required (E6).

---

### 2.4 KG-AST (Yeung, 2026) — arXiv:2611.06950

**Research Finding:** Simple features (files changed, lines changed, module centrality) achieve ~85% recall. Complex ML models (gradient boosting, Poincaré embeddings) did NOT improve results.

**Architecture Mapping:**
- **Architecture E (Uncertainty-Aware):** Hand-crafted risk stratification using simple commit features instead of learned models.
- **Decision D29:** Hand-crafted risk stratification over learned models.
- **Hypothesis H3:** Hand-crafted risk stratification achieves zero misses on sample commits.

**Evidence Classification:** RESEARCH RESULT — 12 projects including sqlglot.

---

### 2.5 Ekstazi (Gligoric et al., ISSTA 2015)

**Research Finding:** Dynamic file dependency tracking achieves 32% average time reduction on 615 Java revisions. Per-test file checksum tracking is safe and effective.

**Architecture Mapping:**
- **Architecture D (Hybrid):** Layer 1 — Coverage map serves as Python equivalent of Ekstazi's file dependency tracking.
- **Decision D28:** Coverage map as primary precision layer.
- **Hypothesis H2:** Coverage map is the primary selection layer.

**Evidence Classification:** RESEARCH RESULT — 615 Java revisions. Principle transferable to Python via coverage.

---

### 2.6 PyCG (Salis et al., ICSE 2021)

**Research Finding:** PyCG detects only 49% of call edges vs DynaPyt at runtime. Fails on 11 of 50 real-world Python projects (22% failure rate).

**Architecture Mapping:**
- **Architecture D (Hybrid):** Layer 4 — Call graph is supplementary only, never primary.
- **Decision D33:** Call graph as supplementary layer only.
- **Hypothesis H7:** Call graph marginal contribution is < 5%.

**Evidence Classification:** RESEARCH RESULT — 50 Python projects evaluated.

---

### 2.7 ISSTA 2024 LRTS (Cheng et al.)

**Research Finding:** Simple heuristics (prioritizing faster tests that recently failed) outperform sophisticated TCP methods on 21,255 CI builds across 10 projects.

**Architecture Mapping:**
- **Architecture F (Worker Scheduling):** Greedy LPT bin-packing with dynamic worker count selection.
- **Decision D30:** Dynamic worker selection with greedy LPT bin-packing.
- **Hypothesis H4:** Dynamic worker selection saves 2060s over fixed strategy.

**Evidence Classification:** RESEARCH RESULT — 59 techniques, 21,255 builds.

---

### 2.8 TSE 2021 Python TIA (Tse et al.)

**Research Finding:** Hybrid static+dynamic approaches are best for Python test impact analysis. Import graph is a strong baseline; coverage provides the most precise layer.

**Architecture Mapping:**
- **Architecture D (Hybrid):** Coverage (dynamic) + import graph (static) + NameRTS (static) fusion.
- **Decision D28:** Coverage map as primary precision layer; import graph and name-based as supplementary safety layers.
- **Hypothesis H1:** Multi-layer fusion achieves > 90% recall.

**Evidence Classification:** RESEARCH RESULT — Python-specific TIA study.

---

### 2.9 DynaPyt (Eghbali & Pradel, FSE 2022)

**Research Finding:** General-purpose dynamic analysis framework for Python with 1.2x–16x runtime overhead.

**Architecture Mapping:**
- **Architecture D (Hybrid):** Coverage recording at build time (one-time cost) rather than runtime dynamic analysis.
- **CPU Optimization:** Build-time precomputation avoids runtime overhead.

**Evidence Classification:** RESEARCH RESULT — Dynamic analysis is feasible but has significant overhead.

---

## 3. Mapping by Architecture Component

### Component: Coverage Map (Layer 1)

| Research Source | Contribution | Evidence Strength |
|---|---|---|
| Ekstazi (Gligoric et al. 2015) | Dynamic dependency tracking principle | HIGH |
| TSE 2021 Python TIA | Coverage is most precise layer for Python | HIGH |
| NameRTS paper | Coverage indirectly captures dynamic features | MEDIUM |

### Component: Import Graph (Layer 2)

| Research Source | Contribution | Evidence Strength |
|---|---|---|
| TSE 2021 Python TIA | Import graph is strong baseline for Python | HIGH |
| NameRTS paper | File-level analysis limited by eager importing | HIGH |
| Rothermel & Harrold 1997 | Module-level dependencies are safe | HIGH |

### Component: NameRTS Graph (Layer 3)

| Research Source | Contribution | Evidence Strength |
|---|---|---|
| NameRTS (Wang et al. 2026) | 99.6% safety on 500 Python commits | HIGH |
| PyCG (Salis et al. 2021) | Call graphs 49% complete — NameRTS avoids this | HIGH |
| KG-AST (Yeung 2026) | Simple features sufficient; complex ML not needed | MEDIUM |

### Component: Call Graph (Layer 4)

| Research Source | Contribution | Evidence Strength |
|---|---|---|
| PyCG (Salis et al. 2021) | Call graphs 49% complete for Python | HIGH |
| NameRTS paper | Designed to avoid call-graph-based selection | HIGH |
| KG-AST (Yeung 2026) | ~85% recall with call graphs alone | MEDIUM |

### Component: Uncertainty-Aware Fallback (Architecture E)

| Research Source | Contribution | Evidence Strength |
|---|---|---|
| Rothermel & Harrold 1997 | Safety > precision; conservative over-selection justified | HIGH |
| KG-AST (Yeung 2026) | Simple features sufficient for risk stratification | HIGH |
| Official SCORING.md | 300s miss penalty dominates all optimization | VERIFIED |

### Component: Dynamic Worker Scheduling (Architecture F)

| Research Source | Contribution | Evidence Strength |
|---|---|---|
| Graham (1969) | LPT achieves 11/9-approximation for bin-packing | HIGH (theorem) |
| ISSTA 2024 LRTS | Simple heuristics outperform sophisticated methods | HIGH |
| Official SCORING.md | 2000ms per-worker penalty is large | VERIFIED |

---

## 4. Research Gaps and Unverified Claims

| Claim | Source | Status | Validation Required |
|---|---|---|---|
| NameRTS 99.6% safety transfers to sqlglot | NameRTS paper | UNVERIFIED | E4, E6 |
| Coverage is primary precision layer for sqlglot | TSE 2021 (general) | UNVERIFIED | E2, E3 |
| Function-level coverage within 5% of line-level | Technical inference | UNVERIFIED | E8 |
| Dynamic worker selection saves 20–60s total | Mathematical analysis | UNVERIFIED | E7 |
| Hybrid fusion achieves > 90% recall | Engineering judgment | UNVERIFIED | E4 |
| Risk thresholds achieve zero misses | Hypothesis | UNVERIFIED | E5 |
| Call graph adds < 5% marginal recall | Engineering judgment | UNVERIFIED | E9 |

---

## 5. Research-Derived vs Original Contributions

### Research-Derived Components
1. Bipartite name graph (NameRTS)
2. Dynamic dependency tracking principle (Ekstazi)
3. Greedy LPT bin-packing (Graham)
4. Safety > precision principle (Rothermel & Harrold)
5. Simple features sufficient (KG-AST)
6. Call graph incompleteness for Python (PyCG)

### Original Contributions (RWX-Specific)
1. Multi-layer fusion architecture (coverage + import + NameRTS + call graph)
2. Uncertainty-aware tiered fallback system calibrated on sample commits
3. Dynamic worker count selection with cost model
4. Function-level coverage as default granularity for Python
5. Context-aware NameRTS pruning with baseline trace proxy
6. Defense-in-depth safety architecture with monotonic union semantics
