# Experimental Decision Rules

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Experimental decision rules define how experiment results drive architecture decisions. Every experiment has a clear decision rule: what to do if the hypothesis is confirmed, what to do if it is rejected, and what to do if results are inconclusive.

---

## 2. Decision Rule Framework

Each experiment produces one of three outcomes:
- **CONFIRMED:** Hypothesis is supported by evidence. Proceed as planned.
- **REJECTED:** Hypothesis is contradicted by evidence. Architecture change required.
- **INCONCLUSIVE:** Evidence is insufficient. Conservative default applies.

---

## 3. P0 Experiment Decision Rules

### E0: Baseline Reproduction
**Hypothesis:** Baseline score of 1,614.1s is reproducible.
- **CONFIRMED:** Scoring function is understood. Proceed to E1.
- **REJECTED:** Score differs significantly. Investigate scoring interpretation before proceeding.
- **INCONCLUSIVE:** Minor differences explainable by environment. Document and proceed with caution.

### E1: Evaluator Compatibility
**Hypothesis:** Our output format is fully compatible with the official scorer.
- **CONFIRMED:** Output format is correct. Proceed to implementation.
- **REJECTED:** Scorer rejects our output. Fix format issues immediately.
- **INCONCLUSIVE:** Partial compatibility. Fix issues before submission.

### E5: Selection Correctness
**Hypothesis:** D+E+F selects all failing tests for all 30 sample commits (zero misses).
- **CONFIRMED:** Architecture is safe for sample set. Proceed to optimization.
- **REJECTED:** Misses detected. Identify miss sources and fix before any submission.
- **INCONCLUSIVE:** Some commits untestable. Fix data issues and rerun.

### E7: Fallback Effectiveness
**Hypothesis:** Fallback prevents all residual misses without catastrophic over-selection.
- **CONFIRMED:** Fallback is calibrated correctly. Keep current thresholds.
- **REJECTED:** Fallback either misses tests or over-selects catastrophically. Adjust thresholds.
- **INCONCLUSIVE:** Partial effectiveness. Make fallback more conservative.

### E14: Fallback Ablation (CRITICAL)
**Hypothesis:** Removing fallback does not introduce misses (test of necessity).
- **CONFIRMED:** Fallback is unnecessary (unlikely but possible). Consider simplifying.
- **REJECTED:** Misses introduced without fallback. Fallback is ABSOLUTELY REQUIRED.
- **INCONCLUSIVE:** Some misses, some not. Fallback is required for safety.

### E24: Run-to-Run Determinism
**Hypothesis:** Output is identical across 3 runs.
- **CONFIRMED:** Determinism verified. Proceed to submission.
- **REJECTED:** Non-deterministic output detected. Fix source before any submission.
- **INCONCLUSIVE:** Minor differences. Investigate and fix.

### E26: Docker Reproducibility
**Hypothesis:** Docker build produces working selector.
- **CONFIRMED:** Build and runtime verified. Ready for submission.
- **REJECTED:** Build fails or runtime fails in Docker. Fix before submission.
- **INCONCLUSIVE:** Partial success. Address issues before submission.

---

## 4. P1 Experiment Decision Rules

### E6: Per-Layer Recall Analysis
**Hypothesis:** Each layer contributes unique failing tests.
- **CONFIRMED:** All layers have marginal value. Keep all layers.
- **REJECTED:** One or more layers have zero marginal recall. Consider dropping those layers.
- **INCONCLUSIVE:** Marginal value is small but non-zero. Keep layers for safety.

### E11: Coverage Ablation
**Hypothesis:** Coverage layer is essential for precision and safety.
- **CONFIRMED:** Coverage is essential. Keep as primary layer.
- **REJECTED:** Coverage can be removed without misses. Investigate why (unexpected).
- **INCONCLUSIVE:** Coverage has partial value. Keep as primary layer.

### E12: NameRTS Ablation
**Hypothesis:** NameRTS layer provides meaningful precision and safety.
- **CONFIRMED:** NameRTS is valuable. Keep as core layer.
- **REJECTED:** NameRTS adds no value. Consider dropping to simplify.
- **INCONCLUSIVE:** Marginal value. Keep for Python-specific safety.

### E13: Call Graph Ablation
**Hypothesis:** Call graph layer can be removed without significant impact.
- **CONFIRMED:** Call graph is removable. Drop to simplify build.
- **REJECTED:** Call graph prevents misses. Keep despite complexity.
- **INCONCLUSIVE:** Marginal value. Drop unless E6 shows unique contribution.

### E16: Worker Scheduling
**Hypothesis:** Dynamic LPT saves >= 20s vs best fixed strategy.
- **CONFIRMED:** Dynamic scheduling is valuable. Keep.
- **REJECTED:** Savings < 10s. Consider fixed 1-worker for simplicity.
- **INCONCLUSIVE:** Savings 10-20s. Keep dynamic scheduling.

---

## 5. P2 Experiment Decision Rules

### E21: Change Type Distribution
**Hypothesis:** Sample commits cover representative change types.
- **CONFIRMED:** Distribution is representative. Thresholds should generalize.
- **REJECTED:** Severe underrepresentation of certain types. Add synthetic coverage.
- **INCONCLUSIVE:** Some underrepresentation. Broaden fallback rules.

### E22: Synthetic Generalization
**Hypothesis:** Selector handles unseen change types.
- **CONFIRMED:** Generalization validated. Proceed with confidence.
- **REJECTED:** Certain change types cause failures. Add handling.
- **INCONCLUSIVE:** Partial generalization. Strengthen fallback.

### E23: Leave-One-Category-Out
**Hypothesis:** Thresholds generalize across change types.
- **CONFIRMED:** Thresholds are stable. No overfitting detected.
- **REJECTED:** Thresholds overfit to specific types. Make more conservative.
- **INCONCLUSIVE:** Some variance. Use conservative defaults.

---

## 6. Default Decision Rules

When experiment results are ambiguous:

1. **Safety over precision:** If an experiment suggests a component might prevent misses, keep it.
2. **Simplicity over complexity:** If two options produce the same score, choose the simpler one.
3. **Conservative over aggressive:** If threshold calibration is uncertain, use more conservative thresholds.
4. **Evidence over intuition:** If an experiment contradicts an architectural assumption, trust the experiment.
5. **Submission over perfection:** If time is running out, submit the simplest working architecture rather than chasing marginal improvements.
