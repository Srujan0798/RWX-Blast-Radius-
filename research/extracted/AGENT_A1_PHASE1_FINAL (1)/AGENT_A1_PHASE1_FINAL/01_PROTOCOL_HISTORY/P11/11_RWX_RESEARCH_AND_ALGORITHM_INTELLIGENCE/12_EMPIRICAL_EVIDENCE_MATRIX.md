# RWX Blast Radius — Empirical Evidence Matrix

**Protocol:** P05 — Research Area J
**Date:** 2026-11-21

---

## 1. Purpose

This document evaluates the empirical evidence supporting each candidate method for RWX Blast Radius. For each important paper, we assess: dataset availability, code availability, reproducibility, Python applicability, project size comparability, and threats to validity.

---

## 2. Evidence Matrix

### 2.1 NameRTS (Wang, Pradel, Liu, 2026)

| Criterion | Assessment |
|---|---|
| Dataset | AVAILABLE — 500 commits across 10 Python projects with ground-truth affected tests |
| Code | AVAILABLE — https://github.com/ZJU-CTAG/NameRTS (Apache 2.0) |
| Reproducibility | HIGH — Full replication package with environment specs, evaluation scripts, and ground truth |
| Python applicability | DIRECT — Evaluated on Python projects including scientific computing and web frameworks |
| Project size comparability | COMPARABLE — Projects range from medium to large (comparable to sqlglot) |
| Threats to validity | (1) Only 10 projects — may not generalize to all Python project types; (2) Ground truth depends on test execution, which may miss flaky tests; (3) Critical-function pruning requires execution traces, limiting applicability to contexts without prior runs |
| RWX relevance | HIGHEST — Directly addresses Python RTS with strong empirical evidence |

**Key evidence:**
- 69.90% average test-file skipping (vs BabelRTS 28.36%)
- 45.59% end-to-end testing time reduction
- 99.6% safety (all affected tests selected for 99.6% of commits)
- Evaluated on 500 real-world commits

---

### 2.2 KG-AST (Yeung, 2026)

| Criterion | Assessment |
|---|---|
| Dataset | PARTIAL — 155 projects in 11 languages, but test selection data limited to 12 projects including sqlglot |
| Code | NOT AVAILABLE — arXiv preprint only; no public repository identified |
| Reproducibility | LOW-MEDIUM — Concepts described but implementation not publicly available |
| Python applicability | PARTIAL — Evaluated on 12 projects including sqlglot; cross-language model |
| Project size comparability | COMPARABLE — sqlglot is one of the evaluated projects |
| Threats to validity | (1) Budget metric assumes heavy tests catch bugs — may not hold; (2) Labels are noisy (SZZ algorithm); (3) No CI minutes measured; (4) Static call-graph selector evaluated on only 67 fix commits |
| RWX relevance | HIGH — Key finding that simple features outperform complex models; sqlglot-specific recall data |

**Key evidence:**
- Static call-graph selection achieves ~85% recall across 12 projects
- Complex ML models (gradient boosting with rich features) did NOT improve results
- Poincaré embeddings added no measurable value
- About 12 training projects saturate the model

---

### 2.3 Ekstazi (Gligoric, Eloussi, Marinov, ISSTA 2015)

| Criterion | Assessment |
|---|---|
| Dataset | AVAILABLE — 615 revisions of 32 Java projects |
| Code | AVAILABLE — https://github.com/gliga/ekstazi (Apache 2.0) |
| Reproducibility | HIGH — Well-documented, widely adopted in industry |
| Python applicability | INDIRECT — Java-specific implementation; principles transferable to Python |
| Project size comparability | COMPARABLE — Projects range from 7K to 920K LOC (sqlglot is within this range) |
| Threats to validity | (1) Java-only evaluation — Python's dynamic features may change results; (2) File-level granularity may be too coarse for Python's eager importing; (3) No formal safety proof (left as future work) |
| RWX relevance | MEDIUM-HIGH — Dynamic dependency tracking principle is directly applicable; coverage map is Python equivalent |

**Key evidence:**
- 32% average end-to-end time reduction
- 54% for longer-running test suites
- 47% when collection phase performed offline
- Adopted by Apache Camel, Apache Commons Math, Apache CXF

---

### 2.4 PyCG (Salis et al., ICSE 2021)

| Criterion | Assessment |
|---|---|
| Dataset | AVAILABLE — 1,278 Python programs from GitHub |
| Code | AVAILABLE — https://github.com/vitsalis/PyCG |
| Reproducibility | MEDIUM — Replication package available; some setup required |
| Python applicability | DIRECT — Python call graph generation |
| Project size comparability | COMPARABLE — Evaluated on real-world Python projects |
| Threats to validity | (1) Fails on 11 of 50 real-world projects; (2) Detects only 49% of call edges vs DynaPyt runtime; (3) Does not support eval, exec, dynamic code generation; (4) Cannot resolve attribute calls on built-in types |
| RWX relevance | MEDIUM — Negative evidence (call graphs are incomplete for Python) informs design decisions |

**Key evidence:**
- 49% edge detection vs DynaPyt at runtime (per NameRTS citation of Bouzenia et al. 2024)
- Fails on 22% of real-world projects
- Incomplete support for Python dynamic features

---

### 2.5 Rothermel & Harrold (TOSEM 1997, TSE 1998)

| Criterion | Assessment |
|---|---|
| Dataset | PARTIAL — C programs evaluated; small-scale |
| Code | NOT AVAILABLE — Conceptual framework only |
| Reproducibility | LOW — Early work; implementation details not preserved |
| Python applicability | INDIRECT — C-specific CFG-based analysis; concepts generalize |
| Project size comparability | NOT COMPARABLE — Small C programs; not comparable to sqlglot |
| Threats to validity | (1) Small programs; (2) C-specific; (3) No modern CI context; (4) Limited empirical validation |
| RWX relevance | MEDIUM — Foundational safety and precision definitions; formal framework for RTS |

**Key evidence:**
- Formal definition of safe RTS
- Proof that their technique is safe under certain conditions
- At least as precise as other safe techniques

---

### 2.6 Yoo & Harman Survey (STVR 2012)

| Criterion | Assessment |
|---|---|
| Dataset | N/A — Survey paper |
| Code | N/A — Survey paper |
| Reproducibility | N/A — Survey paper |
| Python applicability | GENERAL — Language-agnostic taxonomy |
| Project size comparability | N/A — Survey paper |
| Threats to validity | (1) Survey may miss recent advances; (2) No new empirical evidence presented |
| RWX relevance | MEDIUM — Taxonomy of minimization, selection, prioritization; identifies research gaps |

**Key evidence:**
- Clear distinction between minimization, selection, and prioritization
- Most selection techniques are modification-aware
- Dependency-based selection is the dominant paradigm

---

### 2.7 ISSTA 2024 LRTS (Cheng et al.)

| Criterion | Assessment |
|---|---|
| Dataset | AVAILABLE — LRTS dataset: 21,255 CI builds, 57,437 test-suite runs from 10 projects |
| Code | AVAILABLE — https://github.com/lrtsuser/LRTS |
| Reproducibility | HIGH — Dataset and evaluation scripts publicly available |
| Python applicability | INDIRECT — Evaluated on Jenkins CI projects (primarily Java) |
| Project size comparability | COMPARABLE — Large-scale open-source projects |
| Threats to validity | (1) Java-dominated dataset; (2) Jenkins CI specific; (3) TCP metrics may not transfer to RWX scoring model; (4) 59 techniques evaluated but only a subset are practically deployable |
| RWX relevance | LOW-MEDIUM — Validates that simple heuristics outperform sophisticated methods; not directly applicable to RWX selection problem |

**Key evidence:**
- 59 TCP techniques evaluated
- Faster tests that recently failed performed best
- Hybrid time+history techniques outperform sophisticated IR/ML methods
- 9 prior findings confirmed, 2 refuted, 3 new findings

---

### 2.8 TSE 2021 Python Test Impact Analysis

| Criterion | Assessment |
|---|---|
| Dataset | PARTIAL — Python projects evaluated but dataset not publicly identified |
| Code | NOT AVAILABLE — Paper only |
| Reproducibility | LOW-MEDIUM — Concepts described but no public replication package |
| Python applicability | DIRECT — Python-specific test impact analysis |
| Project size comparability | COMPARABLE — Python projects including web frameworks |
| Threats to validity | (1) Limited project sample; (2) No ground truth for affected tests; (3) Evaluation metrics may not match RWX |
| RWX relevance | MEDIUM-HIGH — Validates that hybrid static+dynamic approaches work best for Python; import graph is strong baseline |

**Key evidence:**
- Hybrid static+dynamic approaches outperform either alone for Python
- Import dependency analysis is a strong baseline
- Python's dynamic features make static analysis less effective

---

## 3. Evidence Quality Summary

| Paper | Evidence Quality | RWX Actionability | Recommendation |
|---|---|---|---|
| NameRTS (2026) | HIGH | HIGHEST | Core algorithm for Python-specific RTS |
| KG-AST (2026) | MEDIUM-HIGH | HIGH | Simple features sufficient; complex ML not needed |
| Ekstazi (2015) | HIGH | MEDIUM-HIGH | Dynamic dependency principle applicable |
| PyCG (2021) | MEDIUM | MEDIUM | Negative evidence — call graphs are incomplete |
| Rothermel & Harrold (1997) | MEDIUM | MEDIUM | Foundational safety framework |
| Yoo & Harman (2012) | N/A (survey) | MEDIUM | Taxonomy and research gaps |
| ISSTA 2024 LRTS | HIGH | LOW-MEDIUM | Simple heuristics outperform complex methods |
| TSE 2021 Python TIA | MEDIUM | MEDIUM-HIGH | Hybrid approaches best for Python |

---

## 4. Transferability Assessment

### High Transferability (Directly Applicable to RWX)
1. **NameRTS name-based dependency propagation** — Designed for Python; evaluated on real projects; build-time graph construction feasible
2. **Coverage-based selection** — Standard approach; pytest-cov with dynamic contexts directly applicable
3. **Import graph reachability** — Simple, robust, Python-appropriate

### Medium Transferability (Principles Applicable, Details Differ)
4. **Ekstazi dynamic file dependencies** — Java-specific but principle of per-test dependency tracking transfers to Python coverage maps
5. **KG-AST risk stratification** — Cross-language but Python-specific findings (simple features sufficient) directly applicable
6. **Rothermel & Harrold safety framework** — Language-agnostic definitions; Python-specific instantiation differs

### Low Transferability (Conceptual Only)
7. **PyCG call graph construction** — Python-specific but negative evidence only
8. **ISSTA 2024 TCP** — Java/Jenkins specific; TCP not applicable to RWX scoring model
9. **TSE 2021 Python TIA** — Findings applicable but no implementation details
