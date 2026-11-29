# Determinism and Reproducibility

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Ensure the selector produces identical output for identical input across multiple runs, across different environments, and after Docker rebuilds. Non-deterministic output may cause score inconsistency or rejection.

---

## 2. Sources of Non-Determinism

### Source 1: Set Iteration Order
Python sets are unordered. Iterating over a set and using the order for decision-making (e.g., worker assignment tie-breaking) can produce different results across runs.

**Mitigation:** Sort all sets before iteration. Use deterministic tie-breaking rules.

### Source 2: Dictionary Iteration Order
Python 3.7+ preserves insertion order for dicts, but this is an implementation detail that should not be relied upon for determinism.

**Mitigation:** Sort dictionary keys before iteration where order matters.

### Source 3: os.walk() File Ordering
os.walk() returns files in arbitrary order depending on the filesystem.

**Mitigation:** Sort directory listings before processing.

### Source 4: Time-Dependent Logic
Using time.now() or similar in the selector logic would make output non-deterministic.

**Mitigation:** No time-dependent logic in the selector.

### Source 5: Randomness
Using random module would make output non-deterministic.

**Mitigation:** No randomness in the selector. Fixed seeds if any probabilistic logic is added (not planned).

### Source 6: Float Precision
Floating-point arithmetic can produce tiny differences across platforms.

**Mitigation:** Use integer arithmetic for all cost calculations (durations in milliseconds).

---

## 3. Experiment E24: Run-to-Run Determinism

**Experiment ID:** E24
**Hypothesis:** The selector produces byte-for-byte identical output for 3 consecutive runs on the same input.
**Priority:** P0 — BLOCKING
**Status:** PLANNED

### Procedure
1. Run selector on all 30 sample commits
2. Save results.jsonl
3. Run selector again on the same input (fresh process)
4. Save results.jsonl
5. Run selector a third time
6. Compare all three outputs byte-for-byte

### Metrics
- Run 1 vs Run 2: identical / different
- Run 2 vs Run 3: identical / different
- First differing line (if any)
- First differing character (if any)

### Acceptance Threshold
- 100% identical across all 3 runs

### Failure Condition
- Any difference between runs indicates a non-determinism source
- Must identify and fix the source before submission

---

## 4. Experiment E25: Cross-Environment Reproducibility

**Experiment ID:** E25
**Hypothesis:** The selector produces identical output when run in different environments (local vs Docker).
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Run selector locally (development machine)
2. Build Docker image and run selector in container
3. Compare outputs

### Metrics
- Local vs Docker output: identical / different

### Acceptance Threshold
- 100% identical between local and Docker

### Failure Condition
- Differences may indicate environment-dependent behavior (e.g., path separators, line endings)

---

## 5. Experiment E26: Docker Build Reproducibility

**Experiment ID:** E26
**Hypothesis:** Building the Docker image from scratch produces a working selector with identical output.
**Priority:** P0 — BLOCKING
**Status:** PLANNED

### Procedure
1. Clean build: remove all cached Docker layers
2. Build Docker image from Dockerfile
3. Run selector in container on sample commits
4. Compare output to expected

### Metrics
- Build success / failure
- Build time
- Selector output correctness

### Acceptance Threshold
- Build succeeds within 10 minutes
- Output is valid and deterministic

---

## 6. Determinism Checklist

Before every submission, verify:

- [ ] All sets are sorted before iteration in selection logic
- [ ] All sets are sorted before iteration in scheduling logic
- [ ] Worker assignment tie-breaking is deterministic (lowest worker index first)
- [ ] Dictionary keys are sorted where order affects output
- [ ] os.walk() / os.listdir() results are sorted
- [ ] No time-dependent logic in selector
- [ ] No randomness in selector
- [ ] Integer arithmetic used for all cost calculations
- [ ] Test IDs are sorted in output JSON
- [ ] Worker test lists are sorted in output JSON
- [ ] E24 (run-to-run determinism) passes
- [ ] E26 (Docker reproducibility) passes

---

## 7. Reproducibility Record

For every experiment, record:
- Python version
- Operating system
- Docker image hash
- Git commit hash of selector code
- Map generation timestamp
- Random seed (if any)
- Execution timestamp

This ensures that any result can be reproduced exactly.
