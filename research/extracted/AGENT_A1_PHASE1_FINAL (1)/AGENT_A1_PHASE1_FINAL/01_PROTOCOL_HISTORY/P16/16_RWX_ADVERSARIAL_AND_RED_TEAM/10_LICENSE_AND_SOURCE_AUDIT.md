# License and Source Audit

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — COMPLIANCE AND LEGAL RISK

---

## 1. Purpose

Audit all proposed third-party dependencies, research algorithm sources, and code reuse for license compatibility with the MIT license requirement of the RWX competition.

---

## 2. Third-Party Dependencies

### Build-Time Dependencies (Not included in submission)

| Package | Version | License | Usage | Redistributable? |
|---|---|---|---|---|
| pytest | latest | MIT | Test execution during build | Yes (not included) |
| pytest-cov | latest | MIT | Coverage recording during build | Yes (not included) |
| pytest-xdist | latest | MIT | Parallel test execution during build | Yes (not included) |
| coverage.py | latest | Apache 2.0 | Coverage data collection | Yes (not included) |

**All build-time dependencies are permissively licensed (MIT or Apache 2.0).** They are installed during Docker build but not included in the submitted repository. No license conflict.

### Runtime Dependencies

| Package | License | Usage | Included? |
|---|---|---|---|
| Python standard library | PSF License | All runtime functionality | System-provided |

**The Python standard library is under the PSF License, which is compatible with MIT.** No additional runtime dependencies are used.

---

## 3. Research Algorithm Sources

### NameRTS (Wang et al. 2026)
**Source:** arXiv:2605.25356
**License:** Research paper (no code used)
**Usage:** Algorithmic principles adapted for the RWX selector
**Risk:** The paper describes a technique. We reimplement the core idea (bipartite name graph, propagation) from the description. No code is copied.
**Status:** COMPLIANT. Algorithmic ideas are not copyrightable. Reimplementation from description is permitted.

### Ekstazi (Gligoric et al. ISSTA 2015)
**Source:** Research paper and GitHub repository
**License:** EPL 1.0 (repository)
**Usage:** Principles of coverage-based test selection
**Risk:** We use the general principle (run tests that executed changed code), not the specific implementation.
**Status:** COMPLIANT. General principles are not copyrightable.

### PyCG (Salis et al. 2021)
**Source:** GitHub repository
**License:** Apache 2.0
**Usage:** Call graph construction principles for Python
**Risk:** We build our own call graph from AST, not using PyCG code. The 49% edge detection statistic is cited from the paper.
**Status:** COMPLIANT. Statistics and principles are freely usable.

### LPT Scheduling (Graham 1969)
**Source:** Published mathematical result
**License:** Public domain (mathematical algorithm)
**Usage:** Greedy bin-packing for worker scheduling
**Status:** COMPLIANT. Mathematical algorithms are not copyrightable.

### KG-AST (Yeung 2026)
**Source:** arXiv:2605.25356 (same as NameRTS)
**Usage:** AST-based test selection principles
**Status:** COMPLIANT.

---

## 4. Code Reuse Risk Assessment

### Risk 1: AST Parsing Code
**Issue:** AST parsing for import extraction, name extraction, and call graph construction is a common pattern. Similar code exists in many open-source tools.
**Assessment:** Our implementation will be written from scratch using Python's ast module. No code is copied from existing tools.
**Status:** NO RISK

### Risk 2: Patch Parsing Code
**Issue:** Unified diff parsing is a well-understood problem. Many implementations exist.
**Assessment:** Our implementation will be written from scratch using Python's re module or simple string parsing. No code is copied.
**Status:** NO RISK

### Risk 3: LPT Scheduling Implementation
**Issue:** Bin-packing algorithms are widely implemented.
**Assessment:** Our implementation is a straightforward greedy algorithm. ~30 lines of code. No copying needed.
**Status:** NO RISK

### Risk 4: JSON Handling
**Issue:** JSON serialization and deserialization is standard library functionality.
**Assessment:** Uses Python's json module exclusively.
**Status:** NO RISK

---

## 5. MIT License Requirement

The competition requires the submitted repository to be released under the MIT license.

**Required actions:**
1. Include a LICENSE file with MIT license text
2. Ensure all code in the repository is original or properly licensed
3. The repository will be public after submission

**Status:** All code will be original. All principles are from public research. No third-party code is included. MIT license is fully compatible.

---

## 6. License Audit Verdict

**OVERALL STATUS: FULLY COMPLIANT**

- No proprietary dependencies
- No GPL-licensed code
- No copied third-party source code
- All research principles are from public publications
- All algorithms are reimplemented from descriptions
- MIT license is compatible with all used components
- No legal risks identified

**Required action before submission:** Add LICENSE file with MIT license text.
