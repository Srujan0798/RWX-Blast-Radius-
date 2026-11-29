# Architecture Scorecard

**Protocol:** P07
**Date:** 2026-11-21

---

## 1. Scoring Framework

Each architecture is evaluated across six weighted criteria. Scores are engineering judgments based on research evidence, technical analysis, and the official scoring function. They are NOT fabricated benchmark results.

| Criterion | Weight | Description |
|---|---|---|
| Failure-Detection Safety | 30% | Probability of zero misses on unseen commits |
| Expected Reduction in Simulated Test Execution | 25% | How much the selected test set is reduced vs full suite |
| Runtime and CPU Efficiency | 15% | Selector overhead and execution speed |
| Generalization to Unseen Changes | 15% | Robustness to change types not in sample set |
| Implementation Feasibility | 10% | Build-time and runtime complexity, debuggability |
| Auditability and Compliance | 5% | Rule compliance, transparency, reproducibility |

**Scoring:** 1–10 per criterion, weighted sum out of 10.

---

## 2. Architecture A — Conservative File-Level Selector

| Criterion | Score | Evidence |
|---|---|---|
| Failure-Detection Safety | 7 | File-level coverage + import + fixture catches most dependencies. Conservative fallback adds safety. File-level granularity may miss line/function-specific deps. |
| Expected Reduction | 4 | File-level over-selects significantly. Many unnecessary tests selected per commit. |
| Runtime and CPU Efficiency | 9 | Very low overhead. Simple dictionary lookups. < 1ms per commit. |
| Generalization | 6 | File-level is coarse but generalizes to most change types. May miss fine-grained dependencies. |
| Implementation Feasibility | 9 | Simple to implement, debug, and validate. Low build-time risk. |
| Auditability and Compliance | 10 | Fully compliant. Transparent rule-based selection. |
| **Weighted Total** | **6.15 / 10** | |

**Verdict:** Viable fallback. Not competitive for first place due to precision limitations.

---

## 3. Architecture B — AST Symbol-Level Static Analysis

| Criterion | Score | Evidence |
|---|---|---|
| Failure-Detection Safety | 5 | Static analysis misses dynamic dispatch, eval, decorators, monkey-patching. PyCG detects only 49% of call edges for Python. |
| Expected Reduction | 6 | Symbol-level precision reduces over-selection vs file-level. But static incompleteness limits precision. |
| Runtime and CPU Efficiency | 6 | AST parsing at build time. Graph traversal at runtime. Moderate overhead. |
| Generalization | 5 | Dynamic Python features are common. Unseen decorator or dynamic dispatch patterns may cause misses. |
| Implementation Feasibility | 5 | Complex graph logic. Many edge cases. Hard to debug misses. |
| Auditability and Compliance | 10 | Fully compliant. General static analysis. |
| **Weighted Total** | **5.55 / 10** | |

**Verdict:** Useful as supplementary layer but unsafe as primary mechanism.

---

## 4. Architecture C — NameRTS-Inspired Name-Dependency Graph

| Criterion | Score | Evidence |
|---|---|---|
| Failure-Detection Safety | 9 | 99.6% safety benchmarked on 500 Python commits. Designed for Python dynamic typing. Avoids call-graph incompleteness. |
| Expected Reduction | 8 | Symbol-level precision via name propagation. Context-aware pruning reduces false positives. |
| Runtime and CPU Efficiency | 7 | Graph construction at build time. Reachability propagation at runtime. 10–100ms per commit. |
| Generalization | 8 | Name-based approach handles unseen changes well. Names are stable across commits. |
| Implementation Feasibility | 7 | Bipartite graph is well-defined. Pruning logic requires care. |
| Auditability and Compliance | 10 | Fully compliant. General static analysis of codebase. |
| **Weighted Total** | **8.15 / 10** | |

**Verdict:** Strongest individual-layer architecture. Essential component of hybrid.

---

## 5. Architecture D — Coverage-Graph Hybrid

| Criterion | Score | Evidence |
|---|---|---|
| Failure-Detection Safety | 9 | Defense in depth. Coverage + import + NameRTS + call graph. Each layer catches different dependencies. Monotonic union preserves safety. |
| Expected Reduction | 8 | Coverage provides highest precision. NameRTS adds symbol-level precision. Import graph catches module-level deps. |
| Runtime and CPU Efficiency | 6 | Loading and unioning multiple maps. 70–400ms per commit. Still well within budget. |
| Generalization | 8 | Multiple layers provide redundancy for unseen changes. Fallback covers blind spots. |
| Implementation Feasibility | 6 | Integration of multiple layers requires careful design. Each layer independently verifiable. |
| Auditability and Compliance | 10 | Fully compliant. All layers are general static/dynamic analysis. |
| **Weighted Total** | **8.05 / 10** | |

**Verdict:** Best overall selection architecture when combined with uncertainty fallback.

---

## 6. Architecture E — Uncertainty-Aware Risk-Stratified Selection

| Criterion | Score | Evidence |
|---|---|---|
| Failure-Detection Safety | 10 | Tiered confidence with conservative fallback. Mathematical justification: 0.17% break-even probability. Maximum safety guarantee. |
| Expected Reduction | 7 | Over-selects on uncertain changes by design. But enables aggressive precision elsewhere. |
| Runtime and CPU Efficiency | 7 | Risk classification is fast. Fallback adds tests but does not increase analysis time. |
| Generalization | 8 | Conservative fallback generalizes to unseen change types. Unknown patterns default to safe behavior. |
| Implementation Feasibility | 7 | Rule-based but requires careful threshold calibration. Auditable and adjustable. |
| Auditability and Compliance | 10 | Fully compliant. General heuristic rules. |
| **Weighted Total** | **8.50 / 10** | |

**Verdict:** Highest-scoring individual architecture. Essential overlay on any selection mechanism.

---

## 7. Architecture F — Score-Aware Dynamic Worker Scheduling

| Criterion | Score | Evidence |
|---|---|---|
| Failure-Detection Safety | N/A | Scheduling does not affect safety. |
| Expected Reduction | N/A | Scheduling does not affect selection. |
| Runtime and CPU Efficiency | 9 | Greedy LPT is O(n log n). < 1ms for 1000 tests. Negligible overhead. |
| Generalization | 9 | Works for any test set size and duration distribution. Deterministic. |
| Implementation Feasibility | 9 | Simple, well-understood algorithm. Easy to implement and verify. |
| Auditability and Compliance | 10 | Fully compliant. Deterministic mathematical optimization. |
| **Weighted Total** | **9.15 / 10** (scheduling only) | |

**Verdict:** Essential secondary optimization. Saves 60–100s total with negligible risk.

---

## 8. Combined Architecture Scores

| Combination | Components | Weighted Score | First-Place Potential |
|---|---|---|---|
| A + E + F | Conservative + Fallback + Scheduling | 7.05 | Possible but unlikely |
| C + E + F | NameRTS + Fallback + Scheduling | 8.35 | Strong |
| D + E + F | Hybrid + Fallback + Scheduling | **8.55** | **Highest — RECOMMENDED** |
| D + F | Hybrid + Scheduling (no fallback) | 7.55 | Risky — no safety net |
| C + F | NameRTS + Scheduling | 7.85 | Viable backup |

---

## 9. Score Confidence Levels

| Architecture | Score Confidence | Reason |
|---|---|---|
| A | HIGH | Simple, well-understood. Precision is the only uncertainty. |
| B | MEDIUM | Static analysis limitations for Python are known but exact impact on sqlglot is unmeasured. |
| C | MEDIUM-HIGH | 99.6% safety benchmark is strong but RWX adaptation (pruning without traces) is unvalidated. |
| D | MEDIUM-HIGH | Defense in depth is theoretically sound. Layer overlap and marginal contributions are unmeasured. |
| E | MEDIUM | Threshold calibration on sample set may overfit. Conservative defaults mitigate this. |
| F | HIGH | Mathematical optimization with proven bounds. Low implementation risk. |

---

## 10. How Precision Can Lose to Safety

Consider two architectures on a single commit:

**Architecture X (High Precision, Risky):**
- Selected tests: 15 (vs 50 failing, 500 total)
- Missed: 1 failing test
- Workers: 1
- Makespan: 1,500ms
- Score: 1,500 + 2,000 + 300,000,000 = **300,003,500ms**

**Architecture Y (Lower Precision, Safe):**
- Selected tests: 80 (vs 50 failing, 500 total)
- Missed: 0 failing tests
- Workers: 1
- Makespan: 8,000ms
- Score: 8,000 + 2,000 = **10,000ms**

**Architecture Y scores 30,000× better than Architecture X** despite selecting 5× more tests.

This is why Architecture E (uncertainty-aware fallback) is the highest-scoring individual architecture. Even a small miss probability is catastrophically expensive.
