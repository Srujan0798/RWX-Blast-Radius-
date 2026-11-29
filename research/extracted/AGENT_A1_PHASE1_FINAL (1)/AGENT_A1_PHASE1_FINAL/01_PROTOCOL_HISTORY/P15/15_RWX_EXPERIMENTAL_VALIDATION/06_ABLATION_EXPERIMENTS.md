# Ablation Experiments

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Ablation studies determine which components of the D+E+F architecture actually contribute to the official score. An expensive component that does not materially improve the score should be removed to reduce complexity and build time.

---

## 2. Ablation Matrix

For each component, we measure the score delta when that component is removed from the full architecture.

| Component | Full Arch | Ablated Arch | Metric |
|---|---|---|---|
| Coverage layer | D+E+F | Import + NameRTS + Call + Fallback + Schedule | Score, recall, misses |
| Import layer | D+E+F | Coverage + NameRTS + Call + Fallback + Schedule | Score, recall, misses |
| NameRTS layer | D+E+F | Coverage + Import + Call + Fallback + Schedule | Score, recall, misses |
| Call graph layer | D+E+F | Coverage + Import + NameRTS + Fallback + Schedule | Score, recall, misses |
| Fallback layer | D+E+F | Coverage + Import + NameRTS + Call + Schedule | Score, misses (critical) |
| Dynamic scheduling | D+E+F | Coverage + Import + NameRTS + Call + Fallback + Fixed 1W | Score |
| Fixture map | D+E+F | Without fixture awareness | Score, recall |

---

## 3. Experiment E11: Coverage Layer Ablation

**Experiment ID:** E11
**Hypothesis:** Removing the coverage layer significantly increases the score and may introduce misses.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Run selector with coverage layer DISABLED (import + NameRTS + call + fallback + schedule)
2. Compare to full D+E+F score on 30 sample commits
3. Measure: score delta, recall delta, miss delta

### Metrics
- Score delta: ablated_score - full_score
- Recall delta: ablated_recall - full_recall
- Miss delta: ablated_misses - full_misses

### Decision Criteria
- If miss_delta > 0: Coverage layer is ESSENTIAL (prevents misses)
- If score_delta > 30s and miss_delta == 0: Coverage layer is valuable for precision
- If score_delta < 10s and miss_delta == 0: Coverage layer may be redundant

---

## 4. Experiment E12: NameRTS Layer Ablation

**Experiment ID:** E12
**Hypothesis:** Removing the NameRTS layer reduces precision but may not introduce misses if fallback compensates.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Run selector with NameRTS layer DISABLED
2. Compare to full architecture

### Decision Criteria
- If miss_delta > 0: NameRTS is ESSENTIAL
- If score_delta > 20s: NameRTS provides meaningful precision
- If score_delta < 10s: Consider simplifying (but keep for safety)

---

## 5. Experiment E13: Call Graph Layer Ablation

**Experiment ID:** E13
**Hypothesis:** The call graph layer adds minimal value and can be removed without significant score impact.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Run selector with call graph layer DISABLED
2. Compare to full architecture

### Decision Criteria
- If miss_delta > 0: Call graph is ESSENTIAL
- If score_delta > 10s: Keep call graph
- If score_delta < 5s: Remove call graph to simplify build and reduce complexity

**Expected outcome:** Based on PyCG's 49% edge detection for Python, the call graph layer likely adds < 2% marginal recall. This experiment will confirm whether it can be dropped.

---

## 6. Experiment E14: Fallback Layer Ablation

**Experiment ID:** E14
**Hypothesis:** Removing the fallback layer may introduce misses but improves precision.
**Priority:** P0 (CRITICAL SAFETY TEST)
**Status:** PLANNED

### Procedure
1. Run selector with fallback DISABLED (layers only, no conservative expansion)
2. Compare to full architecture

### WARNING
This experiment may reveal misses. If misses are detected, the fallback layer is PROVEN ESSENTIAL.

### Decision Criteria
- If miss_delta > 0: Fallback is ABSOLUTELY REQUIRED
- If miss_delta == 0 and score_delta > 20s: Fallback is over-conservative, relax thresholds
- If miss_delta == 0 and score_delta < 10s: Fallback is appropriately conservative

---

## 7. Experiment E15: Dynamic Scheduling Ablation

**Experiment ID:** E15
**Hypothesis:** Dynamic worker selection saves meaningful time compared to fixed 1-worker strategy.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Run selector with fixed 1-worker assignment for all commits
2. Compare score to dynamic scheduling

### Decision Criteria
- If score_delta > 20s: Dynamic scheduling is valuable
- If score_delta < 10s: Fixed 1-worker may be simpler and nearly as good

---

## 8. Ablation Decision Framework

```
For each component:
    If removing component causes misses:
        Component is ESSENTIAL -> KEEP
    Else if removing component increases score by > 20s:
        Component provides meaningful precision -> KEEP
    Else if removing component increases score by < 10s:
        Component is marginal -> CONSIDER REMOVING
    Else if removing component DECREASES score:
        Component is harmful -> REMOVE
```

---

## 9. Ablation Execution Order

1. **E14 (Fallback ablation)** — FIRST and CRITICAL. If fallback prevents misses, all other ablations are secondary.
2. **E13 (Call graph ablation)** — Likely to show call graph is removable.
3. **E15 (Scheduling ablation)** — Determines if dynamic scheduling is worth the complexity.
4. **E12 (NameRTS ablation)** — Tests NameRTS value.
5. **E11 (Coverage ablation)** — Tests coverage value (expected to be high).

Ablation results drive architecture simplification decisions in Phase 2.
