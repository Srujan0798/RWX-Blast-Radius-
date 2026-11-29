# Graph and Task Orchestration

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Purpose

Graph and task orchestration manages the dependency relationships between development tasks, ensuring that work proceeds in the correct order and that parallel execution is maximized where safe. This is a development-process capability, not a product feature.

---

## 2. Task Dependency Graph

The Phase 2 development workflow is represented as a directed acyclic graph (DAG) of tasks:

### Nodes (Tasks)

| Task ID | Description | Estimated Duration | Owner |
|---|---|---|---|
| T1 | Clone sqlglot at pinned commit | 2 min | A3 |
| T2 | Build coverage map (pytest-cov) | 8 min | A4 |
| T3 | Build import graph (AST parse) | 2 min | A4 |
| T4 | Build NameRTS graph (AST + names) | 3 min | A4 |
| T5 | Build call graph (AST Call nodes) | 2 min | A4 |
| T6 | Build fixture map | 1 min | A4 |
| T7 | Run E1: Coverage feasibility | 10 min | A3 + A4 |
| T8 | Run E2: Import recall | 15 min | A4 |
| T9 | Run E3: Coverage recall | 10 min | A4 |
| T10 | Run E4: Multi-layer fusion | 30 min | A6 |
| T11 | Run E5: Risk threshold calibration | 30 min | A6 |
| T12 | Run E6: NameRTS pruning | 30 min | A4 |
| T13 | Run E7: Worker scheduling | 10 min | A6 |
| T14 | Run E8: Coverage granularity | 20 min | A4 |
| T15 | Run E9: Call graph marginal | 15 min | A4 |
| T16 | Run E10: Synthetic patches | 20 min | A7 |
| T17 | Run E11: Output validation | 10 min | A7 |
| T18 | Run E12: Docker reproducibility | 15 min | A3 |
| T19 | Implement selector core | 60 min | A4 |
| T20 | Implement patch parser | 30 min | A4 |
| T21 | Implement multi-layer selection | 45 min | A4 |
| T22 | Implement risk stratifier | 30 min | A6 |
| T23 | Implement worker scheduler | 20 min | A6 |
| T24 | Implement output validator | 15 min | A7 |
| T25 | Write Dockerfile | 15 min | A3 |
| T26 | Write build script | 20 min | A3 |
| T27 | Integration test | 30 min | A7 |
| T28 | FIRST SUBMISSION | 5 min | A3 |
| T29 | Analyze results | 15 min | A6 |
| T30 | Iterate and resubmit | 30 min | A4 + A6 |

### Edges (Dependencies)

T1 -> T2, T3, T4, T5, T6
T2 -> T7, T9, T14
T3 -> T8, T10
T4 -> T10, T12
T5 -> T10, T15
T6 -> T10
T7 -> T8, T9, T10
T8, T9, T10 -> T11
T10 -> T12, T13, T15
T11 -> T19
T12, T13, T14, T15 -> T19
T19 -> T20, T21, T22, T23, T24
T20, T21, T22, T23, T24 -> T27
T25, T26 -> T18
T27 -> T28
T28 -> T29
T29 -> T30

---

## 3. Critical Path

The longest dependency chain determines minimum time to first submission:

T1 (2) -> T2 (8) -> T7 (10) -> T10 (30) -> T11 (30) -> T19 (60) -> T27 (30) -> T28 (5)
= 175 minutes ~ 3 hours

With parallel execution of independent branches, estimated time to first submission: 2.5-3 hours.

---

## 4. Parallel Execution Strategy

### Wave 1 (Hour 0-0.5): Foundation
- T1: Clone repo
- T2, T3, T4, T5, T6: Build all maps in parallel

### Wave 2 (Hour 0.5-1.5): Experiments
- T7: Coverage feasibility
- T8, T9: Import and coverage recall (parallel)
- T10: Multi-layer fusion (depends on T8, T9)
- T12, T13, T14, T15: Optimization experiments (parallel with T10)

### Wave 3 (Hour 1.5-3.0): Implementation
- T11: Risk calibration (depends on T10)
- T19: Selector core (depends on T11)
- T20-T24: Module implementation (parallel after T19)
- T25, T26: Docker and build script (parallel with implementation)

### Wave 4 (Hour 3.0-3.5): Validation and Submission
- T27: Integration test
- T16-T18: Synthetic patches, validation, Docker reproducibility
- T28: First submission

---

## 5. Task Orchestration Principles

1. Never block the critical path. Map building (T2-T6) and selector implementation (T19) are on the critical path.
2. Experiments can run in parallel. E1-E15 are mostly independent once maps are built.
3. Implementation follows validation. Do not implement features that experiments show are not worth the complexity.
4. Integration is a separate task. Test each module independently, then integrate.
5. Submission is a task with a deadline. T28 must happen regardless of whether all experiments are complete.
