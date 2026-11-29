# RWX Blast Radius — Dynamic Dependency Analysis Research

**Protocol:** P05 — Research Area C
**Date:** 2026-11-21

---

## 1. Ekstazi: Dynamic File Dependencies (Java)

**Paper:** "Practical Regression Test Selection with Dynamic File Dependencies" (Gligoric, Eloussi, Marinov, ISSTA 2015) <source-chip title="ACM Digital Library" url="https://dl.acm.org/doi/10.1145/2771783.2771784" />
**Repository:** https://github.com/gliga/ekstazi (Apache 2.0)

### Core Principle
Ekstazi tracks dynamic file dependencies for each test entity (test method or test class). For each test, it records:
- The names and checksums of all files the test uses during execution
- Both executable code files (.class files in Java) and external resources (config files)

### Three-Phase RTS Process
1. **Analysis (A) Phase:** For each test, check if any of its dependent files changed (by comparing checksums). If none changed, the test is not selected.
2. **Execution (E) Phase:** Run the selected tests.
3. **Collection (C) Phase:** Collect dependencies from the current revision for the next revision's analysis.

### Key Properties
- **Safety:** Safe for any code or file system change. The safety follows from the proven safety of class-dependency-based RTS and partial builds based on file dependencies.
- **No VCS integration required:** Unlike most prior RTS techniques, Ekstazi does not explicitly compare old and new revisions. It only checks if dependent files changed.
- **Lightweight:** The analysis phase is simple and fast (checksum comparison only).
- **Incremental:** Dependencies are collected during test execution and cached for future runs.

### Evaluation Results
- 615 revisions of 32 Java projects (7,389 to 920,208 LOC)
- 32% average end-to-end time reduction
- 54% for longer-running test suites
- 47% average reduction when collection phase is performed offline

---

## 2. Ekstazi Principles Transferable to Python/RWX

### Principle 1: Dynamic Dependency Tracking
**Transfer:** Coverage-based test selection is the Python equivalent of Ekstazi's file dependency tracking. Instead of tracking file checksums, we track which source lines each test executed during a baseline run.

**RWX Application:**
- Build-time: Run full test suite with per-test coverage recording
- Store: line-to-test mapping (which tests executed each source line)
- Runtime: For changed lines (from patch), look up which tests executed those lines
- This is exactly Ekstazi's principle applied at line granularity instead of file granularity

### Principle 2: Checksum-Based Change Detection
**Transfer:** In RWX, we don't need checksums — the patch explicitly tells us what changed. However, the principle of "only re-run tests whose dependencies changed" is the same.

**RWX Application:**
- Parse patch to identify changed files and changed line ranges
- Look up coverage map for changed lines
- Select tests that executed any changed line

### Principle 3: No VCS Integration Required
**Transfer:** RWX doesn't need VCS integration either. The patch is provided as input. This simplifies the analysis compared to multi-revision RTS.

### Principle 4: Safety from Dependency Completeness
**Transfer:** Ekstazi's safety comes from tracking ALL files a test uses. For Python, coverage.py with dynamic contexts can track ALL source lines a test executes. If a test executed a changed line, it could be affected.

**Limitation:** Coverage only captures executed code. If a change introduces a new code path that the test would execute on the new version but didn't on the baseline, coverage-based selection might miss it. This is a known limitation of all dynamic RTS techniques.

---

## 3. Python-Specific Dynamic Analysis Tools

### DynaPyt (Eghbali & Pradel, ESEC/FSE 2022)
**Paper:** "DynaPyt: A Dynamic Analysis Framework for Python" <source-chip title="ACM Digital Library" url="https://doi.org/10.1145/3540250.3549126" />
**Repository:** https://github.com/sola-st/DynaPyt (MIT License)

**Relevance:** DynaPyt is a general-purpose dynamic analysis framework for Python. It provides hooks for various runtime events and allows implementing custom dynamic analyses. While powerful, it is heavyweight (1.2x–16x overhead) and not directly applicable to RWX's build-time-only constraint.

**RWX Application:** None direct. The framework is too heavy for build-time use within the 10-minute limit. However, its existence validates that Python dynamic analysis is feasible and that runtime tracing can capture dependencies that static analysis misses.

---

## 4. Coverage-Based RTS for Python

### pytest-cov with Dynamic Contexts
coverage.py 5.0+ supports "dynamic contexts" which allow recording which test executed each line. This is the standard approach for coverage-based test selection in Python.

**Build-time process:**
1. Install pytest-cov
2. Run: `pytest --cov=sqlglot --cov-context=test --cov-branch`
3. coverage.py records each line with the test context that executed it
4. Process the SQLite database to build a line-to-tests mapping

**Runtime process:**
1. Parse patch to get changed files and line numbers
2. For each changed line, look up tests in coverage map
3. Union all tests for all changed lines

**Safety consideration:** Coverage-based selection is safe for all code that was executed in the baseline. It may miss tests affected by changes to code paths not exercised in the baseline (e.g., new branches, error handling paths not triggered). This is a fundamental limitation of all dynamic techniques.

---

## 5. RWX-Specific Dynamic Analysis Strategy

### What We Can Do
1. **Coverage map from full test suite execution:** Run all tests on the pinned commit, record per-test line coverage. This is permitted and encouraged by the rules.
2. **Function call tracing:** Use sys.settrace or coverage.py to record which functions each test calls. This provides NameRTS-style critical function information.
3. **Import tracing:** Record which modules each test imports (though import graph provides this statically).

### What We Cannot Do
1. **Multi-revision dependency tracking:** RWX has only one pinned commit. We cannot track how dependencies evolve across revisions.
2. **Runtime dependency collection during scoring:** The scoring environment has no network and limited time. We cannot collect new dependencies at runtime.
3. **Dynamic analysis of unseen commits:** We only have the 30 sample commits for validation, not for building dependency maps.

### Hybrid Strategy
The optimal approach for RWX combines:
- **Dynamic:** Coverage map (most precise for executed code)
- **Static:** Import graph (catches module-level dependencies even for code not exercised in baseline)
- **Static:** Name-based propagation (catches symbol-level dependencies that coverage might miss)
- **Static:** Call graph (supplementary precision for function-level reachability)

This hybrid approach mitigates the limitations of each individual technique.
