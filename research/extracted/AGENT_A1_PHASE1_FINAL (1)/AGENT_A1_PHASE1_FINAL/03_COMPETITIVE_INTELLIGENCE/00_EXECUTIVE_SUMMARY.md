# RWX Blast Radius — Winning Technical Architectures Executive Summary

**Protocol:** P07
**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

---

## 1. Mission Summary

P07 synthesizes all preceding intelligence (P01–P06) into concrete, evidence-backed technical solution hypotheses for the RWX Blast Radius competition. Seven distinct architectures were explored, compared, and combined into a recommended winning approach.

**Core finding:** A hybrid architecture combining coverage-based selection, NameRTS-inspired name propagation, import-graph fallback, and uncertainty-aware conservative expansion with score-aware dynamic worker scheduling offers the strongest balance of safety, precision, and scoring potential for first place.

---

## 2. Architecture Portfolio Summary

| Architecture | Core Mechanism | Safety | Precision | CPU Cost | Complexity | Scoring Potential |
|---|---|---|---|---|---|---|
| A — Conservative Baseline | File-level coverage + import + fixture maps | 8/10 | 4/10 | 9/10 | 9/10 | 6/10 |
| B — AST Static Analysis | Python AST symbol extraction + reachability | 6/10 | 6/10 | 6/10 | 5/10 | 5/10 |
| C — NameRTS-Inspired | Bipartite name graph + context-aware pruning | 9/10 | 8/10 | 7/10 | 6/10 | 9/10 |
| D — Hybrid Coverage + Static Graph | Coverage primary + AST/import/name supplementary | 9/10 | 8/10 | 6/10 | 5/10 | 9/10 |
| E — Uncertainty-Aware Selection | Tiered confidence with conservative fallback | 10/10 | 7/10 | 7/10 | 6/10 | 9/10 |
| F — Score-Aware Worker Scheduling | Greedy LPT + dynamic worker count | N/A (scheduling) | N/A | 9/10 | 9/10 | 8/10 |
| G — Incremental Hybrid Intelligence | All layers + incremental propagation + caching | 9/10 | 8/10 | 5/10 | 4/10 | 8/10 |

---

## 3. Preferred Architecture: Hybrid D+E+F (Coverage-Name-Import + Uncertainty Fallback + Dynamic Scheduling)

### Selection Architecture: D + E (Hybrid Coverage-Static Graph with Uncertainty-Aware Fallback)

**Layer 1 — Coverage Map (Primary Precision):**
- Function-level coverage from baseline test suite execution
- Maps each test to the functions it executed
- At runtime: changed functions → look up tests → primary selection

**Layer 2 — Import Graph (Module-Level Safety):**
- AST-based import extraction for all Python modules
- Reverse reachability: changed modules → tests that import them
- Catches dependencies not in baseline coverage (new code paths, import-only relationships)

**Layer 3 — NameRTS Graph (Symbol-Level Precision):**
- Bipartite graph: code elements ↔ names (definition + usage edges)
- Context-aware pruning using defining file/class
- Catches symbol-level dependencies that coverage and import miss (dynamic dispatch, decorators, monkey-patching through name aliasing)

**Layer 4 — Call Graph (Supplementary Precision):**
- AST Call node analysis for function-level relationships
- Adds precision where static resolution succeeds
- Never primary — union ensures safety is not compromised

**Layer 5 — Uncertainty-Aware Fallback (Safety Guarantee):**
- Tiered confidence system based on evidence strength
- Tier 1 (Strong): coverage-selected tests — high confidence
- Tier 2 (Indirect): import + name-selected tests — medium confidence
- Tier 3 (Uncertain): dynamic features, core module changes, eval/decorator patterns — add all tests in changed modules
- Tier 4 (Critical): parser.py, expressions.py, conftest.py, fixtures — add ALL tests

### Scheduling Architecture: F (Score-Aware Dynamic Worker Scheduling)

- Greedy LPT (Longest Processing Time first) bin-packing for test assignment
- Dynamic worker count: try w = 1 to min(8, num_selected_tests), select minimum cost
- Cost(w) = max_worker_load_ms + 2000 * w + CPU_overhead_ms
- Expected: 1 worker for most commits (10–30 tests), 2 workers for large selections (40+ tests)

### Expected Performance
- **Safety:** > 95% recall on sample commits (zero misses with conservative fallback)
- **Precision:** 60–70% test reduction vs full suite (competitive with current best)
- **Score target:** 120–140 seconds (first-place competitive range)
- **Build time:** 8–10 minutes (within limit)
- **Runtime:** < 30 seconds for 30 commits (well within 3-minute limit)

---

## 4. Key Technical Insights

1. **The 300-second miss penalty dominates all optimization.** A single miss costs more than the entire best submission. Safety is the absolute priority; precision is secondary.

2. **Coverage is the most precise single layer but insufficient alone.** Coverage only captures executed code paths. New code paths, dynamic features, and import-only relationships require supplementary layers.

3. **NameRTS provides the best Python-specific safety mechanism.** The bipartite name graph handles Python's dynamic typing conservatively without requiring call-graph construction (which is 49% complete for Python per PyCG).

4. **Uncertainty-aware fallback is the safety net that enables aggressive precision elsewhere.** By tiering confidence and adding conservative fallback for uncertain changes, we can be precise where evidence is strong and safe where evidence is weak.

5. **Worker scheduling is a separate optimization from test selection.** The scoring function depends on max worker load + worker overhead. Dynamic worker selection saves 20–60 seconds total — meaningful in a race decided by single-digit seconds.

6. **Function-level coverage is the optimal granularity.** Line-level coverage is ~10x larger with marginal precision gain. Function-level balances precision, map size, and build time.

7. **The best solution is not the most complex.** Seven layers sound impressive, but the winning architecture may use 3–4 layers effectively rather than 7 layers poorly. The key is correct integration and conservative fallback, not layer count.

---

## 5. Phase 2 Experiment Priorities

| Priority | Experiment | Validates | Go/No-Go |
|---|---|---|---|
| 1 | Coverage build feasibility (E1) | Layer 1 existence | If fail: use import+name-only |
| 2 | Per-layer recall measurement (E4) | Architecture safety | If union < 85%: add more layers |
| 3 | Risk threshold calibration (E5) | Fallback effectiveness | If zero misses impossible: max conservatism |
| 4 | NameRTS pruning effectiveness (E6) | Layer 3 value | If recall < 70%: use unpruned |
| 5 | Dynamic worker selection (E7) | Scheduling optimization | If < 20s savings: fixed strategy |
| 6 | Function vs line coverage (E8) | Granularity decision | If gap > 5%: use line-level |
| 7 | Call graph marginal value (E9) | Layer 4 necessity | If < 2%: omit call graph |
| 8 | Synthetic patch safety (E10) | Edge case handling | If any crash: fix before submission |

---

## 6. Strongest Counterargument to Preferred Architecture

The hybrid D+E+F architecture is more complex than necessary. A simpler approach using only coverage + import graph with aggressive fallback (Architecture A enhanced) might achieve 90%+ recall with significantly less implementation risk and build-time overhead. The additional layers (NameRTS, call graph) add build complexity and may not provide enough marginal value to justify the engineering cost within the remaining ~35 hours. If build-time map construction exceeds the 10-minute limit or if per-layer recall experiments show high overlap between layers, the simpler architecture may be the better competitive choice.

**Condition for simplification:** If E4 shows that coverage + import + fallback alone achieves > 90% recall, omit NameRTS and call graph layers to reduce build risk and focus optimization on risk threshold calibration and worker scheduling.

---

## 7. Evidence Classification

| Claim | Classification | Source |
|---|---|---|
| 300s miss penalty dominates scoring | VERIFIED FACT | Official SCORING.md |
| NameRTS achieves 99.6% safety | RESEARCH RESULT | Wang et al., arXiv:2605.25356 |
| PyCG detects 49% of call edges | RESEARCH RESULT | Bouzenia et al. 2024 |
| Coverage is most precise single layer | TECHNICAL INFERENCE | Ekstazi principle + TSE 2021 |
| Greedy LPT is near-optimal for bin-packing | RESEARCH RESULT | Graham 1969 (11/9 approximation) |
| Dynamic worker selection saves 20–60s | ARCHITECTURE HYPOTHESIS | Mathematical analysis (unvalidated) |
| Hybrid D+E+F achieves 120–140s | ARCHITECTURE HYPOTHESIS | Engineering judgment (unvalidated) |
| Function-level coverage within 5% of line-level | ARCHITECTURE HYPOTHESIS | Awaiting E8 validation |
