# RWX Blast Radius — Reproducibility and License Audit

**Protocol:** P05 — Research Area J (Compliance)
**Date:** 2026-11-21

---

## 1. Purpose

This document audits the intellectual property and licensing implications of using research implementations in the RWX Blast Radius submission. The Buildathon requires MIT licensing of competition work. We must ensure that any reuse or adaptation of research code respects upstream licenses and attribution requirements.

---

## 2. License Audit Matrix

### 2.1 NameRTS (ZJU-CTAG)

| Attribute | Details |
|---|---|
| Repository | https://github.com/ZJU-CTAG/NameRTS |
| License | Apache License 2.0 |
| Copyright | ZJU-CTAG (Zhejiang University) |
| Attribution | Required — must preserve copyright notices and license text |
| Commercial use | Permitted |
| Modification | Permitted |
| Distribution | Permitted |
| Patent grant | Yes (Apache 2.0 includes explicit patent grant) |

**MIT Compatibility:** Apache 2.0 is compatible with MIT for reuse in MIT-licensed projects, with conditions:
- Must preserve Apache 2.0 license header in reused files
- Must include Apache 2.0 license text in distribution
- Must preserve copyright notices

**RWX Implications:**
- Direct code reuse from NameRTS is PERMITTED but requires Apache 2.0 attribution
- The Buildathon requires MIT licensing, which is compatible with Apache 2.0 components
- However, mixing licenses adds complexity to the submission

**Recommendation:** Understand NameRTS algorithms from the paper and repository, but implement independently. This avoids license mixing and ensures the submission is clean MIT. The algorithms (name-based dependency propagation, bipartite graph reachability) are described in sufficient detail in the paper to enable clean-room implementation.

---

### 2.2 Ekstazi (Gliga)

| Attribute | Details |
|---|---|
| Repository | https://github.com/gliga/ekstazi |
| License | Apache License 2.0 |
| Copyright | Milos Gligoric, University of Illinois |
| Attribution | Required |

**RWX Implications:**
- Ekstazi is Java-specific; no direct code reuse is applicable
- The principle of dynamic file dependency tracking is a general algorithmic idea (not copyrightable)
- Coverage-based test selection is a well-known technique predating Ekstazi

**Recommendation:** No license concern. The principle of "record which files each test uses, then select tests whose dependencies changed" is a general algorithmic idea, not specific to Ekstazi's implementation.

---

### 2.3 PyCG (Salis et al.)

| Attribute | Details |
|---|---|
| Repository | https://github.com/vitsalis/PyCG |
| License | Not explicitly stated in repository; likely MIT or Apache 2.0 (common for research tools) |
| Copyright | Vitalis Salis et al. |

**RWX Implications:**
- PyCG is a reference for call graph construction limitations, not a source of reused code
- The finding that "PyCG detects only 49% of call edges" is a factual research result, not intellectual property

**Recommendation:** No license concern. Using research findings to inform design decisions is standard practice and does not implicate copyright.

---

### 2.4 KG-AST (Yeung, 2026)

| Attribute | Details |
|---|---|
| Source | arXiv preprint 2611.06950 |
| License | arXiv non-exclusive distribution license |
| Code | Not publicly available |

**RWX Implications:**
- No code to reuse; only research findings
- The finding that "simple features are sufficient" is a factual research result

**Recommendation:** No license concern. Citing research findings is standard academic practice.

---

### 2.5 Rothermel & Harrold (1997, 1998)

| Attribute | Details |
|---|---|
| Source | ACM Digital Library |
| License | ACM copyright |
| Code | Not publicly available |

**RWX Implications:**
- Foundational definitions (safety, precision, inclusiveness) are mathematical concepts, not copyrightable expression
- The algorithms described are standard computer science techniques

**Recommendation:** No license concern. Mathematical definitions and algorithmic concepts are not subject to copyright.

---

### 2.6 pytest-impacted, pytest-diff-selector, dgtest

| Tool | Repository | License | RWX Relevance |
|---|---|---|---|
| pytest-impacted | https://github.com/promptromp/pytest-impacted | Unknown | Reference only |
| pytest-diff-selector | https://github.com/fruch/pytest-diff-selector | Unknown | Reference only |
| dgtest | https://github.com/greatexpectationslabs/dgtest | Unknown | Reference only |

**RWX Implications:**
- These are reference implementations for understanding approaches
- No direct code reuse planned
- If any code is reused, license must be verified first

**Recommendation:** Use as reference only. Implement all algorithms independently.

---

## 3. Buildathon MIT Licensing Requirement

The Buildathon rules require that competition submissions be released under the MIT License. This has implications for any third-party code included in the submission.

### 3.1 MIT License Requirements
- Must include MIT license text in repository
- Must preserve copyright notices for any included third-party code
- Permits commercial use, modification, distribution
- Compatible with Apache 2.0 (Apache 2.0 code can be included in MIT projects with attribution)

### 3.2 Clean MIT Submission Strategy

**Recommended approach:** Implement all algorithms independently, using research papers as algorithmic references only. This ensures:
1. No license mixing complications
2. No attribution requirements for upstream research code
3. Clean, auditable codebase
4. Full compliance with Buildathon MIT requirement

**What this means in practice:**
- Read NameRTS paper to understand name-based dependency propagation
- Read Ekstazi paper to understand dynamic dependency tracking principles
- Read PyCG paper to understand call graph limitations
- Implement all code from scratch using Python standard library
- Cite papers in comments and README for intellectual honesty
- No direct copying of research repository code

### 3.3 If Third-Party Code Is Used

If any research implementation code is directly reused:
1. Identify the exact license of the source code
2. Preserve all copyright notices and license headers
3. Include the upstream license text in the repository
4. Document what was reused and from where
5. Ensure compatibility with MIT license
6. Get A1 (Central Orchestrator) approval before including third-party code

**Current assessment:** No third-party code reuse is planned. All algorithms will be independently implemented.

---

## 4. Competition Rule Compliance

### 4.1 Prohibited: Patch-to-Failing-Test Lookup Tables
The RWX rules explicitly prohibit "patch-to-failing-test lookup tables." This means:
- Cannot precompute a mapping from patch content/hash to specific test sets
- Cannot use machine learning models trained on the sample set to predict test selection
- Cannot use any technique that memorizes the relationship between specific patches and failing tests

**Our approach is compliant:**
- Import graph: general static analysis of module dependencies
- Coverage map: general dynamic analysis of code execution
- NameRTS graph: general static analysis of name dependencies
- Call graph: general static analysis of function calls
- All maps are built from the pinned commit and apply to ANY patch, not specific patches

### 4.2 Permitted: General Static Analysis Maps
The rules explicitly encourage "maps you make once and commit." Our precomputed artifacts are:
- Import graph: general dependency structure of the codebase
- Coverage map: general execution relationships between code and tests
- NameRTS graph: general name-based dependency structure
- Call graph: general call relationships
- All are general-purpose analysis results, not patch-specific

### 4.3 Compliance Checklist

| Rule | Our Approach | Status |
|---|---|---|
| No patch-to-test lookup tables | Maps are general analysis, not patch-specific | COMPLIANT |
| No memorization of sample set | No ML models trained on sample commits | COMPLIANT |
| No network access at runtime | Selector uses only local JSON maps | COMPLIANT |
| MIT license | Will be included in repository | COMPLIANT |
| Repository <= 20 MB | Estimated 3–12 MB with all maps | COMPLIANT |
| No AI at runtime | Selector is deterministic Python | COMPLIANT |

---

## 5. Intellectual Property Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Unintentional code similarity to research implementations | LOW | MEDIUM | Independent implementation; document algorithm sources |
| License incompatibility if third-party code is added | LOW | HIGH | No third-party code reuse planned; verify if changed |
| Competition rule violation (lookup tables) | VERY LOW | CRITICAL | Maps are general analysis; no patch-specific memorization |
| Missing attribution for algorithmic ideas | VERY LOW | LOW | Cite all research papers in README and code comments |

**Overall IP risk: LOW.** The planned approach of independent implementation with research-informed algorithms is clean from an intellectual property perspective.
