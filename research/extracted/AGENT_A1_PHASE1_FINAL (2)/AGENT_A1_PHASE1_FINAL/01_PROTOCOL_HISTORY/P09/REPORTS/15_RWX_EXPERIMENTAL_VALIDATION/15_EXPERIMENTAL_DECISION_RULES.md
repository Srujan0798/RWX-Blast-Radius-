# Experimental Decision Rules

## 1. Baseline first

No candidate comparison is valid until the untouched starter and its scorer are reproduced in the same environment. Any difference between published scoring semantics, bundled `score.py` and independent computation must be resolved and logged.

## 2. Separate selection from scheduling

Freeze the selected test IDs while comparing schedulers. Freeze the scheduler while comparing selectors. This isolates causal effects. Later run integrated combinations to measure interactions.

## 3. Safety outranks small execution savings

The official miss penalty is 300 seconds per commit whenever one or more failing tests are omitted. A candidate with any unexplained sample miss is not promoted because of a lower mean cost. It must be corrected, widened or rejected.

## 4. Compare total score, not just simulated work

For every run report:
- Simulated test cost.
- Worker surcharge.
- Miss penalty.
- Selector CPU seconds.
- Total.

Do not claim improvement based only on selected-test count, simulated test seconds or wall-clock time.

## 5. Three-run score semantics

All three runs must be valid. Sort total microsecond values, take the middle, then apply the official one-decimal half-up conversion. Preserve raw per-run values. Averages are diagnostic only; they do not replace the official median.

## 6. Small-sample honesty

Thirty commits are not enough to support broad claims about all Python changes. Publish raw per-commit data, category coverage, variation and confidence limitations. Do not overstate significance.

## 7. Feature promotion

Promote a feature only when:
- It passes compliance review.
- It preserves required safety gates.
- Its effect is attributable via ablation.
- It improves official total score or delivers an explicit safety benefit within resource limits.
- It remains deterministic and maintainable.

## 8. Feature rollback

Disable a feature if it creates an unexplained miss, compliance concern, runtime failure, memory/time violation, nondeterministic output or worse median total. Preserve the prior known-good commit.

## 9. No answer leakage

The sample answers file belongs only to the external evaluator. CI should assert it is absent from the product repository, Docker build context, image layers, generated metadata and final artifact. No patch ID, diff fingerprint or edit-kind key may retrieve a precomputed failing-test answer.

## 10. Unexecuted status

Planned, running, completed, failed, blocked and superseded are separate ledger states. Only actual execution with logs, source revision, input hashes and scorer evidence can be marked completed.
