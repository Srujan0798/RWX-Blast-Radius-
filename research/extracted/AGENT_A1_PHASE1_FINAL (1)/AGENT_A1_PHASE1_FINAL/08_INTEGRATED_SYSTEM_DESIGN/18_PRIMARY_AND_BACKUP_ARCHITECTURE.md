# Primary and Backup Architecture

**Protocol:** P08
**Date:** 2026-11-21

---

## PRIMARY ARCHITECTURE: D + E + F

### D — Hybrid Coverage-Graph Selection
Layers (all monotonic union):
1. Coverage map (function-level) — primary precision
2. Import graph — module-level safety net
3. NameRTS graph — symbol-level Python dynamic feature handling
4. Call graph — supplementary precision only

### E — Uncertainty-Aware Fallback
- CRITICAL: parser.py, expressions.py, conftest.py -> ALL tests
- HIGH: 4+ files, 100+ lines, dynamic features -> all module tests
- MEDIUM: 2+ files, 20+ lines -> all module tests
- LOW: no additional fallback

### F — Dynamic Worker Scheduling
- Greedy LPT bin-packing
- Dynamic worker count: w* = argmin(makespan + 2000*w)
- Expected: 1 worker for 80% of commits

**Projected score: 400-450 seconds**

---

## BACKUP 1: A + E + F (Simplified)

Trigger: Coverage build fails or NameRTS is too complex.

Components:
- File-level coverage (if available) or import graph as primary
- Import graph for module safety
- Uncertainty fallback (same as primary)
- Dynamic scheduling (same as primary)

**Projected score: 500-700 seconds**

---

## BACKUP 2: C + F (NameRTS-Only)

Trigger: Coverage recording completely fails.

Components:
- NameRTS bipartite graph as primary selection mechanism
- Dynamic scheduling
- Conservative fallback for core modules

**Projected score: 550-750 seconds**

---

## BACKUP 3: All Tests + 1 Worker

Trigger: Time running out, no working selector.

Components:
- Select ALL tests for every commit
- Assign to 1 worker

**Projected score: ~1,600 seconds (baseline)**
**Guarantee: Zero misses. A submission is better than none.**

---

## Activation Conditions

| Condition | Action |
|---|---|
| Docker build fails with coverage | Switch to Backup 1 |
| Import graph also fails | Switch to Backup 2 |
| < 2 hours remaining, no submission | Switch to Backup 3 |
| First submission scores > 600s | Investigate, iterate on Primary |
| E4 shows union recall < 85% | Broaden fallback rules |
| E5 shows cannot achieve zero misses | Maximum conservatism (all module tests for any change) |
