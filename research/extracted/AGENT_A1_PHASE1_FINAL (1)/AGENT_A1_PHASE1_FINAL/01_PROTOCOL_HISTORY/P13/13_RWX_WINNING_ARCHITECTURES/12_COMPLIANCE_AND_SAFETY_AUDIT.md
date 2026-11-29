# Compliance and Safety Audit

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** VERIFIED FACT + COMPLIANCE ASSESSMENT

---

## 1. Official Competition Rules Summary

Per the official RWX Blast Radius specification and SCORING.md:

### Permitted
- General static analysis of the codebase (AST parsing, import extraction, name analysis)
- Coverage recording during build time (pytest-cov, dynamic contexts)
- Precomputed dependency maps (import graph, coverage map, call graph, fixture map)
- Deterministic test selection algorithms
- Worker scheduling optimization
- Risk-based heuristics and conservative fallback rules

### Prohibited
- Patch-to-failing-test lookup tables (memorizing sample commit answers)
- Machine learning models trained on the 30 sample commits
- Runtime network access
- External dependencies beyond Python standard library at runtime
- Non-deterministic behavior (randomness, time-dependent output)

### Resource Limits
- Build time: 10 minutes
- Runtime: 3 minutes (practice) / 4.5 minutes (final) for 30 commits
- Runtime CPU: 2 cores
- Runtime memory: 4 GB
- Repository size: 20 MB
- /tmp: 64 MB
- No runtime network

---

## 2. Per-Architecture Compliance Audit

### Architecture A — Conservative File-Level Selector

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | Selection based on file-level coverage and import relationships |
| No ML on sample commits | COMPLIANT | Rule-based deterministic selection |
| No runtime network | COMPLIANT | All maps precomputed at build time |
| Stdlib only at runtime | COMPLIANT | JSON loading and set operations only |
| Deterministic output | COMPLIANT | Same inputs always produce same outputs |
| Repository size < 20 MB | COMPLIANT | File-level maps are compact (< 1 MB) |
| Build time < 10 min | COMPLIANT | Coverage + import extraction is fast |
| Runtime < 3 min | COMPLIANT | < 1ms per commit |

**Overall: FULLY COMPLIANT**

---

### Architecture B — AST Symbol-Level Static Analysis

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | Selection based on AST-derived symbol dependencies |
| No ML on sample commits | COMPLIANT | Static analysis only |
| No runtime network | COMPLIANT | All graphs precomputed at build time |
| Stdlib only at runtime | COMPLIANT | Graph traversal with stdlib only |
| Deterministic output | COMPLIANT | AST parsing is deterministic |
| Repository size < 20 MB | COMPLIANT | Symbol graphs are moderate size (< 5 MB) |
| Build time < 10 min | COMPLIANT | AST parsing is fast (< 10s for sqlglot) |
| Runtime < 3 min | COMPLIANT | Graph traversal is fast (< 50ms per commit) |

**Overall: FULLY COMPLIANT**

---

### Architecture C — NameRTS-Inspired Name-Dependency Graph

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | Selection based on name propagation from bipartite graph |
| No ML on sample commits | COMPLIANT | Graph-based deterministic propagation |
| No runtime network | COMPLIANT | Graph precomputed at build time |
| Stdlib only at runtime | COMPLIANT | Graph traversal with stdlib only |
| Deterministic output | COMPLIANT | Reachability computation is deterministic |
| Repository size < 20 MB | COMPLIANT | Bipartite graph is moderate size (< 3 MB) |
| Build time < 10 min | COMPLIANT | AST parsing + graph construction is fast |
| Runtime < 3 min | COMPLIANT | Propagation is fast (< 100ms per commit) |

**Overall: FULLY COMPLIANT**

---

### Architecture D — Coverage-Graph Hybrid

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | Selection based on union of coverage, import, name, call layers |
| No ML on sample commits | COMPLIANT | Multi-layer deterministic fusion |
| No runtime network | COMPLIANT | All maps precomputed at build time |
| Stdlib only at runtime | COMPLIANT | JSON loading, set unions, graph traversal with stdlib |
| Deterministic output | COMPLIANT | Monotonic union is deterministic |
| Repository size < 20 MB | LIKELY COMPLIANT | All maps combined: ~1–5 MB. Well under 20 MB. |
| Build time < 10 min | TIGHT BUT ACHIEVABLE | Coverage recording (5–8 min) + graph construction (1–2 min) |
| Runtime < 3 min | COMPLIANT | ~70–400ms per commit, ~2–12s total |

**Overall: COMPLIANT (build time requires careful management)**

---

### Architecture E — Uncertainty-Aware Risk-Stratified Selection

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | Risk classification based on commit features, not patch-specific answers |
| No ML on sample commits | COMPLIANT | Hand-crafted heuristics with threshold calibration |
| No runtime network | COMPLIANT | Risk thresholds are precomputed JSON config |
| Stdlib only at runtime | COMPLIANT | Rule-based classification |
| Deterministic output | COMPLIANT | Same risk factors always produce same classification |
| Repository size < 20 MB | COMPLIANT | Risk thresholds are tiny (< 1 KB) |
| Build time < 10 min | COMPLIANT | Calibration is fast (< 1 min) |
| Runtime < 3 min | COMPLIANT | Classification is < 1ms per commit |

**Overall: FULLY COMPLIANT**

**Important note on threshold calibration:** Calibrating thresholds on the 30 sample commits is permitted as long as the thresholds are general heuristic rules (e.g., "if > 5 files changed, trigger fallback") and not patch-specific lookup tables (e.g., "commit #7 requires tests [1, 5, 10]"). The calibration process finds generalizable thresholds, not memorized answers.

---

### Architecture F — Score-Aware Dynamic Worker Scheduling

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | Mathematical optimization, no patch-specific data |
| No ML on sample commits | COMPLIANT | Deterministic bin-packing algorithm |
| No runtime network | COMPLIANT | Algorithmic only |
| Stdlib only at runtime | COMPLIANT | Sorting and list operations |
| Deterministic output | COMPLIANT | Greedy LPT with fixed tie-breaking is deterministic |
| Repository size < 20 MB | COMPLIANT | No additional artifacts |
| Build time < 10 min | COMPLIANT | No build-time overhead |
| Runtime < 3 min | COMPLIANT | < 1ms per commit |

**Overall: FULLY COMPLIANT**

---

## 3. Combined Architecture D + E + F Compliance

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-failing-test lookup tables | COMPLIANT | All selection based on general codebase analysis |
| No ML models trained on sample commits | COMPLIANT | Hand-crafted heuristics, graph algorithms, deterministic scheduling |
| No runtime network access | COMPLIANT | All external data precomputed at build time |
| Python standard library only at runtime | COMPLIANT | JSON, ast (for parsing if needed), pathlib, re — all stdlib |
| Deterministic output | COMPLIANT | All algorithms are deterministic with fixed tie-breaking |
| Repository size < 20 MB | COMPLIANT | All maps estimated at 1–5 MB total |
| Build time < 10 min | TIGHT BUT ACHIEVABLE | Requires parallel test execution and efficient map generation |
| Runtime < 3 min | COMPLIANT | Estimated 2–12 seconds total for 30 commits |
| 2 CPU / 4 GB RAM at runtime | COMPLIANT | Selector uses < 100 MB and 1 CPU |
| /tmp < 64 MB | COMPLIANT | No temporary file usage required |

**Overall: COMPLIANT with build-time optimization required**

---

## 4. Precomputed Artifact Compliance Audit

### coverage_map.json
- **Contains:** Function-to-test execution mapping from baseline test suite
- **Generated by:** pytest-cov with dynamic contexts during Docker build
- **Depends on:** Baseline codebase and test suite only (permitted)
- **Patch-specific:** NO — general execution relationships
- **Compliance:** PERMITTED

### import_graph.json
- **Contains:** Module import relationships from AST analysis
- **Generated by:** AST parsing of all Python source files
- **Depends on:** Baseline codebase only (permitted)
- **Patch-specific:** NO — general module structure
- **Compliance:** PERMITTED

### name_rts_graph.json
- **Contains:** Bipartite graph of code elements and names with DEFINES/USES edges
- **Generated by:** AST parsing of all Python source files
- **Depends on:** Baseline codebase only (permitted)
- **Patch-specific:** NO — general symbol relationships
- **Compliance:** PERMITTED

### call_graph.json
- **Contains:** Function caller-callee relationships from AST Call nodes
- **Generated by:** AST parsing of all Python source files
- **Depends on:** Baseline codebase only (permitted)
- **Patch-specific:** NO — general call relationships
- **Compliance:** PERMITTED

### fixture_map.json
- **Contains:** Test-to-fixture relationships from conftest.py parsing
- **Generated by:** AST parsing of test configuration files
- **Depends on:** Baseline test suite only (permitted)
- **Patch-specific:** NO — general fixture dependencies
- **Compliance:** PERMITTED

### risk_thresholds.json
- **Contains:** Calibrated risk classification thresholds
- **Generated by:** Analysis of sample commit features and outcomes
- **Depends on:** Sample commit patches (permitted for calibration)
- **Patch-specific:** NO — general heuristic thresholds (e.g., "if > 5 files changed")
- **Compliance:** PERMITTED — general heuristic calibration, not patch-to-test lookup

---

## 5. Prohibited Pattern Checklist

| Prohibited Pattern | Present in D+E+F? | Mitigation |
|---|---|---|
| Patch-to-failing-test lookup table | NO | All selection derived from general codebase analysis |
| ML model trained on sample commits | NO | Hand-crafted heuristics only |
| Random or non-deterministic behavior | NO | All algorithms deterministic with fixed tie-breaking |
| Runtime network access | NO | All data precomputed at build time |
| External dependencies at runtime | NO | Python standard library only |
| Hardcoded sample commit answers | NO | No commit-specific data in code or maps |
| Memorized test failure patterns | NO | Risk thresholds are general rules, not failure memorization |

---

## 6. Safety Audit

### Safety Mechanism 1: Monotonic Union
All layers add tests; no layer removes tests. The selected set can only grow, never shrink, as layers are added.

**Safety guarantee:** If any single layer would have selected a failing test, the union will also select it.

### Safety Mechanism 2: Uncertainty-Aware Fallback
For commits with weak evidence (dynamic features, core module changes), all tests in affected modules or the full suite are selected.

**Safety guarantee:** The fallback ensures that even if all layers miss a dependency, the tests are still selected for high-risk commits.

### Safety Mechanism 3: Core Module Full-Suite Fallback
Changes to parser.py, expressions.py, conftest.py, or fixtures trigger selection of ALL tests.

**Safety guarantee:** Zero risk of missing dependencies in the most critical and widely-used modules.

### Safety Mechanism 4: Deterministic Output
All algorithms produce the same output for the same input. No randomness, no time-dependent behavior.

**Safety guarantee:** Reproducible results across runs and environments.

### Safety Mechanism 5: Validation Before Submission
Output validation checks all 8 competition rules before every submission.

**Safety guarantee:** No submission with invalid output format or rule violations.

---

## 7. Compliance Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Build time exceeds 10 minutes | MEDIUM | Cannot build maps; submission fails | Use function-level coverage; parallel test execution; pre-build locally |
| Repository size exceeds 20 MB | LOW | Submission rejected | All maps estimated at 1–5 MB; monitor during build |
| Runtime exceeds 3 minutes | VERY LOW | Submission rejected | Estimated 2–12 seconds total; profile if concerned |
| Non-deterministic output | VERY LOW | Score inconsistency; potential rejection | All algorithms deterministic; validate with repeated runs |
| Accidental patch-specific lookup | VERY LOW | Rule violation; disqualification | Code review; no hardcoded commit data; all selection from general analysis |
| Call graph or NameRTS includes patch data | VERY LOW | Rule violation | Maps built only from baseline commit; no evaluation commit data |

---

## 8. Compliance Certification

**Architecture D + E + F is certified COMPLIANT with all known RWX Blast Radius competition rules.**

All precomputed artifacts are derived from general codebase analysis. No patch-specific information is stored or used. No machine learning models are trained on sample commit outcomes. All runtime behavior is deterministic and uses only Python standard library.

**Conditions for continued compliance:**
1. Build-time coverage recording must complete within 10 minutes
2. All maps must be generated from the pinned baseline commit only
3. No evaluation commit data may be incorporated into precomputed artifacts
4. Risk threshold calibration must produce general heuristic rules, not patch-specific mappings
5. Output validation must pass before every submission
