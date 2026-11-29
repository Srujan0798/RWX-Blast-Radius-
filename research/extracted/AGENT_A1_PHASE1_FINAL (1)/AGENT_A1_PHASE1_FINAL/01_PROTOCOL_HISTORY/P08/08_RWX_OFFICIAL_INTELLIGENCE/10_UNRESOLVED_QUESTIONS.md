# RWX Blast Radius — Unresolved Questions

**Evidence Type:** [UNRESOLVED]
**Date:** 2026-11-21

---

## Critical Unresolved Questions

### Q1: What "kinds of change not in practice" appear in the final?
**Official Text:** "At the cutoff, your chosen commit is scored on unseen commits, including kinds of change not in practice." [SRC-002]
**Why it matters:** Static analysis blind spots may be more severe for unseen commit types. If the final includes changes to parts of sqlglot not represented in the sample set, our coverage map and import graph may be less effective.
**Impact:** HIGH
**Possible kinds:** New dialect additions, expression type changes, optimizer rule changes, transpiler changes, lineage analysis changes, builder pattern changes.
**Mitigation:** Build the most general static analysis possible. Ensure coverage map covers all source files. Use multiple analysis layers (import + call + coverage) for redundancy.

### Q2: What does "top entries are read" mean exactly?
**Official Text:** "Top entries are read." [SRC-002, Rules section]
**Why it matters:** If organizers manually review code, they may check for prohibited lookup tables. Our architecture must be obviously compliant.
**Impact:** MEDIUM
**Possible meanings:**
(a) Manual code review for rule compliance
(b) Automated static analysis of submitted code
(c) Both
**Mitigation:** Include reproducible build scripts for all maps. Document the general-purpose nature of the approach in README. Avoid any data structure that could be interpreted as patch-specific memorization.

### Q3: Does CPU time measurement include child processes?
**Official Text:** "CPU time is what every process in your container used, user and system together, from start to exit, in microseconds." [SRC-002-SCORING]
**Why it matters:** If running pytest as a subprocess during decision-making is charged, dynamic analysis at runtime becomes expensive. If only the main process is charged, subprocesses might be "free" (though wall-clock time still matters).
**Impact:** MEDIUM
**Interpretation:** "every process in your container" strongly suggests ALL processes including subprocesses are charged. This makes runtime pytest invocation very expensive.
**Mitigation:** Avoid subprocess calls during decision-making. Precompute everything at build time.

### Q4: What is the exact test count and runtime distribution?
**Why it matters:** Worker scheduling optimization depends on the test runtime distribution. Knowing the mean, median, max, and variance helps design the bin-packing algorithm.
**Impact:** MEDIUM
**Resolution:** Will be available once blast-radius-sample.tar.gz is downloaded and tests.json is inspected. This is a Phase 2 task.

### Q5: What is the distribution of commit kinds in the sample set?
**Why it matters:** The sample answers include a "kind" field (e.g., "code", "comment"). Understanding the distribution helps validate risk stratification assumptions.
**Impact:** LOW
**Resolution:** Will be available once starter kit is downloaded. Phase 2 task.

### Q6: How many tests typically fail per commit?
**Why it matters:** If most commits fail only 1-2 tests, precise selection is more valuable. If many commits fail 10+ tests, broader selection is safer.
**Impact:** MEDIUM
**Resolution:** Will be available from sample answers. Phase 2 task.

### Q7: Do failing tests cluster in specific modules?
**Why it matters:** If failures cluster (e.g., parser changes always break parser tests), the import graph approach is highly effective. If failures are distributed across many modules, coverage map is more important.
**Impact:** MEDIUM
**Resolution:** Will be available from sample answers. Phase 2 task.

### Q8: What is the exact composition of the baseline 1614.1s?
**Why it matters:** Understanding how the baseline distributes tests across 3 workers helps calibrate our own worker scheduling.
**Impact:** LOW
**Resolution:** The starter kit's selector implementation will show this. Phase 2 task.

### Q9: Are there any pytest plugins or conftest fixtures that cause tests to fail indirectly?
**Why it matters:** If a change to conftest.py or a shared fixture causes many tests to fail, our fixture map must capture these dependencies.
**Impact:** MEDIUM
**Resolution:** Requires inspection of sqlglot test structure. Phase 2 task.

### Q10: What is the practical limit of map file sizes within the 20 MB repo limit?
**Why it matters:** Coverage maps for a large codebase can be large. We need to know if the full line-level coverage map fits in 20 MB.
**Impact:** MEDIUM
**Resolution:** Will be determined when maps are generated. If too large, compression or more efficient representations may be needed.

---

## Questions for Phase 2 Resolution

| ID | Question | Phase 2 Action | Priority |
|---|---|---|---|
| Q4 | Test count and runtime distribution | Inspect tests.json | HIGH |
| Q6 | Tests failing per commit | Analyze sample answers | HIGH |
| Q7 | Failure module clustering | Analyze sample answers | MEDIUM |
| Q5 | Commit kind distribution | Analyze sample answers | LOW |
| Q8 | Baseline composition | Inspect starter selector | LOW |
| Q9 | conftest/fixture dependencies | Inspect sqlglot test structure | MEDIUM |
| Q10 | Map file size limits | Generate and measure maps | MEDIUM |
