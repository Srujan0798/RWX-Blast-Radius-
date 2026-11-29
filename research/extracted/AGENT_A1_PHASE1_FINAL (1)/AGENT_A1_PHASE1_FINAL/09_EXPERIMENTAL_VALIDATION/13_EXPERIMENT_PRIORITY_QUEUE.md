# Experiment Priority Queue

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

The experiment priority queue defines the order in which experiments should be executed during Phase 2. Experiments are prioritized by their impact on the submission decision and their time cost. P0 experiments are blocking — the architecture cannot proceed without them. P1 experiments are high-value for optimization. P2 experiments are for refinement. P3 experiments are optional.

---

## 2. Priority Definitions

| Priority | Description | Blocking? | Time Budget |
|---|---|---|---|
| P0 | Essential for first submission | YES | Hours 0-4 |
| P1 | High-value for score optimization | NO | Hours 4-12 |
| P2 | Refinement and validation | NO | Hours 12-20 |
| P3 | Optional if time permits | NO | Hours 20+ |

---

## 3. P0 — Essential Experiments (Hours 0-4)

These experiments must pass before the first submission. They validate correctness, safety, and compliance.

| Order | ID | Name | Time | Blocking Reason |
|---|---|---|---|---|---|
| 1 | E0 | Baseline Reproduction | 15 min | Validates scoring understanding |
| 2 | E1 | Evaluator Compatibility | 10 min | Validates output format |
| 3 | E2 | Input Validation | 15 min | Validates edge case handling |
| 4 | E3 | Output Validation | 15 min | Validates output correctness |
| 5 | E4 | Determinism Validation | 10 min | Validates reproducibility |
| 6 | E5 | Selection Correctness | 30 min | Validates zero misses on samples |
| 7 | E7 | Fallback Effectiveness | 20 min | Validates safety net |
| 8 | E24 | Run-to-Run Determinism | 10 min | Validates output stability |
| 9 | E26 | Docker Reproducibility | 15 min | Validates build and runtime |

**Total P0 time: ~2.5 hours**

**Execution order:** E0 -> E1 -> E2/E3/E4 (parallel) -> E5 -> E7 -> E24 -> E26

---

## 4. P1 — High-Value Experiments (Hours 4-12)

These experiments optimize the architecture and validate design decisions.

| Order | ID | Name | Time | Value |
|---|---|---|---|---|
| 10 | E6 | Per-Layer Recall Analysis | 30 min | Identifies layer value |
| 11 | E8 | Safety of Individual Layers | 20 min | Validates monotonicity |
| 12 | E9 | Dynamic Feature Safety | 20 min | Validates fallback for dynamic features |
| 13 | E10 | Synthetic Patch Safety | 20 min | Validates edge case handling |
| 14 | E11 | Coverage Layer Ablation | 30 min | Tests coverage necessity |
| 15 | E12 | NameRTS Layer Ablation | 30 min | Tests NameRTS value |
| 16 | E13 | Call Graph Ablation | 20 min | Tests call graph value |
| 17 | E14 | Fallback Ablation | 20 min | Tests fallback necessity (CRITICAL) |
| 18 | E16 | Worker Count Comparison | 15 min | Optimizes scheduling |
| 19 | E18 | Runtime Profiling | 15 min | Identifies bottlenecks |
| 20 | E19 | Memory Profiling | 10 min | Validates resource usage |

**Total P1 time: ~4.5 hours**

**Execution order:** E14 first (safety critical), then E6/E11/E12/E13 (ablations), then E16/E18/E19 (performance), then E8/E9/E10 (safety edge cases)

---

## 5. P2 — Refinement Experiments (Hours 12-20)

These experiments refine thresholds, test generalization, and validate adversarial cases.

| Order | ID | Name | Time | Value |
|---|---|---|---|---|
| 21 | E15 | Dynamic Scheduling Ablation | 15 min | Tests scheduling value |
| 22 | E17 | Scheduling Computation Cost | 10 min | Validates scheduling overhead |
| 23 | E20 | Build-Time Profiling | 15 min | Validates build performance |
| 24 | E21 | Change Type Distribution | 15 min | Identifies overfitting risks |
| 25 | E22 | Synthetic Generalization | 20 min | Tests unseen change types |
| 26 | E23 | Leave-One-Category-Out | 30 min | Tests threshold generalization |
| 27 | E25 | Cross-Environment Reproducibility | 15 min | Validates Docker consistency |

**Total P2 time: ~2 hours**

---

## 6. P3 — Optional Experiments (Hours 20+)

| Order | ID | Name | Time | Value |
|---|---|---|---|---|
| 28 | E27 | Advanced Synthetic Patches | 30 min | Additional edge case coverage |
| 29 | E28 | Cross-Validation Threshold Calibration | 20 min | Fine-tune risk thresholds |
| 30 | E29 | Decorator Propagation Test | 15 min | Specific Python feature test |

**Total P3 time: ~1 hour**

---

## 7. Experiment Dependency Graph

```
E0 (Baseline)
  |
  v
E1 (Evaluator) --> E2 (Input) + E3 (Output) + E4 (Determinism)
  |                    |            |              |
  |                    v            v              v
  |                 E5 (Correctness) <-----------+
  |                    |
  |                    v
  |                 E7 (Fallback) --> E14 (Fallback Ablation)
  |                    |
  |                    v
  |                 E24 (Determinism) + E26 (Docker)
  |
  v
E6 (Layer Recall) --> E11 (Coverage Abl.) + E12 (NameRTS Abl.) + E13 (Call Graph Abl.)
  |
  v
E8 (Layer Safety) + E9 (Dynamic Features) + E10 (Synthetic Patches)
  |
  v
E16 (Worker Scheduling) --> E15 (Scheduling Abl.) + E17 (Scheduling Cost)
  |
  v
E18 (Runtime Profile) + E19 (Memory Profile) + E20 (Build Profile)
  |
  v
E21 (Change Types) --> E22 (Generalization) --> E23 (Leave-One-Out)
  |
  v
E25 (Cross-Environment)
```

---

## 8. Critical Path to First Submission

The shortest path through P0 experiments to first submission:

```
E0 (15 min) -> E1 (10 min) -> E2/E3/E4 (15 min parallel) -> E5 (30 min) -> E7 (20 min) -> E24 (10 min) -> E26 (15 min)
Total: ~115 minutes = ~2 hours
```

With parallel execution of independent experiments, the critical path is approximately **2 hours**.

---

## 9. Experiment Status Tracking

| ID | Name | Priority | Status | Owner | Result | Decision |
|---|---|---|---|---|---|---|
| E0 | Baseline Reproduction | P0 | PLANNED | A3 | | |
| E1 | Evaluator Compatibility | P0 | PLANNED | A7 | | |
| E2 | Input Validation | P0 | PLANNED | A7 | | |
| E3 | Output Validation | P0 | PLANNED | A7 | | |
| E4 | Determinism Validation | P0 | PLANNED | A7 | | |
| E5 | Selection Correctness | P0 | PLANNED | A6 | | |
| E6 | Per-Layer Recall | P1 | PLANNED | A4 | | |
| E7 | Fallback Effectiveness | P0 | PLANNED | A6 | | |
| E8 | Layer Safety | P1 | PLANNED | A7 | | |
| E9 | Dynamic Feature Safety | P1 | PLANNED | A4 | | |
| E10 | Synthetic Patches | P1 | PLANNED | A7 | | |
| E11 | Coverage Ablation | P1 | PLANNED | A6 | | |
| E12 | NameRTS Ablation | P1 | PLANNED | A6 | | |
| E13 | Call Graph Ablation | P1 | PLANNED | A6 | | |
| E14 | Fallback Ablation | P0 | PLANNED | A6 | | |
| E15 | Scheduling Ablation | P2 | PLANNED | A6 | | |
| E16 | Worker Scheduling | P1 | PLANNED | A6 | | |
| E17 | Scheduling Cost | P2 | PLANNED | A6 | | |
| E18 | Runtime Profiling | P1 | PLANNED | A7 | | |
| E19 | Memory Profiling | P1 | PLANNED | A7 | | |
| E20 | Build Profiling | P2 | PLANNED | A3 | | |
| E21 | Change Type Distribution | P2 | PLANNED | A6 | | |
| E22 | Synthetic Generalization | P2 | PLANNED | A7 | | |
| E23 | Leave-One-Category-Out | P2 | PLANNED | A6 | | |
| E24 | Run-to-Run Determinism | P0 | PLANNED | A7 | | |
| E25 | Cross-Environment Repro | P2 | PLANNED | A3 | | |
| E26 | Docker Reproducibility | P0 | PLANNED | A3 | | |
| E27 | Advanced Synthetic | P3 | PLANNED | A7 | | |
| E28 | Threshold Calibration | P3 | PLANNED | A6 | | |
| E29 | Decorator Propagation | P3 | PLANNED | A4 | | |
