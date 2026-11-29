# Experiment Priority Queue

All entries start as **PLANNED**. Priority order reflects dependency and expected decision value, not certainty of improvement.

| Priority | ID | Experiment | Decision it unlocks | Stop condition |
|---|---|---|---|---|
| P0 | EXP-001 | Inspect starter and verify input assets | Establish true environment | Missing official assets / unexplained inconsistency |
| P0 | EXP-002 | Reproduce baseline three times | Trusted reference | Scorer mismatch |
| P0 | EXP-003 | Independent scorer cross-check | Trust arithmetic | Any unaccounted ms discrepancy |
| P0 | EXP-004 | I/O contract validator | Submission validity | Any invalid output |
| P0 | EXP-005 | Starter sample ground-truth analysis | Failure labels and cost decomposition | Missing/unclear answer format |
| P0 | EXP-006 | A+E+F minimum candidate | First valid alternative | Any miss or worse total than baseline |
| P0 | EXP-007 | Runtime/container compliance | Operational viability | Cap violation |
| P1 | EXP-008 | Import/coverage/fixture evidence ablation | Value of permitted maps | No unique gain; simplify |
| P1 | EXP-009 | Fallback and uncertainty monotonicity | Safety behavior | Any narrowing under added uncertainty |
| P1 | EXP-010 | Worker-count sweep + LPT | Best virtual assignment | Adds complexity without total-score benefit |
| P1 | EXP-011 | CPU/RSS profiling | Cost of analysis | CPU erases simulated savings |
| P1 | EXP-012 | Held-out/change-category evaluation | Generalization signal | Unexplained holdout miss |
| P1 | EXP-013 | Determinism and three-run stability | Reproducibility | Output varies for identical inputs |
| P2 | EXP-014 | AST and symbol analysis ablation | Whether AST contributes | No net improvement or compliance ambiguity |
| P2 | EXP-015 | Name graph gated experiment | Whether NameRTS ideas transfer | No improvement, miss or permission unresolved |
| P2 | EXP-016 | Bitsets/reverse-index representation | Data-structure efficiency | No measured CPU/memory benefit |
| P2 | EXP-017 | Incremental parsing/cache | Runtime efficiency | Metadata mismatch or cache complexity outweighs benefit |
| P3 | EXP-018 | Learned risk prediction | Advanced risk model | No calibrated training/validation or time |
| P3 | EXP-019 | Expensive automated search | Scheduler/selector search | Overhead or overfit exceeds utility |

## Execution discipline

Run P0 serially in dependency order. P1 may be parallelized only after the baseline and contract harness are trusted. P2 begins only after A+E+F is stable. P3 is optional and must not block a compliant submission.
