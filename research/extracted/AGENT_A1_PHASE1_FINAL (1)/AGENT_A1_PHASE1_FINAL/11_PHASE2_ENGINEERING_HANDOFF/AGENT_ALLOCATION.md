# Phase 2 Agent Allocation

**Protocol:** P11
**Date:** 2026-11-21
**Agent:** A1
**Phase:** Phase 2 Handoff

---

## 1. Purpose

Define the 3-role implementation structure for Phase 2, replacing the over-engineered 7-agent hierarchy. Each role has clear responsibilities, skills, and deliverables. One person (or AI instance) wears all 3 hats sequentially.

---

## 2. Role Structure

### Role 1: Implementer

**Primary Responsibility:** Write all code, run experiments, fix bugs, make architectural decisions based on results.

**Skills Required:**
- Python coding (expert)
- AST analysis (intermediate)
- Test execution (intermediate)
- Debugging (expert)
- Algorithm design (intermediate)

**Deliverables:**
- selector.py (main entry point)
- patch_parser.py (M2)
- change_intelligence.py (M3)
- graph_engine.py (M4)
- impact_analyzer.py (M5)
- test_selector.py (M6)
- fallback_engine.py (M7)
- scheduler.py (M8)
- serializer.py (M9)
- validator.py (M10)
- loader.py
- All build scripts in build_scripts/
- Unit tests in tests/

**Decision Authority:**
- Module implementation details
- Algorithm choices within approved architecture
- Bug fixes and optimizations
- Threshold adjustments based on experiment results

**Time Allocation:** ~60% of Phase 2 time

---

### Role 2: Validator

**Primary Responsibility:** Verify output format, run validation tests, check determinism, run official scorer, monitor compliance.

**Skills Required:**
- Output validation (expert)
- Test result analysis (intermediate)
- Scorer execution (intermediate)
- Compliance checking (intermediate)

**Deliverables:**
- E0 (Baseline Reproduction) results
- E1 (Evaluator Compatibility) results
- E2 (Input Validation) results
- E3 (Output Validation) results
- E4 (Determinism) results
- E5 (Selection Correctness) results
- E10 (Synthetic Patches) results
- E11 (Validation Tests) results
- E24 (Run-to-Run Determinism) results
- E26 (Docker Reproducibility) results
- Compliance checklist completion

**Decision Authority:**
- Go/no-go on submission readiness
- Validation failure severity assessment
- Whether to proceed to next gate

**Time Allocation:** ~25% of Phase 2 time

---

### Role 3: Submitter

**Primary Responsibility:** Build Docker image, submit to competition, monitor leaderboard, handle infrastructure issues.

**Skills Required:**
- Docker (intermediate)
- Git (intermediate)
- Submission process (intermediate)
- Infrastructure troubleshooting (intermediate)

**Deliverables:**
- Dockerfile
- Docker build success
- Successful submissions to competition
- Leaderboard monitoring reports
- Infrastructure issue resolution

**Decision Authority:**
- When to submit
- Whether to use emergency backup
- Submission strategy (frequency, timing)

**Time Allocation:** ~15% of Phase 2 time

---

## 3. Role Interaction Model

### Sequential Execution (Single Implementer)

In a single-instance environment, the same person performs all roles sequentially:

```
Hour 0-3:   IMPLEMENTER — Write core modules
Hour 3-4:   VALIDATOR   — Run E0-E5, check correctness
Hour 4:     SUBMITTER   — Build Docker, FIRST SUBMISSION
Hour 4-7:   IMPLEMENTER — Refine based on results
Hour 7-8:   VALIDATOR   — Run experiments, validate improvements
Hour 8:     SUBMITTER   — SECOND SUBMISSION
Hour 8-12:  IMPLEMENTER — Optimization and refinement
Hour 12-13: VALIDATOR   — Final validation
Hour 13+:   SUBMITTER   — Additional submissions as time permits
```

### Decision Handoffs

1. **Implementer -> Validator:** "Core modules are ready. Please validate."
2. **Validator -> Submitter:** "All gates passed. Ready for submission."
3. **Submitter -> Implementer:** "Submission complete. Score is X. Here's what to optimize."
4. **Validator -> Implementer:** "E5 shows misses in module Y. Fix needed."

---

## 4. Module-to-Role Assignment

| Module | Primary Role | Secondary Role |
|---|---|---|
| M1 Input Validator | Validator | Implementer |
| M2 Patch Parser | Implementer | Validator |
| M3 Change Intelligence | Implementer | Validator |
| M4 Graph Engine | Implementer | Validator |
| M5 Impact Analyzer | Implementer | Validator |
| M6 Test Selector | Implementer | Validator |
| M7 Fallback Engine | Implementer | Validator |
| M8 Worker Scheduler | Implementer | Validator |
| M9 Output Serializer | Implementer | Validator |
| M10 Output Validator | Validator | Implementer |
| Build Scripts | Implementer | Submitter |
| Docker Build | Submitter | Implementer |
| Experiments | Validator | Implementer |
| Submission | Submitter | Validator |

---

## 5. Experiment-to-Role Assignment

| Experiment | Primary Role | When |
|---|---|---|
| E0 Baseline Reproduction | Validator | Hour 0 (first thing) |
| E1 Evaluator Compatibility | Validator | After selector works |
| E2 Input Validation | Validator | After M2 implemented |
| E3 Output Validation | Validator | After M10 implemented |
| E4 Determinism | Validator | Before first submission |
| E5 Selection Correctness | Validator | After core selection works |
| E6 Layer Recall | Implementer | After E5 passes |
| E7 Fallback Effectiveness | Validator | After E5 passes |
| E8 Coverage Granularity | Implementer | If time permits |
| E9 Call Graph Marginal | Implementer | If time permits (call graph dropped) |
| E10 Synthetic Patches | Validator | After first submission |
| E11 Validation Tests | Validator | Continuous |
| E12 Docker Reproducibility | Submitter | Before first submission |
| E14 Fallback Ablation | Validator | After E5 passes |
| E16 Worker Scheduling | Implementer | After core selection works |
| E18 Runtime Profiling | Validator | After implementation complete |
| E24 Run-to-Run Determinism | Validator | Before every submission |
| E26 Docker Reproducibility | Submitter | Before first submission |

---

## 6. Communication Protocol

### Within a Single Instance

No formal communication protocol is needed. The implementer simply switches hats:

1. **Implementer hat:** "I'm writing code now."
2. **Validator hat:** "I'm testing now."
3. **Submitter hat:** "I'm submitting now."

### Decision Log

All significant decisions are recorded in:
- `DECISIONS.md` (for architecture decisions)
- `experiments/` directory (for experiment results)
- `EXECUTION_HISTORY.md` (for timeline)

### Issue Escalation

If a role encounters a blocking issue:
1. **Implementer blocking issue:** Document in code comments, switch to Validator to assess impact
2. **Validator blocking issue:** Document in experiment notes, switch to Implementer to fix
3. **Submitter blocking issue:** Document in submission log, switch to Implementer for workaround

---

## 7. Time Budget by Role

### 35-Hour Phase 2 Allocation

| Role | Hours | Percentage | Activities |
|---|---|---|---|
| Implementer | 21 | 60% | Coding, debugging, optimization, build scripts |
| Validator | 9 | 25% | Testing, experiments, correctness validation |
| Submitter | 5 | 15% | Docker, submission, leaderboard monitoring |

### Critical Path Time Allocation

First 4 hours (to first submission):
- Implementer: 3 hours (modules + integration)
- Validator: 0.5 hours (quick validation)
- Submitter: 0.5 hours (Docker build + submit)

Hours 4-12 (to competitive submission):
- Implementer: 5 hours (refinement + optimization)
- Validator: 2 hours (experiments + validation)
- Submitter: 1 hour (submissions)

Hours 12-35 (iteration and polish):
- Implementer: 13 hours (continuous improvement)
- Validator: 6.5 hours (ongoing validation)
- Submitter: 3.5 hours (multiple submissions)
