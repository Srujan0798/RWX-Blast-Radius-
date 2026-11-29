# Acceptance Gates

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

The seven acceptance gates control Phase 2 progression. No submission proceeds past a gate without explicit evidence. Each gate has measurable criteria, required artifacts, and a go/no-go decision.

---

## 2. Gate 1 — Environment Validation

**Purpose:** Verify the build and runtime environment meets all official constraints.
**When:** Before any code is written.
**Owner:** A3 (Submission)

### Criteria
- [ ] Docker builds successfully within 10 minutes
- [ ] Container runs with correct user and permissions
- [ ] No network access at runtime
- [ ] Repository size under 20 MB
- [ ] Python standard library only at runtime
- [ ] 2 CPU / 4 GB RAM runtime constraints understood

### Required Artifacts
- Dockerfile that builds successfully
- Build log showing completion time
- Repository size check output

### Go/No-Go
- **GO:** All criteria pass. Proceed to Gate 2.
- **NO-GO:** Fix environment issues before proceeding.

---

## 3. Gate 2 — Contract Correctness

**Purpose:** Verify exact input/output contract compliance.
**When:** After basic selector skeleton is implemented.
**Owner:** A7 (System)

### Criteria
- [ ] selector.py reads patches/ and tests.json correctly
- [ ] Output is valid JSON Lines format
- [ ] Each line has exactly "test_ids" and "workers" fields
- [ ] test_ids are integers present in tests.json
- [ ] workers is a list of non-empty lists
- [ ] No duplicate test_ids within a commit
- [ ] No worker overlap
- [ ] At most 8 workers per commit
- [ ] No diagnostic output to stdout

### Required Artifacts
- E2 results (input validation tests)
- E3 results (output validation tests)
- E4 results (determinism tests)

### Go/No-Go
- **GO:** All validation tests pass. Proceed to Gate 3.
- **NO-GO:** Fix contract violations before proceeding.

---

## 4. Gate 3 — Correctness

**Purpose:** Verify the selector produces correct results on official fixtures.
**When:** After core selection logic is implemented.
**Owner:** A6 (Orchestration)

### Criteria
- [ ] Official baseline score is reproducible (E0)
- [ ] Our selector score is computed correctly (E1)
- [ ] Sample evaluation behaves as expected
- [ ] No unsupported assumptions in the code
- [ ] All modules have unit tests

### Required Artifacts
- E0 results (baseline reproduction)
- E1 results (evaluator compatibility)
- Unit test results for all modules

### Go/No-Go
- **GO:** Baseline reproduced, scoring understood. Proceed to Gate 4.
- **NO-GO:** Debug scoring or baseline reproduction issues.

---

## 5. Gate 4 — Safety

**Purpose:** Verify the selector does not miss failing tests on evaluated cases.
**When:** After full D+E+F architecture is implemented.
**Owner:** A6 (Orchestration) + A4 (Implementation)

### Criteria
- [ ] Zero missed failing tests on all 30 sample commits (E5)
- [ ] Fallback layer prevents all residual misses (E7)
- [ ] Dynamic feature handling is validated (E9)
- [ ] Synthetic patch safety tests pass (E10)
- [ ] Adversarial P0 tests pass (E11)

### Required Artifacts
- E5 results (selection correctness)
- E7 results (fallback effectiveness)
- E9 results (dynamic feature safety)
- E10 results (synthetic patches)
- Adversarial test results

### Go/No-Go
- **GO:** Zero misses confirmed. Proceed to Gate 5.
- **NO-GO:** Investigate and fix miss sources. May require architecture changes.

---

## 6. Gate 5 — Performance

**Purpose:** Verify the selector meets runtime and resource constraints.
**When:** After implementation is complete.
**Owner:** A7 (System)

### Criteria
- [ ] Selector completes 30 commits in under 3 minutes (E18)
- [ ] Peak memory under 100 MB (E19)
- [ ] Docker build completes in under 10 minutes (E20)
- [ ] Score improves over baseline
- [ ] Worker scheduling is optimal (E16)

### Required Artifacts
- E16 results (worker scheduling)
- E18 results (runtime profiling)
- E19 results (memory profiling)
- E20 results (build profiling)

### Go/No-Go
- **GO:** Performance within limits. Proceed to Gate 6.
- **NO-GO:** Optimize bottlenecks or simplify architecture.

---

## 7. Gate 6 — Generalization

**Purpose:** Verify the selector generalizes beyond the sample commits.
**When:** Before first official submission.
**Owner:** A6 (Orchestration)

### Criteria
- [ ] Structural holdout scenarios pass (E22)
- [ ] No dependence on prohibited lookup tables
- [ ] Multiple change types are handled (E21)
- [ ] Synthetic edge cases pass (E10)
- [ ] Thresholds are not overfitted (E23)

### Required Artifacts
- E21 results (change type distribution)
- E22 results (synthetic generalization)
- E23 results (leave-one-out validation)

### Go/No-Go
- **GO:** Generalization validated. Proceed to Gate 7.
- **NO-GO:** Broaden fallback rules or add synthetic coverage.

---

## 8. Gate 7 — Final Submission

**Purpose:** Verify the submission is ready for the official evaluator.
**When:** Before every submission.
**Owner:** A3 (Submission) + A2 (Quality Gate)

### Criteria
- [ ] Final repository passes official conformance checks
- [ ] MIT license and required attribution are correct
- [ ] Public repository is available (if required)
- [ ] Docker image builds and runs successfully
- [ ] Output is deterministic (E24)
- [ ] Output is reproducible in Docker (E25, E26)
- [ ] All P0 adversarial tests pass
- [ ] Code review checklist complete
- [ ] No hardcoded sample answers
- [ ] No prohibited techniques

### Required Artifacts
- E24 results (determinism)
- E25 results (cross-environment reproducibility)
- E26 results (Docker reproducibility)
- Code review sign-off from A2
- Compliance checklist completion

### Go/No-Go
- **GO:** Submit to competition.
- **NO-GO:** Fix any blocking issue before submission.

---

## 9. Gate Decision Log

| Gate | Date | Decision | Evidence | Owner |
|---|---|---|---|---|
| Gate 1 | TBD | PENDING | | A3 |
| Gate 2 | TBD | PENDING | | A7 |
| Gate 3 | TBD | PENDING | | A6 |
| Gate 4 | TBD | PENDING | | A6 |
| Gate 5 | TBD | PENDING | | A7 |
| Gate 6 | TBD | PENDING | | A6 |
| Gate 7 | TBD | PENDING | | A3 |
