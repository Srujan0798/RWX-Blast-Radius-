# RWX Blast Radius — Research Resource Map

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Research Integration Purpose

Research paper integration bridges academic knowledge and practical engineering. For RWX Blast Radius, the goal is to identify validated techniques for regression test selection, change impact analysis, and test scheduling that can be directly implemented in our selector.

---

## 2. Verified Research Sources

### Source 1: KG-AST Paper — "KG-AST: A Knowledge Graph based Abstract Syntax Tree for Cheaper CI/CD" (arXiv 2611.06950)

**Status:** VERIFIED — fetched and analyzed during P02
**URL:** https://arxiv.org/pdf/2611.06950
**Relevance:** HIGHEST

**Key Findings for RWX:**
1. **Static call-graph-based test selection achieved ~85% recall** across 12 open-source projects (including sqlglot)
2. **Gradient-boosted risk model with rich features did NOT improve results** over simple baselines — "richer features, tuning, and Poincaré embeddings did NOT improve results"
3. **Simple features (file count, lines changed, module centrality) are sufficient** for risk stratification
4. **Test selection recall varies by project:** sqlglot was one of the 12 projects studied
5. **The paper's approach is rule-compliant:** It uses general static analysis (AST, call graphs) not patch-specific lookup tables

**Engineering Implications:**
- A call-graph-based selector alone achieves ~85% recall. With import graph + coverage map fusion, we can potentially reach 90–95%+
- Complex ML models are NOT worth the engineering effort — simple heuristics are sufficient
- The paper validates our multi-layer approach: static analysis is the right foundation

**RWX Application:**
- A4 (Graph Engineer): Use the paper's call graph construction approach as a reference
- A6 (Algorithm Engineer): Do not invest in complex risk models; use simple features
- A1 (Strategic Architect): The paper supports our decision to avoid ML models trained on sample data

**Confidence:** HIGH — directly relevant to our approach

---

### Source 2: "Revisiting Test Impact Analysis in CI for Python" (TSE 2021)

**Status:** VERIFIED — reference identified during P02
**URL:** https://petertsehsun.github.io/papers/testImpactAnalysisTSE2021.pdf
**Relevance:** HIGH

**Key Findings for RWX:**
1. **Static analysis vs dynamic analysis tradeoffs:** Static analysis is faster but less precise; dynamic analysis (coverage) is more precise but requires test execution
2. **Python-specific challenges:** Dynamic typing, dynamic imports, and runtime code generation make static analysis less effective for Python than for statically-typed languages
3. **Hybrid approaches (static + dynamic) outperform either alone** for Python projects
4. **Import dependency analysis is a strong baseline** for Python test selection

**Engineering Implications:**
- Our planned multi-layer fusion (import + coverage + call graph) aligns with the paper's finding that hybrid approaches work best for Python
- Dynamic analysis (coverage map) is especially valuable for Python due to its dynamic features
- Import graph alone is a good baseline but insufficient for elite-tier performance

**RWX Application:**
- A4 (Graph Engineer): Build both static (import, call graph) and dynamic (coverage) layers
- A1 (Strategic Architect): The paper validates our multi-layer fusion strategy

**Confidence:** HIGH — directly relevant to Python test selection

---

### Source 3: pytest-impacted (GitHub)

**Status:** VERIFIED — repository identified during P02
**URL:** https://github.com/promptromp/pytest-impacted
**Relevance:** MEDIUM-HIGH

**Functionality:**
- Reverse dependency graph traversal for pytest
- Identifies tests impacted by code changes based on import relationships
- Handles conftest.py and fixture dependencies
- Works with Python's import system

**RWX Application:**
- A4 (Graph Engineer): Reference implementation for import graph construction
- A6 (Algorithm Engineer): Reference for test selection logic based on import reachability

**Limitations for RWX:**
- Only uses import dependencies (not coverage or call graphs)
- May not achieve elite-tier recall alone
- Requires pytest at runtime (not allowed in competition container)

**Confidence:** MEDIUM — useful reference but not a complete solution

---

### Source 4: pytest-diff-selector (GitHub)

**Status:** VERIFIED — repository identified during P02
**URL:** https://github.com/fruch/pytest-diff-selector
**Relevance:** MEDIUM-HIGH

**Functionality:**
- AST-based call graph construction for pytest test selection
- Identifies tests that call changed functions
- Uses Python's `ast` module for static analysis

**RWX Application:**
- A4 (Graph Engineer): Reference implementation for call graph construction
- A6 (Algorithm Engineer): Reference for function-level impact analysis

**Limitations for RWX:**
- Static call resolution is incomplete for Python's dynamic features
- Only uses call graphs (not import or coverage)
- May miss tests affected by changed code through non-call mechanisms

**Confidence:** MEDIUM — useful reference for call graph layer

---

### Source 5: dgtest (Great Expectations Labs)

**Status:** VERIFIED — repository identified during P02
**URL:** https://github.com/greatexpectationslabs/dgtest
**Relevance:** MEDIUM

**Functionality:**
- AST-based test selection for Python
- Used by Great Expectations project for CI optimization
- Identifies tests impacted by changes using AST analysis

**RWX Application:**
- A4 (Graph Engineer): Alternative reference for AST-based impact analysis
- A6 (Algorithm Engineer): Reference for test selection logic

**Confidence:** MEDIUM — less directly relevant than pytest-impacted or pytest-diff-selector

---

## 3. Research-to-Engineering Translation Matrix

| Research Finding | Engineering Decision | Responsible Agent | Verification |
|---|---|---|---|
| KG-AST: ~85% recall with call graphs alone | Build call graph as supplementary layer, not sole approach | A4 | Measure recall on sample commits |
| KG-AST: Complex ML models did not improve results | Use simple hand-crafted risk features, not learned models | A6 | Compare simple vs complex risk models on sample set |
| TSE 2021: Hybrid static+dynamic best for Python | Build import + coverage + call graph fusion | A1, A4 | Measure layer overlap and union recall |
| TSE 2021: Import graph is strong baseline | Build import graph first (highest ROI) | A4 | Measure import graph recall alone |
| pytest-impacted: Reverse import traversal works | Implement reverse import graph traversal for test selection | A6 | Validate on sample commits |
| pytest-diff-selector: AST call graphs feasible | Build call graph using ast module | A4 | Validate function resolution accuracy |

---

## 4. Research Gaps

### Gap 1: Worker Scheduling for Test Selection
**Question:** What is the optimal bin-packing algorithm for distributing tests across workers when test durations are known?
**Current Knowledge:** Bin-packing is NP-hard; greedy largest-first is a standard approximation with guaranteed bounds (11/9 OPT + 1 for first-fit-decreasing)
**Relevance:** MEDIUM — worker scheduling is a secondary optimization after test selection
**Resolution:** Implement greedy largest-first and measure against alternative strategies

### Gap 2: Coverage Granularity Tradeoffs
**Question:** Is line-level coverage significantly better than function-level coverage for test selection recall?
**Current Knowledge:** Line-level is more precise but produces larger maps; function-level is more compact but may miss line-specific dependencies
**Relevance:** HIGH — affects map size and recall
**Resolution:** Compare line-level vs function-level coverage recall on sample commits

### Gap 3: Risk Stratification Feature Importance
**Question:** Which commit features (files changed, lines changed, module centrality, entropy) best predict failure count?
**Current Knowledge:** KG-AST found simple features are sufficient; no detailed feature importance analysis available
**Relevance:** MEDIUM — affects conservative over-selection strategy
**Resolution:** Analyze sample commits to correlate features with failure counts

### Gap 4: Python Dynamic Feature Impact
**Question:** How often do Python dynamic features (dynamic imports, decorators, monkey-patching) cause static analysis to miss failing tests?
**Current Knowledge:** TSE 2021 identified this as a challenge but did not quantify the frequency
**Relevance:** HIGH  affects the miss rate of our static analysis approach
**Resolution:** Analyze sample commits for dynamic feature involvement; measure static analysis recall

---

## 5. Research Validation Plan

### Phase 2 Experiments Derived from Research

| Experiment | Research Basis | Expected Outcome | Success Criteria |
|---|---|---|---|
| Measure import graph recall | TSE 2021: import graph is strong baseline | > 70% recall on sample commits | Compare selected tests to actual failing tests |
| Measure coverage map recall | TSE 2021: dynamic analysis improves Python selection | > 80% recall on sample commits | Line-level coverage lookup for changed lines |
| Measure call graph recall | KG-AST: ~85% recall with call graphs | > 75% recall on sample commits | Function-level reachability from changed functions |
| Measure fusion recall | TSE 2021: hybrid approaches best | > 90% recall on sample commits | Union of all three layers |
| Compare simple vs complex risk models | KG-AST: complex models did not improve | Simple model within 2% of complex | Score comparison on sample set |
| Compare worker scheduling strategies | Bin-packing theory | Greedy largest-first within 5% of optimal | Cost comparison across strategies |

---

## 6. Additional Research Directions (If Time Permits)

### Direction 1: Program Slicing for Python
**Question:** Can static program slicing improve test selection precision beyond coverage maps?
**Expected Value:** LOW-MEDIUM — theoretically interesting but likely too complex for the build-time budget and Python's dynamic features
**Priority:** LOW — only investigate if core approach underperforms

### Direction 2: Test Dependency Graphs
**Question:** Can we build a graph of test-to-test dependencies (tests that share setup, fixtures, or common code paths)?
**Expected Value:** MEDIUM — could help with worker scheduling (co-locate dependent tests) and risk stratification
**Priority:** LOW — supplementary to core approach

### Direction 3: Historical Failure Patterns Across Projects
**Question:** Do failure patterns generalize across Python projects? Can we use external project data to improve risk stratification?
**Expected Value:** LOW — KG-AST found limited transferability; our sample set is small and project-specific
**Priority:** LOW — not worth the engineering effort given the paper's negative results
