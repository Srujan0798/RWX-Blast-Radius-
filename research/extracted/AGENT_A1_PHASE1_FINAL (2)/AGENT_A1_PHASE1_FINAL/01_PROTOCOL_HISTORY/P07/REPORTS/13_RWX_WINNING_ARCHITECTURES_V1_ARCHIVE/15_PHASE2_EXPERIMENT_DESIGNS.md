# Phase 2 Experiment Designs — No Experiments Executed in P07

All experiments require the official starter, scorer and permitted sample inputs. Use the sample's failing labels only in the evaluation harness. Pin source revision, container digest, code revision and exact command. Record valid/invalid output, missed commits, number of selected tests, simulated seconds, container CPU seconds, wall time, peak RSS, image/artifact size and fallback triggers.

| ID | Hypothesis | Method / control | Measurements | Pass / interpretation |
|---|---|---|---|---|
| EXP-00 | Scorer can be reproduced | Run official `make sample`/official scorer unchanged | Score, validity, CPU, output parity | Gate: reproduce documented result and understand differences |
| EXP-01 | Conservative baseline is valid comparator | All tests / file-only selection | Missed commits, score, selected tests, CPU | Gate: establish baseline and zero-miss reference |
| EXP-02 | Coverage adds useful positive evidence | Per-test coverage only vs A | Same metrics + coverage map bytes/build time | Retain only if score or safety trade-off improves |
| EXP-03 | Import/fixture maps improve coverage | Add each map separately and union | Marginal selected tests, misses, score | Keep only marginally useful maps |
| EXP-04 | AST maps changed semantics more precisely | Add AST element-span extraction and explicit relations | Parse success, mapped hunks, missed commits, score | No silent dropped/unmapped changes; widen when needed |
| EXP-05 | Name graph improves precision safely | Static NameRTS-inspired graph vs AST | Graph size, traversed nodes, selected tests, misses, CPU | Candidate only if held-out score improves without observed misses |
| EXP-06 | Context pruning helps without new misses | No pruning / high-confidence lexical / class-context pruning | Misses, selected test count, graph traversal, CPU | Reject pruning variant if any held-out miss appears |
| EXP-07 | Uncertainty fallback protects dynamic cases | Triggered widening vs no widening | Trigger precision, misses, score, fallback rate | Require zero observed misses on test set; quantify cost |
| EXP-08 | Hybrid union improves score | A, B, C, D, E one-channel/combined ablations | Exact official score, misses, CPU, memory | Retain layers with measured marginal benefit |
| EXP-09 | Incremental postings reduce runtime | Full traversal vs reverse postings/compact arrays/bitsets | Startup CPU, per-patch CPU, RSS, artifact size | Same decisions byte-for-byte; lower total score/cost |
| EXP-10 | LPT can improve worker makespan | Fixed selection, compare input order/greedy/LPT | Per-worker loads, simulated cost | Keep best deterministic strategy |
| EXP-11 | Worker count can be tuned | Same selection, sweep k=1..8 | Full score, CPU, wall time, validity | Choose lowest reproducible median score, not max k |
| EXP-12 | Test reordering is low/no-value | Same workers/set, only order changes | Simulated cost and CPU | Stop if no material reproducible benefit |
| EXP-13 | Held-out generalization is adequate | Tune on one commit split; validate on untouched commits | Missed commits by change type, score | If misses occur, widen/revert; do not tune against final hidden set |
| EXP-14 | Repeated execution is stable | Three official runs of frozen candidate | All run totals, median, spread, output hashes | All valid and deterministic; report run variance |
| EXP-15 | Output contract is robust | Schema/duplicate/unknown/missing/UTF-8 negative tests | Validator rejection reason, stdout bytes | Every malformed case rejected locally before submission |

## Data discipline

- Fix a held-out split before adjusting thresholds.
- Use official answer labels only to calculate misses/metrics during experiments.
- Never serialize sample `commit → failing test` data into the product image or selector state.
- Keep an append-only experiment ledger and preserve all runs, including failures.
