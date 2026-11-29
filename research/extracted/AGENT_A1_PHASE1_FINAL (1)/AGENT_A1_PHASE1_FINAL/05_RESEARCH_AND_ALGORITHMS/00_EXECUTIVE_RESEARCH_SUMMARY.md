# RWX Blast Radius — Executive Research Summary

**Protocol:** P05
**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

---

## 1. Research Mission Summary

P05 investigated the scientific foundations of regression test selection (RTS), change impact analysis, and test scheduling to identify methods that provide genuine technical advantage for the RWX Blast Radius competition. Ten research areas were explored across foundational RTS literature, Python-specific techniques, dynamic and static analysis, graph algorithms, coverage-based selection, safety models, scheduling, prioritization, empirical evidence, and reproducibility.

**Core finding:** The most promising approach for RWX is a hybrid static+dynamic method combining coverage-based test selection with lightweight static dependency analysis, informed by the NameRTS name-based dependency propagation framework and validated against the KG-AST finding that simple features outperform complex models.

---

## 2. Key Research Findings

### Finding 1: NameRTS Represents the State of the Art for Python RTS
**Paper:** "Names Are All You Need: Effective and Safe Regression Test Selection for Python" (Wang, Pradel, Liu, 2026)
**arXiv:** 2605.25356 | **Repository:** https://github.com/ZJU-CTAG/NameRTS (Apache 2.0)

**Key Results:**
- Skips 69.90% of test files on average (vs BabelRTS baseline)
- Reduces end-to-end testing time by 45.59%
- 99.6% safety (selects all affected tests for 99.6% of commits)
- Evaluated on 500 commits across 10 real-world Python projects

**Core Innovation:** Bipartite graph of code elements and names, with definition edges and usage edges. Test selection formulated as reachability from test-used names to modified code elements.

**RWX Relevance:** HIGHEST. NameRTS directly addresses Python's dynamic typing challenges. Its name-based approach avoids the call-graph completeness problems that plague Python static analysis.

**Limitation for RWX:** NameRTS requires prior test execution traces for its critical-function pruning strategy. In RWX, we have only the pinned commit's test suite. However, the core name-based dependency propagation and context-aware pruning can be implemented at build time.

---

### Finding 2: KG-AST Confirms Simple Features Are Sufficient
**Paper:** "KG-AST for Cheaper CI/CD" (Yeung, 2026) | **arXiv:** 2611.06950

**Key Results:**
- Static call-graph-based test selection achieves ~85% recall across 12 projects (including sqlglot)
- Gradient-boosted risk models with rich features did NOT improve over simple baselines
- Poincaré embeddings and complex graph features added no measurable value
- "Richer features, tuning, and Poincaré embeddings did NOT improve results"

**RWX Relevance:** HIGH. Validates our decision to use hand-crafted risk stratification rather than learned models. Simple commit features (files changed, lines changed, module centrality) are sufficient.

---

### Finding 3: Ekstazi Validates File-Level Dynamic Dependencies (Java)
**Paper:** "Practical Regression Test Selection with Dynamic File Dependencies" (Gligoric, Eloussi, Marinov, ISSTA 2015)
**DOI:** 10.1145/2771783.2771784 | **Repository:** https://github.com/gliga/ekstazi

**Key Results:**
- 32% average end-to-end time reduction (54% for longer-running suites)
- Tracks dynamic file dependencies per test using checksums
- Safe for any code/file change
- Evaluated on 615 revisions of 32 Java projects

**RWX Relevance:** MEDIUM-HIGH. The principle of dynamic dependency tracking is directly applicable. However, Ekstazi is Java-specific and relies on file-level granularity, which is too coarse for Python (eager importing inflates dependencies). The checksum-based change detection principle can be adapted for Python modules.

---

### Finding 4: PyCG Call Graphs Are Incomplete for Python
**Paper:** "PyCG: Practical Call Graph Generation in Python" (Salis et al., ICSE 2021)
**arXiv:** 2103.00587 | **Repository:** https://github.com/vitsalis/PyCG

**Key Finding:** PyCG fails on 11 of 50 real-world projects and detects only 49% of call edges observed by DynaPyt at runtime (per NameRTS citation of Bouzenia et al. 2024).

**RWX Relevance:** HIGH. This explains why call-graph-based RTS is unsafe for Python. Our call graph layer must be treated as supplementary, not primary. The import+coverage fusion is more reliable.

---

### Finding 5: Test Prioritization Is Different from Selection
**Paper:** "Revisiting Test-Case Prioritization on Long-Running Test Suites" (Cheng et al., ISSTA 2024)
**DOI:** 10.1145/3650212.3680307

**Key Results:**
- 59 TCP techniques evaluated on 21,255 CI builds
- Prioritizing faster tests that recently failed performed best
- Hybrid time-based + history-based techniques outperform sophisticated IR-based and learning-based approaches
- 9 prior findings confirmed, 2 refuted, 3 new findings established

**RWX Relevance:** MEDIUM. TCP optimizes ordering, not selection. In RWX, the scoring function does not reward early fault detection — it rewards minimizing total cost (worker load + worker overhead + CPU). However, worker scheduling within a commit IS a prioritization problem (ordering tests across workers to minimize makespan).

---

### Finding 6: Foundational RTS Literature Defines Safety and Precision
**Papers:**
- Rothermel & Harrold (1997): "A Safe, Efficient Regression Test Selection Technique" (TOSEM) — DOI: 10.1145/248233.248262
- Rothermel & Harrold (1998): "Empirical Studies of a Safe RTS Technique" (TSE)
- Yoo & Harman (2012): "Regression Testing Minimization, Selection and Prioritization: A Survey" — DOI: 10.1002/stvr.430
- Engström, Runeson & Skoglund (2010): "A Systematic Review on RTS Techniques" — DOI: 10.1016/j.infsof.2009.07.001

**Key Concepts:**
- **Safety:** A technique is safe if it selects all tests that could reveal faults from the modification
- **Precision:** A technique is precise if it does not select tests unaffected by the modification
- **Minimization** eliminates redundant tests (permanent reduction of suite)
- **Selection** identifies tests relevant to current changes (temporary, per-commit)
- **Prioritization** orders tests to maximize early fault detection (does not reduce count)

**RWX Relevance:** HIGH. RWX is fundamentally a selection problem, not minimization or prioritization. Safety is the overriding concern due to the 300-second miss penalty. Precision is secondary but still important for competitive scores.

---

## 3. Research-to-RWX Transfer Summary

| Research Finding | RWX Engineering Decision | Expected Benefit |
|---|---|---|
| NameRTS: name-based dependency propagation | Build name-element bipartite graph at build time; use reachability for test selection | +10–15% recall over import-only; handles Python dynamic features |
| NameRTS: 99.6% safety with pruning | Implement conservative fallback for high-risk commits | Zero misses on typical commits |
| KG-AST: simple features sufficient | Hand-crafted risk stratification (files changed, lines changed, core module) | Avoids ML model complexity and overfitting risk |
| KG-AST: ~85% recall with call graphs alone | Use call graph as supplementary layer in union with import+coverage | +5–10% recall over import+coverage alone |
| Ekstazi: dynamic file dependencies | Coverage map serves as Python equivalent of Ekstazi's file dependencies | Most precise layer for execution-time dependencies |
| PyCG: 49% edge detection vs dynamic | Do not rely on call graphs as primary selection mechanism | Avoids false negatives from incomplete static analysis |
| ISSTA 2024: greedy heuristics outperform sophisticated methods | Greedy largest-first bin-packing for worker scheduling | Near-optimal worker assignment with minimal CPU cost |
| Rothermel & Harrold: safety > precision | Conservative over-selection for uncertain commits | 300-second miss penalty avoided |

---

## 4. Tiered Research Priorities

### Tier 1 — Directly Relevant (Implement in Phase 2)
1. **NameRTS name-based dependency propagation** — Core algorithm for Python-specific test selection
2. **Coverage-based selection** — Most precise layer; Python equivalent of Ekstazi
3. **Import graph reachability** — Strong baseline for Python; handles eager importing
4. **Hand-crafted risk stratification** — Simple features from KG-AST findings

### Tier 2 — Strong Technical Relevance (Reference for Design Decisions)
5. **Ekstazi dynamic file dependencies** — Principle of per-test dependency tracking
6. **PyCG limitations** — Evidence for not relying on call graphs as primary
7. **Rothermel & Harrold safety framework** — Formal understanding of safe selection
8. **Greedy bin-packing for scheduling** — ISSTA 2024 validates simple heuristics

### Tier 3 — Supporting Algorithms (Background Understanding)
9. **Program slicing** — Theoretically interesting but too complex for build-time budget
10. **Test prioritization literature** — Relevant only for worker ordering within commits
11. **ML-based risk models** — KG-AST negative results suggest low value

### Tier 4 — Adjacent Research (Low Priority for RWX)
12. **Cross-project transfer learning** — Limited evidence of transferability
13. **Poincaré embeddings** — KG-AST found no measurable benefit
14. **Historical failure pattern mining** — Prohibited by RWX rules (no prior commit history)

---

## 5. Critical Research Gaps Identified

1. **NameRTS without execution traces:** The paper's critical-function pruning requires prior test runs. RWX has only the pinned commit. How much does safety degrade without this pruning?
2. **Coverage granularity for Python:** Is line-level coverage significantly better than function-level for test selection recall in Python?
3. **Worker scheduling under RWX cost function:** The scoring function (max load + 2s/worker) differs from standard makespan minimization. What is the optimal scheduling strategy?
4. **Conservative fallback thresholds:** How many extra tests should be selected for "uncertain" commits to ensure zero misses without excessive simulated seconds?
5. **Import graph vs coverage overlap:** What percentage of failing tests are caught by both layers vs only one? This determines the marginal value of each layer.

---

## 6. Recommended Phase 2 Research-Derived Experiments

| Priority | Experiment | Research Basis | Success Criteria |
|---|---|---|---|
| 1 | Measure import+coverage+name-graph fusion recall | NameRTS + TSE 2021 | > 90% recall on sample commits |
| 2 | Compare line-level vs function-level coverage | Coverage granularity gap | Determine optimal granularity |
| 3 | Evaluate greedy vs alternative worker scheduling | ISSTA 2024 + bin-packing theory | Within 5% of optimal for small cases |
| 4 | Test NameRTS-style pruning without execution traces | NameRTS ablation (RQ3) | Measure recall degradation |
| 5 | Calibrate risk stratification thresholds | KG-AST simple features | Zero misses with minimal over-selection |
| 6 | Measure call graph marginal contribution | PyCG limitations | Determine if call graph justifies its build cost |

---

## 7. License and Compliance Audit Summary

| Source | License | RWX Reuse Viability |
|---|---|---|
| NameRTS (GitHub) | Apache 2.0 | Algorithm understanding OK; direct code reuse requires MIT compatibility review |
| Ekstazi (GitHub) | Apache 2.0 | Java-specific; principles only, not code |
| PyCG (GitHub) | Unknown (likely MIT/Apache) | Reference only; Python call graph limitations inform design |
| KG-AST (arXiv) | arXiv non-exclusive | Findings cited; no code reuse |
| Rothermel & Harrold | ACM copyrighted | Concepts cited; no code reuse |

**Recommendation:** Independently implement all algorithms. Research papers provide algorithmic understanding; the actual code should be written from scratch to ensure MIT licensing and avoid attribution complexity. The principles from NameRTS, Ekstazi, and KG-AST are sufficiently described in the papers to enable clean-room implementation.
