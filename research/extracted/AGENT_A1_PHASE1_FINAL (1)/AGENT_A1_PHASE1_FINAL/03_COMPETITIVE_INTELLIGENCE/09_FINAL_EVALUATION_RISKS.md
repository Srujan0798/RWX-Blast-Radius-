# RWX Blast Radius — Final Evaluation Risks

**Evidence Type:** [INFERRED] from [VERIFIED] official rules
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002)
**Date:** 2026-11-21

---

## 1. Final Evaluation Structure

### Official Rules (Recap)
- "At the cutoff, your chosen commit (your best, unless you pick another) is scored on unseen commits, including kinds of change not in practice."
- "At least the top 5 entries are then scored again on those same commits, 5 runs each instead of 3, one at a time on one idle machine; that middle total replaces their first score."
- "In the final, a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first."

### Key Differences from Practice

| Aspect | Practice | Final |
|---|---|---|
| Commit types | Sample set patterns | Unseen types |
| Commit count | ~30 | ~45 (1.5x) |
| Runtime cap | 3 minutes | 4.5 minutes |
| Runs per submission | 3 | 3 (initial), then 5 for top 5 |
| Machine conditions | Shared fleet | Idle machine for top 5 |
| Score used | Middle of 3 | Middle of 5 (for top 5) |
| Tie-breaking | Earlier submission | Within 1s = tie, earlier wins |

---

## 2. Risk 1: Unseen Commit Types Break Static Analysis

### Description
The final includes "kinds of change not in practice." Our static analysis maps (coverage, import graph, call graph) are built from the pinned commit and are general by design. However, if unseen commits introduce new patterns that our analysis doesn't capture, we may miss tests.

### Examples of Unseen Commit Types
- Changes to files not represented in the sample set
- New module additions or renames
- Changes that affect test infrastructure (conftest.py, fixtures)
- Changes to dynamically imported modules
- Changes that break tests through side effects not captured by line-level coverage

### Impact Assessment
- **If import graph misses:** Tests that import changed modules through dynamic means (runtime imports, plugin systems)
- **If coverage map misses:** Tests affected by changed code that doesn't execute the changed lines directly but is affected by side effects
- **If call graph misses:** Tests that call changed functions through decorators, dynamic dispatch, or indirect invocation

### Mitigation Strategies
1. **Multi-layer fusion:** Union of import + coverage + call graph provides redundancy
2. **Conservative over-selection for novel patterns:** When a commit touches files not well-covered by sample analysis, select more tests
3. **Coverage of all source files:** Ensure build-time coverage recording includes all modules, not just those touched in samples
4. **Fixture and conftest analysis:** Map fixture dependencies explicitly; changes to fixtures/conftest affect all dependent tests

### Confidence in Mitigation
**MEDIUM-HIGH** — Multi-layer fusion with conservative risk stratification should handle most unseen patterns, but edge cases remain.

---

## 3. Risk 2: Overfitting to Sample Commit Patterns

### Description
If we tune our risk stratification, thresholds, or selection logic based on the 30 sample commits, we may overfit to those specific patterns. Unseen commit types in the final may violate these assumptions.

### Examples of Overfitting
- "Commits that change parser.py usually break tests [X, Y, Z]" — tuned on sample set, may not generalize
- Risk thresholds calibrated to minimize misses on the 30 samples — may be too aggressive or too conservative for unseen types
- Worker scheduling optimized for sample test runtime distribution — may be suboptimal for final test mix

### Impact Assessment
**HIGH** — Overfitting is a well-known risk in machine learning and optimization. The sample set is small (30 commits) and may not represent the full distribution of commit types.

### Mitigation Strategies
1. **Avoid sample-specific tuning:** Do not calibrate thresholds based solely on the 30 sample commits
2. **Use general heuristics:** Risk stratification should use general features (lines changed, core module indicator) not sample-specific patterns
3. **Cross-validation on external data:** If using ML, train on other projects (e.g., KG-AST paper's 12 projects), not on the sample set
4. **Conservative defaults:** When in doubt, over-select rather than under-select

### Confidence in Mitigation
**MEDIUM** — Avoiding sample-specific tuning is straightforward, but the temptation to optimize for the sample set is strong.

---

## 4. Risk 3: Top 5 Rescoring Corrects Lucky Runs

### Description
The top 5 entries are rescored 5 times on an idle machine. If a team's practice score benefited from:
- Favorable machine conditions (less CPU contention)
- Lucky low CPU time
- Random variation in test execution order

Then the rescore on an idle machine will correct these advantages.

### Impact Assessment
**MEDIUM** — A team that reached the top 5 through a lucky run may drop after rescoring. A team with consistent performance will maintain or improve their position.

### Mitigation Strategies
1. **Consistent performance over lucky peaks:** Optimize for low variance, not just low mean score
2. **Profile CPU usage:** Ensure CPU time is consistently low, not just low on average
3. **Test on local machine with fixed resources:** Use Docker resource limits locally to simulate competition conditions

### Confidence in Mitigation
**HIGH** — This is entirely within our control.

---

## 5. Risk 4: Tie-Breaking Disadvantage from Late Submission

### Description
If our best score is within 1 second of the true best in the final, the earlier submission wins. If we submit our best solution late in the competition, we may lose tie-breaks.

### Impact Assessment
**MEDIUM** — The top 5 gap is 15.4s, so a 1-second tie is unlikely unless scores converge further. However, as the competition progresses, the gap may narrow.

### Mitigation Strategies
1. **Submit early and often:** Every valid submission secures tie-breaking position
2. **Never let a working solution sit unsubmitted:** Even if not perfect, a valid submission with a reasonable score establishes early position
3. **Final submission selection:** Pick the best commit before cutoff; if we don't pick, the best-scoring one is used automatically

### Confidence in Mitigation
**HIGH** — This is entirely within our control.

---

## 6. Risk 5: Build Failure on Final Rebuild

### Description
"The final rebuilds every image after the cutoff." If our Dockerfile has dependencies that are not properly pinned, or if external resources become unavailable, the final rebuild may fail.

### Impact Assessment
**CRITICAL** — Build failure = no final score, regardless of practice performance.

### Mitigation Strategies
1. **Pin ALL dependencies:** Every package version, every GitHub release tag, every URL
2. **No external downloads from team-controlled addresses:** Only use public registries with fixed versions
3. **Test rebuild from scratch:** Before every submission, verify the Dockerfile builds cleanly in a fresh environment
4. **Include all maps in the repository:** Do not generate maps at build time if they depend on external resources

### Confidence in Mitigation
**HIGH** — This is entirely within our control.

---

## 7. Risk 6: Repository Becomes Private or Inaccessible

### Description
"Keep your repository public, with every commit you submitted still in it, until results are published. An entry we cannot fetch or restore for the final scores nothing."

### Impact Assessment
**CRITICAL** — If the repository becomes private, is deleted, or commits are removed, the submission scores nothing.

### Mitigation Strategies
1. **Never make the repository private**
2. **Never force-push or delete submitted commits**
3. **Verify repository accessibility:** Check that the submitted commit is visible on GitHub without authentication

### Confidence in Mitigation
**HIGH** — This is entirely within our control.

---

## 8. Risk 7: Mislabeled Commit Correction

### Description
"If we find a mislabeled commit before results are published, we correct it for every team."

### Impact Assessment
**LOW** — This is a fairness measure, not a risk. All teams are corrected equally.

### Potential Concern
If we optimized for a commit that was later relabeled (e.g., we assumed it was harmless and selected no tests, but it was relabeled as having failing tests), our score would worsen after correction.

### Mitigation
**Conservative selection:** Never assume a commit is harmless unless static analysis provides strong evidence. The "comment-only changes are not promised harmless" rule already suggests conservatism.

### Confidence in Mitigation
**MEDIUM** — Conservative selection handles this, but may cost some simulated seconds.

---

## 9. Risk 8: Practice Score Is Misleadingly Good

### Description
A selector that performs well on the practice set (which we can see and optimize for) may perform poorly on unseen final commits. This is the classic generalization problem.

### Specific Scenarios
1. **Sample commit memorization:** Even without explicit lookup tables, a selector might implicitly learn sample-specific patterns (e.g., "commits touching file X usually break tests Y and Z")
2. **Threshold overfitting:** Risk thresholds tuned to the sample set may not generalize
3. **Coverage map gaps:** If the sample set doesn't exercise certain code paths, our coverage map may be incomplete for unseen commits

### Impact Assessment
**HIGH** — This is the most significant structural risk for the final evaluation.

### Mitigation Strategies
1. **Multi-layer fusion:** Redundancy across analysis layers reduces the chance that a single blind spot causes misses
2. **Conservative over-selection:** When static analysis is uncertain, select more tests
3. **Avoid sample-specific optimization:** Do not tune parameters based on sample commit performance
4. **Test on synthetic patches:** Create patches that mimic unseen patterns (e.g., changes to files not in the sample set) and verify the selector handles them
5. **Build coverage map from full test suite:** Ensure all source files are covered, not just those touched by sample commits

### Confidence in Mitigation
**MEDIUM** — Multi-layer fusion and conservative selection significantly reduce this risk, but cannot eliminate it entirely.

---

## 10. Risk Summary Matrix

| Risk | Impact | Likelihood | Mitigation Confidence | Overall Risk |
|---|---|---|---|---|
| Unseen commit types break analysis | HIGH | MEDIUM | MEDIUM-HIGH | MEDIUM |
| Overfitting to sample patterns | HIGH | MEDIUM | MEDIUM | MEDIUM |
| Top 5 rescore corrects lucky runs | MEDIUM | MEDIUM | HIGH | LOW-MEDIUM |
| Tie-breaking disadvantage | MEDIUM | LOW | HIGH | LOW |
| Build failure on final rebuild | CRITICAL | LOW | HIGH | LOW |
| Repository becomes inaccessible | CRITICAL | LOW | HIGH | LOW |
| Mislabeled commit correction | LOW | LOW | MEDIUM | LOW |
| Practice score misleadingly good | HIGH | MEDIUM | MEDIUM | MEDIUM |

**Highest overall risks:** Unseen commit types and overfitting. Both are addressed by multi-layer fusion, conservative selection, and avoiding sample-specific tuning.
