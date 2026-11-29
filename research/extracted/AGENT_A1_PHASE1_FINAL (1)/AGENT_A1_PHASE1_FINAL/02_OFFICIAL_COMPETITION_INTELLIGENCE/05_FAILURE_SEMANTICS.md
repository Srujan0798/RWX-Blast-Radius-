# RWX Blast Radius — Failure Semantics

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002, fetched 2026-11-21) and https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. What Is a Failing Test?

A test fails on a commit when ANY of the following occurs:

1. **pytest reports a failure** — An assertion failed or an explicit pytest.fail() was called
2. **pytest reports an error** — An exception was raised during test setup, execution, or teardown
3. **pytest reports a timeout** — The test exceeded its time limit
4. **the test file cannot be imported** — ImportError, ModuleNotFoundError, or syntax error prevents the test module from loading

**Evidence:** "A test fails on a commit when pytest reports a failure, an error, or a timeout for it, or when its file cannot be imported." [VERIFIED FACT — SRC-002]

---

## 2. Subtests

"A test with subtests is one test, and one failing subtest fails it." [VERIFIED FACT — SRC-002]

**Implication:** Even if a test contains multiple subtest iterations, it is treated as a single test entity for scoring purposes. If any subtest fails, the entire test is considered failing.

**Implication for test selection:** We select at the test level (by test number), not the subtest level. The `tests.json` entries correspond to whole tests, not subtests.

---

## 3. What Is a Miss?

A commit has a **miss** when:
- At least one failing test for that commit
- Is NOT assigned to any worker for that commit

**Mathematical definition:**
```
M_k = 1 if (F_k != empty AND F_k is not subset of union(W_k)) else 0
```

Where:
- `F_k` = set of failing test numbers for commit `k`
- `W_k` = set of all test numbers assigned to any worker for commit `k`
- `M_k` = 1 if miss, 0 if no miss

**Cost of a miss:** 300 seconds (300,000,000 ms) added to the total score.

**Critical insight:** A single missed failing test causes the full 300-second penalty. Missing 2 failing tests on the same commit still costs 300 seconds (not 600). Missing 1 failing test on each of 2 commits costs 600 seconds.

---

## 4. Safe Zero-Test Decision vs Unsafe Omission

### Safe Zero-Test Decision
A commit with **no failing tests** can safely have `workers: []`.
Cost = 0 (no miss penalty, no worker cost).

### Unsafe Omission
A commit with **at least one failing test** that has `workers: []`.
Cost = 300 seconds (miss penalty only).

### The Core Challenge
We do not know which commits have failing tests. We must estimate the probability of failure and decide whether to select tests or risk a miss.

---

## 5. Changes Without Failures

"Some [changes] break nothing at all, and the right answer for those is to run nothing." [VERIFIED FACT — SRC-002]

**Implication:** There exist commits in the dataset that have zero failing tests. For these, the optimal strategy is to output `{"commit": "...", "workers": []}`.

**Implication for risk stratification:** Identifying "harmless" commits is valuable. If we can predict with high confidence that a commit has no failing tests, we save all test runtime for that commit.

---

## 6. Comment-Only Changes

"A change that only adds a comment is not promised to be harmless." [VERIFIED FACT — SRC-002]

**Ambiguity:** This statement is carefully worded. It does not say comment-only changes ARE harmful. It says they are not PROMISED to be harmless.

**Implication:** The organizers reserve the right to include comment-only changes that DO break tests (e.g., by changing line numbers in error messages, or by affecting doctest output). We cannot build a rule that says "comment-only changes always have no failing tests."

**Risk assessment:** Comment-only changes are PROBABLY mostly harmless, but we cannot rely on this. A conservative approach would still select some tests for comment-only changes.

---

## 7. Multiple Failing Tests in One File

The scoring system tracks individual test numbers, not test files. A single test file may contain multiple test functions, each with its own number. A commit may cause multiple tests within the same file to fail.

**Implication for selection:** We select by test number, not by file. A file-level selection strategy would over-select (run all tests in a file even if only one fails) but would never miss.

---

## 8. Changes That Affect Several Tests

Some commits may cause many tests to fail (e.g., a change to core parser logic that affects all dialect tests). Others may cause only one test to fail (e.g., a change to a specific expression type).

**Implication for risk stratification:** Commits that touch core/shared code are higher risk (more tests may fail, but also more tests are likely to be reached by static analysis). Commits that touch isolated code are lower risk (fewer tests may fail, and static analysis may more precisely identify them).

---

## 9. Import Failures

"When its file cannot be imported" counts as a failure. [VERIFIED FACT — SRC-002]

**Implication:** A commit that introduces a syntax error or breaks an import chain will cause import failures for all test files that import the broken module. This means:
- One broken module can cause many test files to fail at import time
- These failures happen before any test code runs
- Static analysis (import graph) is highly effective at predicting these failures

**Strategic insight:** Import graph reachability is especially valuable for catching import failures, which are deterministic and easy to predict.

---

## 10. The Miss Penalty Dominates

With a 300-second miss penalty:
- Missing 1 test across 30 commits = 300s total (if distributed) or up to 9,000s (if 1 miss per commit)
- Running all tests for all commits = ~1,614s (baseline)
- Best score = 138.1s

**Mathematical insight:** If our selector runs 200s of tests but misses 1 commit, total = 200 + 300 = 500s. If it runs 400s of tests with 0 misses, total = 400s. The miss penalty is so large that over-selection is almost always better than under-selection.

**Strategic principle:** Prioritize zero misses above all else. A selector that scores 300s with 0 misses beats a selector that scores 150s with 1 miss.
