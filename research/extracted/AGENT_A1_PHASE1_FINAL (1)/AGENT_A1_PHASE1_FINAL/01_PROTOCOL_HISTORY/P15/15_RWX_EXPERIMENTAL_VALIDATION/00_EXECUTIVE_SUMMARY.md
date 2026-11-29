# P09 Executive Summary — Experimental Validation

**Protocol:** P09
**Date:** 2026-11-21
**Classification:** EXPERIMENTAL VALIDATION BLUEPRINT

---

## 1. Mission

P09 designs the complete experimental methodology for validating the RWX Blast Radius implementation. Every architectural decision from P07-P08 must be testable, every module must have acceptance criteria, and every optimization must demonstrate measurable improvement. No claim is valid without experimental evidence.

---

## 2. Core Principle

**Do not tell us the architecture is correct because it looks correct. Design experiments that could prove it wrong.**

Every experiment must have:
- A falsifiable hypothesis
- A clear procedure
- Measurable metrics
- An acceptance threshold
- A failure condition

---

## 3. Twelve Validation Stages

| Stage | Purpose | Priority | Status |
|---|---|---|---|
| A — Baseline Reproduction | Establish trusted measurement environment | P0 | PLANNED |
| B — Input/Output Correctness | Validate I/O contract | P0 | PLANNED |
| C — Selection Correctness | Prove selected tests include failing tests | P0 | PLANNED |
| D — Safety Validation | Validate every selection technique's safety | P0 | PLANNED |
| E — Architecture Comparison | Compare competing architectures fairly | P1 | PLANNED |
| F — Ablation Studies | Determine which components actually help | P1 | PLANNED |
| G — Worker Scheduling | Optimize scheduling independently | P1 | PLANNED |
| H — Performance Profiling | Measure CPU, memory, storage, execution | P1 | PLANNED |
| I — Generalization | Test against unseen change types | P1 | PLANNED |
| J — Determinism | Ensure reproducible output | P0 | PLANNED |
| K — Adversarial Failure | Inject failures and verify recovery | P1 | PLANNED |
| L — Final Acceptance Gates | Formal go/no-go for submission | P0 | PLANNED |

---

## 4. Experiment Governance

All experiments follow the same governance structure:

```
EXPERIMENT_ID: E[0-9]+
ARCHITECTURE: Which architecture variant is being tested
HYPOTHESIS: Falsifiable prediction
INPUT: Required data and configuration
PROCEDURE: Step-by-step execution
EXPECTED_OUTPUT: What success looks like
METRICS: What to measure
ACCEPTANCE_THRESHOLD: Pass/fail criteria
FAILURE_CONDITION: When to reject the hypothesis
COMPLIANCE_CHECK: Whether the experiment is competition-legal
REPRODUCIBILITY: How to reproduce
STATUS: PLANNED / RUNNING / COMPLETE / FAILED
```

Unexecuted experiments have status PLANNED. Never mark an experiment COMPLETE without actual execution.

---

## 5. Key Metrics

### Competition Score Metrics
- Total official score (primary)
- Per-commit average cost
- Miss count (must be zero)
- Zero-miss rate

### Selection Quality Metrics
- Recall: failing tests selected / total failing tests
- Precision proxy: reduction vs full suite
- False positive count: selected but not failing tests
- False negative count: failing tests not selected (MISSES)

### Performance Metrics
- Selector runtime (30 commits)
- Per-commit selection time
- Map loading time
- Peak memory usage
- CPU time

### Reliability Metrics
- Output validation pass rate
- Determinism (3-run consistency)
- Synthetic patch crash rate
- Docker build reproducibility

---

## 6. Experiment Prioritization

### P0 — Immediately Essential (First 4 hours)
1. E0: Baseline reproduction
2. E1: Official evaluator compatibility
3. E2: Output contract correctness
4. E3: Selection correctness on sample commits
5. E4: Determinism validation

### P1 — High Value (Hours 4-12)
6. E5: Architecture comparison
7. E6: Ablation studies
8. E7: Worker scheduling benchmarks
9. E8: Safety validation
10. E9: Performance profiling
11. E10: Generalization testing

### P2 — Optimization (Hours 12-20)
12. E11: Adversarial failure injection
13. E12: Graph pruning effectiveness
14. E13: Coverage granularity comparison
15. E14: Call graph marginal contribution

### P3 — Optional (If time permits)
16. E15: Advanced synthetic patch types
17. E16: Cross-validation threshold calibration

---

## 7. Central Benchmark Ledger

All experiment results are recorded in a central benchmark ledger with standardized fields. The ledger schema is defined in `14_BENCHMARK_LEDGER_SCHEMA.csv`. No invented values are ever entered. Only actual measurements from executed experiments.

---

## 8. Acceptance Gates

Seven formal gates control Phase 2 progression:

1. **Gate 1 — Environment:** Container builds, no network deps, repo size OK
2. **Gate 2 — Contract:** Exact I/O format, valid JSON, correct field names
3. **Gate 3 — Correctness:** Official fixtures pass, sample evaluation matches expected
4. **Gate 4 — Safety:** Zero known misses on evaluated cases, fallback validated
5. **Gate 5 — Performance:** Within CPU/memory/time limits, score improves over baseline
6. **Gate 6 — Generalization:** Structural holdout scenarios pass, no overfitting
7. **Gate 7 — Submission:** Final repo passes conformance, MIT license correct, ready to submit

No submission proceeds past a gate without explicit evidence.
