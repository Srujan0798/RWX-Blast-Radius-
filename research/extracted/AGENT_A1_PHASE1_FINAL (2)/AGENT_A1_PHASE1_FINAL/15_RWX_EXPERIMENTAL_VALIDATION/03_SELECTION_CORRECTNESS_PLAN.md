# Test-Selection Correctness Plan

## Ground truth

The sample archive supplies `answers` for the 30 sample commits in the form of failing test numbers. The scoring document defines a miss when at least one failing test is omitted. These labels may be used by an external, local evaluation harness for development measurement only. They must never be included in the submission repository, Docker context, generated maps, product runtime, or any patch-to-failure lookup.

## Per-commit metrics

Let `F_i` be the official sample failing-test set, `S_i` selected test IDs, `N` the numbered test inventory, and `d_t = round(seconds_t * 1000)`.

- `missed_ids_i = F_i - S_i`.
- `miss_indicator_i = 1` when `missed_ids_i` is non-empty, else 0.
- `missed_commit_count = Σ miss_indicator_i`.
- `missed_failing_test_count = Σ |missed_ids_i|`.
- `failure_recall_i = |F_i ∩ S_i| / |F_i|` when `F_i` is non-empty; otherwise N/A.
- `selected_nonfailing_count_i = |S_i - F_i|`.
- `selection_ratio_i = |S_i| / |N|` when `N` is non-empty.
- `official_miss_penalty_i = 300 * miss_indicator_i` seconds.

**Semantic caution:** `S_i - F_i` means tests selected that did not fail on this patch. It does not prove those tests are irrelevant or unaffected. The answer file gives failures, not a complete affected-test relevance oracle. Report this as a score-cost diagnostic, not semantic false positives.

## Aggregate reporting

Report total commits, commits with failures, commits without failures, commits with misses, missed failing IDs, per-commit failure recall, min/median/mean failure recall (with denominator and small-sample warning), total selected IDs, selected-nonfailing IDs, selection ratio, simulated test seconds, worker surcharge, CPU seconds, total, and median-of-three score.

Do not average per-commit recall without also reporting the total micro-averaged numerator/denominator. A single missed test in a commit produces one 300-second miss penalty for that commit, even if several failing tests are omitted.

## Experiment procedure

1. Run each architecture on identical 30 sample patches and test inventory.
2. Evaluate output using the untouched official scorer and a separate analysis script that reads sample answers outside the product workspace.
3. Record both per-test missed IDs and per-commit miss indicator.
4. Compare score components; do not report only precision/recall.
5. Save exact selector revision, config, input hashes and run outputs.
6. Never tune against final unseen patch-to-failure answers. Use holdout design among practice data and structural, label-free generalization tests.

## Acceptance

- Zero missed failing tests on the 30 labelled practice commits is the required initial safety gate for a candidate to proceed.
- Any miss must be inspected; do not average it away.
- A candidate with any unexplained miss is rejected or widened to a conservative selector before comparison.
- A zero-miss practice result is empirical evidence on 30 cases, not a formal guarantee for unseen final commits.
