# RWX Blast Radius — Final Evaluation Analysis

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. Final Evaluation Process

### Step 1: Submission Cutoff
"At the cutoff, your chosen commit (your best, unless you pick another) is scored on unseen commits." [VERIFIED FACT — SRC-002]

**Key points:**
- The commit to score can be explicitly chosen or defaults to the best-scoring one
- The cutoff is Sun 11:00 AM EST (Nov 22, 2026)
- The chosen commit is locked at cutoff

### Step 2: Unseen Commit Scoring
"At the cutoff, your chosen commit is scored on unseen commits, including kinds of change not in practice." [VERIFIED FACT — SRC-002]

**Critical insight:** The final evaluation includes commit types that were NOT in the practice/sample set.

**Implications:**
1. Overfitting to the 30 sample commit patterns is dangerous
2. The selector must generalize to unseen types of changes
3. Static analysis approaches that work for the sample set may fail for unseen commit types
4. Coverage maps built from the pinned commit are still valid (the codebase hasn't changed)
5. Risk stratification models trained only on the 30 samples may not generalize

### Step 3: Additional Reruns for Top Entries
"At least the top 5 entries are then scored again on those same commits, 5 runs each instead of 3, one at a time on one idle machine; that middle total replaces their first score." [VERIFIED FACT — SRC-002]

**Key points:**
- Top entries get MORE runs (5 instead of 3)
- Runs are on an IDLE machine (no resource contention)
- The middle total of the 5 runs replaces the first score
- This reduces variance from machine noise

**Implications:**
1. Top entries are evaluated more rigorously
2. Machine variability is minimized for top entries
3. A score that benefits from lucky machine conditions in the first run will be corrected
4. Consistent performance matters more than one lucky run

---

## 2. Final Dataset Characteristics

### Commit Count
"about 1.5x as many commits" as the practice batch. [VERIFIED FACT — SRC-002]

If the practice batch has ~30 commits (sample set), the final has approximately **45 commits**.

**Implication:** The selector must handle ~50% more commits in the same (or longer) time budget. Per-commit decision time can be slightly longer in the final (4.5 min vs 3 min for 1.5x commits = same per-commit budget).

### Unseen Commit Types
"including kinds of change not in practice" [VERIFIED FACT — SRC-002]

**What this might mean:**
- Changes to files not represented in the sample set
- Different types of edits (e.g., refactoring, API changes, new feature additions)
- Changes that affect different parts of the codebase
- Edge cases in the patch format

**Risk assessment:**
- Import graph approach: LOW risk — works for any file change
- Call graph approach: LOW risk — works for any function change
- Coverage map approach: LOW risk — works for any line change
- Risk stratification: MEDIUM risk — if trained only on sample patterns, may misclassify unseen types

---

## 3. Generalization Analysis

### Approach 1: Import Graph Only
**Generalization:** HIGH. The import graph is a property of the codebase, not of any specific patch. It works for any file change.
**Risk:** MEDIUM. May miss tests that depend on changed code through dynamic means (runtime imports, fixtures, conftest).

### Approach 2: Coverage Map Only
**Generalization:** HIGH. The coverage map records which tests execute which lines. It works for any line change.
**Risk:** LOW for line-level changes. May miss tests affected by structural changes (new files, renamed modules) not captured by line-level analysis.

### Approach 3: Call Graph Only
**Generalization:** HIGH. The call graph is a property of the codebase. It works for any function-level change.
**Risk:** MEDIUM. Building accurate call graphs for dynamic Python is challenging. May miss indirect calls, decorators, and dynamic dispatch.

### Approach 4: Risk Stratification Model
**Generalization:** DEPENDS. If trained on the 30 sample commits, HIGH risk of overfitting.
**Mitigation:** Train on external data (e.g., the 12 projects from the KG-AST paper) or use hand-crafted features rather than learned models.
**Safer approach:** Use simple heuristics (lines changed, files touched, entropy) rather than machine learning models trained on the sample set.

### Approach 5: Multi-Layer Fusion
**Generalization:** HIGH. Combining import graph, coverage map, and call graph provides redundancy. If one layer misses a test, another may catch it.
**Risk:** LOW. This is the most robust approach for unseen commit types.

---

## 4. Overfitting Risks

### High-Risk Overfitting Patterns
1. **Patch hash memorization:** Building a lookup table from patch characteristics to test selection. PROHIBITED and would fail on unseen commits.
2. **Sample-specific thresholds:** Tuning selection thresholds (e.g., "if parser.py changes, always run tests X, Y, Z") based only on the 30 samples. May fail on unseen commit types.
3. **Commit kind classification:** Training a classifier on the 30 samples to predict "code" vs "comment" vs "refactor" and selecting tests based on the predicted kind. May misclassify unseen kinds.

### Low-Risk Generalization Patterns
1. **Static analysis maps:** Import graph, coverage map, call graph — these are properties of the codebase and work for any patch.
2. **Conservative over-selection:** Selecting more tests for commits with higher risk features (many files changed, core modules touched). This is a general heuristic.
3. **Worker scheduling optimization:** Bin-packing tests to minimize max worker time. This is a general optimization problem.

---

## 5. Tie-Breaking in the Final

"In the final, a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first, and the rest are ranked the same way, starting from the best of them." [VERIFIED FACT — SRC-002]

**Interpretation:**
- If best score = 150.0s, scores from 149.0s to 151.0s are tied for first
- Among tied entries, the earliest submission wins
- The next group starts from the best of the remaining entries

**Implication:** Submit early. A score of 150.5 submitted on Saturday beats a score of 150.1 submitted on Sunday, if the best score is 149.5 (both are within 1 second of best).

**Strategic recommendation:**
1. Submit a conservative but working solution early
2. Iterate to improve the score
3. The earliest good submission has tie-breaking advantage

---

## 6. Commit Correction Policy

"If we find a mislabeled commit before results are published, we correct it for every team." [VERIFIED FACT — SRC-002]

**Implication:** The ground truth is authoritative and may be updated. There is no risk of losing due to an organizer error in labeling. However, this also means a commit we thought was harmless (and selected no tests for) might be relabeled as having failing tests, causing a miss.

**Mitigation:** Conservative selection is safer. A commit that "only adds a comment" might still be relabeled as breaking a test.

---

## 7. Engineering Recommendations for Final Generalization

1. **Build all three static analysis maps** (import, coverage, call graph) for redundancy
2. **Avoid ML models trained only on the 30 samples** — use hand-crafted heuristics or external training data
3. **Be conservative on high-risk commits** — over-selecting is better than missing
4. **Test the selector on synthetic patches** that mimic unseen commit types (e.g., changes to files not in the sample set)
5. **Submit early and often** to secure tie-breaking advantage
6. **Ensure output validation is 100% correct** — a single invalid run rejects the entire submission
