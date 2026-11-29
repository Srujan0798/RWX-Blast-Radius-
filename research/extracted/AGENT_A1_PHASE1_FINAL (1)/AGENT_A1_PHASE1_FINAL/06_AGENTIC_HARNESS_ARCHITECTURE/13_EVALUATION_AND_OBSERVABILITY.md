# Evaluation and Observability

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Purpose

Evaluation and observability provide the feedback loops necessary to measure progress, detect failures, and guide optimization during Phase 2. Without observability, the team cannot determine whether the selector is improving or degrading.

---

## 2. Key Metrics Dashboard

### Competition Score Metrics

| Metric | Target | Measurement Method |
|---|---|---|
| Total score | < 450s | Official evaluator on sample commits |
| Per-commit average | < 15s | Total score / 30 commits |
| Miss count | 0 | Compare selected tests to failing tests |
| Zero-miss rate | 100% | 0 misses on all 30 sample commits |

### Selection Quality Metrics

| Metric | Target | Measurement Method |
|---|---|---|
| Recall | > 90% | Failing tests selected / total failing tests |
| Precision proxy | > 50% reduction | (full_suite - selected) / full_suite |
| Coverage layer recall | > 80% | Failing tests caught by coverage alone |
| NameRTS layer marginal recall | > 5% | Failing tests caught only by NameRTS |
| Import layer marginal recall | > 3% | Failing tests caught only by import graph |
| Call graph marginal recall | > 2% | Failing tests caught only by call graph |

### Performance Metrics

| Metric | Target | Measurement Method |
|---|---|---|
| Selector runtime (30 commits) | < 12s | Python time module |
| Docker build time | < 600s | Docker build timer |
| Map loading time | < 200ms | Python time module |
| Per-commit selection time | < 400ms | Python time module |
| Worker scheduling time | < 5ms | Python time module |

### Reliability Metrics

| Metric | Target | Measurement Method |
|---|---|---|
| Output validation pass rate | 100% | validator.py on all outputs |
| Synthetic patch crash rate | 0% | 10 synthetic patches |
| Docker reproducibility | Pass | E12 experiment |
| Determinism | 100% | Same input -> same output (3 runs) |

---

## 3. Observability Infrastructure

### Logging Levels

| Level | Content | When |
|---|---|---|
| DEBUG | Per-layer selected test counts, risk classification, worker assignments | During development only |
| INFO | Commit number, selected count, worker count, estimated cost | Always |
| WARNING | Fallback triggered, high-risk commit, unusual patch patterns | Always |
| ERROR | Validation failure, map loading failure, parse error | Always |
| CRITICAL | Crash, non-deterministic output, build failure | Always |

### Per-Commit Log Format
```
[COMMIT 5] files=2 lines=15 risk=MEDIUM
  Coverage: 8 tests
  Import: 3 tests (1 new)
  NameRTS: 2 tests (0 new)
  Fallback: 0 tests
  Selected: 10 tests, workers=1, est_cost=3200ms
```

---

## 4. Evaluation Workflow

### After Every Code Change
1. Run unit tests for modified modules
2. Run selector on 5 sample commits (quick smoke test)
3. Check output validation
4. Check determinism (run twice, compare outputs)

### After Every Submission
1. Record official score
2. Compare to previous submission
3. Identify regression or improvement source
4. Update experiment priorities
5. Update risk register if new failure modes discovered

### Daily (or every 6 hours)
1. Run full experiment suite (E1-E12)
2. Update metrics dashboard
3. Review logs for warnings and errors
4. Adjust thresholds or architecture if metrics degrade

---

## 5. Failure Detection

### Automatic Failure Detection

| Failure Type | Detection Method | Alert Threshold |
|---|---|---|
| Selector crash | Exception in main loop | Any crash |
| Non-deterministic output | Hash comparison across 3 runs | Any mismatch |
| Validation failure | validator.py result | Any failure |
| Build timeout | Docker build timer | > 580s |
| Miss on sample commit | Compare to known answers | Any miss |
| Score regression | Official score > previous + 10% | > 10% increase |
| Runtime timeout | Selector time > 180s for 30 commits | > 180s |
| Memory exhaustion | Peak memory > 3GB | > 3GB |

### Alert Routing

| Alert Level | Action | Owner |
|---|---|---|
| CRITICAL | Stop all work, investigate immediately | A7 + A6 |
| HIGH | Log issue, schedule fix before next submission | A6 |
| MEDIUM | Log issue, address in next iteration | A5 |
| LOW | Log for review, no immediate action | A1 |
