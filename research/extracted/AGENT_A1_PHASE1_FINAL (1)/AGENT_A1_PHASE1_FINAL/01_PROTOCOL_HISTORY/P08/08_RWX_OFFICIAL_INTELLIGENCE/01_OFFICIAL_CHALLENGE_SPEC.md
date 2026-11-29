# RWX Blast Radius — Official Challenge Specification

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002, fetched 2026-11-21)
**Secondary Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING, fetched 2026-11-21)

---

## 1. Problem Statement

**Core Task:** Given a batch of code changes (patches) to sqlglot, select which tests to run for each change and distribute them across up to 8 workers.

**Objective:** Minimize total simulated CI seconds while avoiding missed failures.

**Key Insight:** Most changes break at least one test. Some break nothing at all. The correct answer for a harmless change is to run nothing.

**Target Repository:** sqlglot at pinned commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`

---

## 2. What Constitutes a Failing Test

A test fails on a commit when:
1. pytest reports a **failure**
2. pytest reports an **error**
3. pytest reports a **timeout**
4. the test file **cannot be imported**

A test with subtests is one test, and one failing subtest fails it.

**Important nuance:** "A change that only adds a comment is not promised to be harmless." [VERIFIED FACT — SRC-002] This means we cannot assume comment-only changes are safe to skip all tests.

---

## 3. Commit Independence

Every change your program receives is a patch against sqlglot at the pinned commit. **Each one stands alone.** There is no state carried between commits. The order of commits in the output does not matter (lines may come in any order).

---

## 4. Competitive Parameters

| Parameter | Value |
|---|---|
| Prize | $5,000 (winner-take-all) |
| Teams competing | 195 (as of 2026-11-21) |
| Baseline score | 1,614.1 seconds |
| Best practice score | 138.1 seconds (fortnite pirate token) |
| Top 5 spread | 15.6 seconds |
| Submission rate | 1 per hour |
| Scorer version | blast-radius-1 |

---

## 5. Starter Kit Contents (from official description)

The blast-radius-sample.tar.gz contains:
- A working selector (starter implementation)
- 30 sample commits with the tests each one breaks
- A local scorer (score.py)
- SCORING.md (exact scoring rules)

**Note:** The actual archive has not been downloaded or inspected yet. This description is from the official track page. Direct inspection will occur in Phase 2.

---

## 6. What to Hand In

Submit a **public GitHub repository** with:
- A `Dockerfile` at the repository root
- The commit to score specified
- Any language, any libraries, any amount of AI allowed
- Repository at most 20 MB
- No Git submodules or Git LFS (these are not fetched)

---

## 7. Build-Time Precomputation Strategy

The official rules explicitly encourage build-time precomputation:

"Every submission is built from nothing, so a build that runs sqlglot's tests takes minutes each time you submit. A map you make once and commit builds in seconds." [VERIFIED FACT — SRC-002]

This is a critical strategic insight: **precompute coverage maps, import maps, and fixture maps at build time, commit them as plain files, and load them at runtime.** This avoids expensive runtime computation within the 3-minute batch limit.

---

## 8. Tie-Breaking Rules

### Practice Board
Equal scores rank the earlier submission first.

### Final Special Rule
"In the final, a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first, and the rest are ranked the same way, starting from the best of them." [VERIFIED FACT — SRC-002]

This means: if the best final score is 150.0s, any score from 149.0s to 151.0s counts as tied for first place, and the earliest submission among those wins.

**Engineering implication:** Submit early and often. A slightly worse score submitted earlier may win over a slightly better score submitted later, if both are within 1 second.

---

## 9. Commit Correction Policy

"If we find a mislabeled commit before results are published, we correct it for every team." [VERIFIED FACT — SRC-002]

This means the ground truth for which tests fail on which commits is fixed and authoritative. There is no risk of a "wrong" official answer.
