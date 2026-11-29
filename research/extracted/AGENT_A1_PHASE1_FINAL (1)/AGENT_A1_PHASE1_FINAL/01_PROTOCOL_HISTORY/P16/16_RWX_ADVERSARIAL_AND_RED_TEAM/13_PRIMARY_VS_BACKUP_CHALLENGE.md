# Primary vs Backup Architecture Challenge

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — ARCHITECTURE VERDICT

---

## 1. Purpose

Independently assess whether the primary D+E+F architecture is the best choice, or whether a simpler backup architecture would be more reliable, faster to implement, and competitive. The red team must challenge the assumption that more layers and more sophistication equals better performance.

---

## 2. Primary Architecture: D + E + F (Full)

**Components:**
- D: Coverage (function-level) + Import graph + NameRTS (with pruning) + Call graph
- E: Uncertainty-aware fallback with tiered risk classification
- F: Greedy LPT dynamic worker scheduling

**Expected score:** 400-450 seconds
**Implementation time:** 6-10 hours
**Complexity:** HIGH (4 graph layers, risk classifier, scheduler)
**Risk:** MEDIUM-HIGH (NameRTS pruning, call graph incompleteness, threshold calibration)

---

## 3. Backup 1: A + E + F (Simplified)

**Components:**
- A: Coverage (function-level) + Import graph
- E: Uncertainty-aware fallback (more aggressive thresholds)
- F: Fixed 1-worker scheduling (or simple dynamic)

**Expected score:** 450-600 seconds
**Implementation time:** 3-5 hours
**Complexity:** MEDIUM (2 graph layers, risk classifier)
**Risk:** LOW-MEDIUM (fewer layers = fewer failure modes)

---

## 4. Backup 2: C + F (NameRTS-Only)

**Components:**
- C: NameRTS bipartite graph (without coverage)
- F: Fixed 1-worker scheduling

**Expected score:** 550-750 seconds
**Implementation time:** 2-4 hours
**Complexity:** LOW-MEDIUM (1 graph layer)
**Risk:** MEDIUM (NameRTS without coverage = less precision)

---

## 5. Backup 3: All Tests + 1 Worker (Emergency)

**Components:**
- Select ALL tests for every commit
- 1 worker per commit

**Expected score:** ~1,600 seconds (baseline)
**Implementation time:** < 1 hour
**Complexity:** VERY LOW
**Risk:** NONE (zero misses guaranteed)

---

## 6. Comparative Analysis

### Dimension 1: Safety (Zero Misses)

| Architecture | Safety Mechanism | Confidence | Risk |
|---|---|---|---|
| D+E+F (full) | 4 layers + fallback | HIGH | NameRTS pruning may miss; threshold too lenient |
| A+E+F (simplified) | 2 layers + aggressive fallback | HIGH | Fewer layers but more conservative fallback compensates |
| C+F (NameRTS-only) | 1 layer + fallback | MEDIUM | NameRTS alone may miss coverage gaps |
| All Tests | None needed | ABSOLUTE | Zero risk |

**Analysis:** The simplified A+E+F architecture with MORE aggressive fallback may be SAFER than D+E+F with less aggressive fallback. Fewer layers means fewer things can go wrong. The fallback is the ultimate safety net.

### Dimension 2: Precision (Selected Test Count)

| Architecture | Typical Selection | vs Full Suite | Score Impact |
|---|---|---|---|
| D+E+F (full) | 15-40 tests/commit | 70-85% reduction | 400-450s |
| A+E+F (simplified) | 20-60 tests/commit | 60-80% reduction | 450-600s |
| C+F (NameRTS-only) | 30-100 tests/commit | 40-70% reduction | 550-750s |
| All Tests | 500 tests/commit | 0% reduction | ~1,600s |

**Analysis:** D+E+F has the best precision, but the gap between D+E+F and A+E+F may be smaller than expected. If NameRTS and call graph add only 5-10% additional precision, the extra complexity may not be worth it.

### Dimension 3: Implementation Risk

| Architecture | Files | Lines | Build Steps | Failure Points |
|---|---|---|---|---|
| D+E+F (full) | 12 | ~1,860 | 6 maps + calibration | 15+ |
| A+E+F (simplified) | 8 | ~1,000 | 3 maps + calibration | 8 |
| C+F (NameRTS-only) | 5 | ~600 | 2 maps | 5 |
| All Tests | 2 | ~50 | 0 maps | 0 |

**Analysis:** D+E+F has nearly 2x the code and 2x the failure points of A+E+F. In a 35-hour sprint, implementation risk is a major factor.

### Dimension 4: Time to First Submission

| Architecture | Estimated Time | Submission Count |
|---|---|---|
| D+E+F (full) | 6-10 hours | 2-3 submissions |
| A+E+F (simplified) | 3-5 hours | 4-6 submissions |
| C+F (NameRTS-only) | 2-4 hours | 5-7 submissions |
| All Tests | < 1 hour | 10+ submissions |

**Analysis:** A+E+F allows 2-3x more submissions than D+E+F. More submissions = more chances to iterate and improve.

---

## 7. The Critical Question

**Does D+E+F's additional precision justify its additional complexity and risk?**

### Red Team Analysis:

1. **NameRTS marginal value is uncertain.** Without multi-revision traces, pruning is risky. Full propagation without pruning may over-select catastrophically. The red team estimates NameRTS adds 5-15% precision at the cost of significant implementation risk.

2. **Call graph is demonstrably weak for Python.** PyCG's 49% edge detection means the call graph layer is more likely to add noise than value. The red team recommends dropping it entirely.

3. **Dynamic scheduling savings are modest.** The red team estimates 10-30 seconds total savings, not 60-100. For a 35-hour sprint, this is not worth significant implementation effort.

4. **The fallback is the real differentiator.** A conservative fallback on a simpler architecture may prevent more misses than a complex architecture with a lenient fallback.

5. **Time to submission matters.** A working A+E+F submission at hour 3 is better than a broken D+E+F submission at hour 10.

---

## 8. Architecture Challenge Verdict

### RECOMMENDATION: MODIFIED PRIMARY (D' + E' + F')

The red team recommends a MODIFIED primary architecture that retains the core concept (multi-layer monotonic selection with conservative fallback) but simplifies significantly:

**D' — Simplified Selection Layers:**
- Layer 1: Coverage map (function-level) — PRIMARY, essential
- Layer 2: Import graph — module-level safety net
- Layer 3: Basic NameRTS name-to-test index — NO propagation, NO pruning
  - Simply map changed function names to tests that reference those names
  - No transitive closure, no context-aware pruning
  - This avoids the pruning false negative risk entirely
- NO call graph layer (drop entirely)

**E' — Aggressive Fallback:**
- CRITICAL: parser.py, expressions.py, conftest.py, helper.py, util.py -> ALL tests
- HIGH: 3+ files changed, 50+ lines, dynamic features -> all module tests
- MEDIUM: 2+ files, 15+ lines -> all module tests
- LOW: 1 file, < 15 lines, non-core -> layers only

**F' — Simplified Scheduling:**
- Default: 1 worker for all commits
- Dynamic LPT only if E16 proves > 20s savings on sample data

**Why this is better:**
1. **Safer:** No NameRTS pruning risk. No call graph incompleteness.
2. **Faster to implement:** 3 layers instead of 4. No complex propagation.
3. **More submissions:** 3-5 hours to first submission instead of 6-10.
4. **Competitive:** Estimated score 420-500s. Still in first-place contention.
5. **Lower risk:** Fewer failure points. Simpler code = fewer bugs.

---

## 9. Backup Hierarchy

### Tier 1: D' + E' + F' (Modified Primary)
**Use when:** Normal development proceeds on schedule
**Expected score:** 420-500s
**Risk:** LOW-MEDIUM

### Tier 2: A + E' + F' (Coverage + Import + Aggressive Fallback)
**Use when:** NameRTS implementation fails or adds no value
**Expected score:** 480-650s
**Risk:** LOW

### Tier 3: All Tests + 1 Worker (Emergency)
**Use when:** < 2 hours remaining, no working selector
**Expected score:** ~1,600s
**Risk:** NONE

---

## 10. Direct Recommendation

**KEEP the multi-layer monotonic selection concept.**
**MODIFY by simplifying layers and making fallback more aggressive.**
**DROP the call graph layer entirely.**
**SIMPLIFY NameRTS to a basic name index without propagation or pruning.**
**CONSIDER fixed 1-worker scheduling unless proven otherwise.**
**DO NOT REJECT the architecture. REFINE it.**
