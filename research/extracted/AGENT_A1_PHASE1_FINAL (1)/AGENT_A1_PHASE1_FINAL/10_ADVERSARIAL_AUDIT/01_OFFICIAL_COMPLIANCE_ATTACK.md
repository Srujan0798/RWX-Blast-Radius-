# Official Compliance Attack

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** COMPLIANCE AUDIT

---

## 1. Purpose

Audit the proposed D+E+F architecture against every official RWX Blast Radius rule. Identify any component, technique, or artifact that could result in disqualification. No assumption is safe until verified against the official documentation.

---

## 2. Official Rules Summary

Source: https://www.joinbuilders.org/buildathon/tracks/blast-radius

1. Input: patches/ directory with .diff files, tests.json
2. Output: results.jsonl with one JSON line per commit
3. Each line: {"test_ids": [...], "workers": [[...], [...]]}
4. test_ids must be valid integers from tests.json
5. No duplicate test_ids within a commit
6. workers is a list of non-empty lists
7. Each worker's tests must be a subset of test_ids
8. Union of all workers equals test_ids, no overlap
9. At most 8 workers per commit
10. No runtime network access
11. Read-only filesystem at runtime
12. /tmp limited to 64 MB
13. 2 CPUs, 4 GB RAM at runtime
14. 4 CPUs, 8 GB RAM during build
15. Build must complete within 10 minutes
16. Repository size under 20 MB
17. No prohibited techniques (patch-to-test lookup tables, ML on samples)
18. MIT license required for public repository

---

## 3. Compliance Matrix

| Component | Rule | Status | Evidence | Risk |
|---|---|---|---|---|
| Coverage map generation | Build-time only | COMPLIANT | pytest-cov at build time | LOW |
| Import graph generation | Build-time only | COMPLIANT | AST parsing at build time | LOW |
| NameRTS graph generation | Build-time only | COMPLIANT | AST parsing at build time | LOW |
| Call graph generation | Build-time only | COMPLIANT | AST parsing at build time | LOW |
| Risk threshold calibration | Build-time only | COMPLIANT | Sample data analysis at build time | LOW |
| Patch parsing at runtime | Stdlib only (re) | COMPLIANT | Python re module | LOW |
| Graph queries at runtime | Stdlib only (json) | COMPLIANT | Python json module | LOW |
| Worker scheduling | Stdlib only | COMPLIANT | Pure Python algorithm | LOW |
| Output validation | Stdlib only | COMPLIANT | Pure Python validation | LOW |
| JSON serialization | Stdlib only (json) | COMPLIANT | Python json module | LOW |
| No network access | Runtime restriction | COMPLIANT | No socket, urllib, requests usage | LOW |
| Read-only filesystem | Runtime restriction | COMPLIANT | No file writes except results.jsonl | LOW |
| /tmp usage | 64 MB limit | COMPLIANT | No temp files needed | LOW |
| 2 CPU / 4 GB RAM | Runtime restriction | COMPLIANT | Single-threaded, ~35 MB memory | LOW |
| Build time < 10 min | Build restriction | CONDITIONAL | Pre-built maps required | MEDIUM |
| Repo size < 20 MB | Build restriction | COMPLIANT | Maps ~1-2 MB | LOW |
| No prohibited techniques | Competition rule | COMPLIANT | No lookup tables, no ML | LOW |
| MIT license | Submission requirement | PENDING | Must be added before submission | MEDIUM |

---

## 4. Critical Compliance Risks

### Risk 1: Build Time Exceeds 10 Minutes (HIGH)
**Issue:** Running the full sqlglot test suite with pytest-cov, plus AST parsing for 4 graphs, plus threshold calibration, exceeds 10 minutes in Docker.
**Evidence:** P08-04 estimates sequential build at 12-20.5 minutes.
**Mitigation:** Pre-build all maps locally and commit them. Docker build only copies files (~1-2 minutes).
**Compliance Status:** PERMITTED. Maps are derived from baseline codebase only. No patch-specific data.
**Residual Risk:** LOW — Pre-built maps are compliant and proven approach.

### Risk 2: Risk Threshold Calibration on Sample Commits (MEDIUM)
**Issue:** Calibrating risk thresholds using the 30 sample commits could be interpreted as using evaluation data to optimize the selector.
**Evidence:** The calibration uses change features (file count, line count, core module flags) and sample outcomes to find thresholds. This is heuristic calibration, not machine learning.
**Mitigation:** The calibration produces general rules ("if 4+ files changed, select all module tests"), not patch-specific mappings. This is analogous to tuning a threshold on validation data.
**Compliance Status:** LIKELY PERMITTED. General heuristic calibration is standard practice. However, this is a gray area.
**Residual Risk:** MEDIUM — If organizers interpret this as "using sample answers to optimize," it could be challenged. Recommendation: Use conservative fixed thresholds without sample-based calibration as the primary approach. Calibration is supplementary validation only.

### Risk 3: Precomputed Maps Contain Test-Specific Information (LOW)
**Issue:** The coverage map records which tests executed which functions. This could be seen as test-specific data.
**Evidence:** Coverage recording is a standard testing practice. The map records general execution relationships from the baseline test suite, not patch-specific information.
**Mitigation:** The coverage map is derived from running the baseline test suite, which is permitted. It does not contain any information about which tests fail for which patches.
**Compliance Status:** PERMITTED. Coverage-based test selection is a well-established, permitted technique.
**Residual Risk:** VERY LOW

### Risk 4: NameRTS Graph Contains Test Names (LOW)
**Issue:** The NameRTS graph records which code elements define and use which names, including test function names.
**Evidence:** Test function names are part of the codebase. Recording name usage relationships is general static analysis.
**Mitigation:** The graph does not record patch-to-test mappings. It records general symbol relationships.
**Compliance Status:** PERMITTED.
**Residual Risk:** VERY LOW

### Risk 5: Dynamic Scheduling Uses Test Durations from tests.json (LOW)
**Issue:** Using test durations to optimize worker assignment could be seen as using evaluation metadata.
**Evidence:** tests.json is an official input provided by the competition. Using it for scheduling is explicitly permitted.
**Compliance Status:** PERMITTED. tests.json is a required input.
**Residual Risk:** NONE

---

## 5. Prohibited Techniques Audit

### Prohibited: Patch-to-Test Lookup Tables
**Status:** NOT USED. The architecture uses general dependency analysis, not patch-specific mappings.
**Evidence:** All maps are derived from the baseline codebase, not from sample commit outcomes.

### Prohibited: Machine Learning on Sample Commits
**Status:** NOT USED. Risk thresholds are hand-crafted heuristics, not ML models.
**Evidence:** Thresholds are simple if-then rules based on file count, line count, and module name. No model training occurs.

### Prohibited: Runtime Network Access
**Status:** NOT USED. Only Python standard library at runtime.
**Evidence:** No socket, urllib, http.client, or requests usage in the selector.

### Prohibited: Modifying Official Evaluator
**Status:** NOT USED. The official scorer is not modified.
**Evidence:** The selector produces output that the official scorer evaluates. No modification of the scorer.

---

## 6. License Compliance Audit

### Third-Party Dependencies

| Dependency | License | Usage | Redistributable? |
|---|---|---|---|
| pytest | MIT | Build-time only | Yes |
| pytest-cov | MIT | Build-time only | Yes |
| pytest-xdist | MIT | Build-time only | Yes |
| Python stdlib | PSF | Runtime | Yes |

**Status:** All build-time dependencies are MIT-licensed and used only during Docker build. They are not included in the submitted repository. The runtime selector uses only Python standard library (PSF license, compatible with MIT).

### Research Algorithm Reimplementation

| Algorithm | Source | License | Status |
|---|---|---|---|
| NameRTS principles | Wang et al. arXiv:2605.25356 | Research paper (no code used) | COMPLIANT |
| Ekstazi principles | Gligoric et al. ISSTA 2015 | Research paper (no code used) | COMPLIANT |
| LPT scheduling | Graham 1969 | Public domain algorithm | COMPLIANT |
| PyCG call graph concepts | Salis et al. 2021 | Research paper (no code used) | COMPLIANT |

**Status:** All algorithms are reimplemented from published descriptions. No third-party code is copied.

### MIT License Requirement
**Status:** PENDING. The submitted repository must include an MIT license file.
**Action Required:** Add LICENSE file before submission.

---

## 7. Compliance Verdict

**OVERALL STATUS: COMPLIANT WITH MITIGATION**

The D+E+F architecture is compliant with all official rules provided that:
1. Maps are pre-built locally (not generated during Docker build)
2. Risk threshold calibration uses general heuristics, not patch-specific optimization
3. MIT license is included in the submitted repository
4. No prohibited techniques are introduced during implementation

**No disqualification risks identified in the current architecture.**
