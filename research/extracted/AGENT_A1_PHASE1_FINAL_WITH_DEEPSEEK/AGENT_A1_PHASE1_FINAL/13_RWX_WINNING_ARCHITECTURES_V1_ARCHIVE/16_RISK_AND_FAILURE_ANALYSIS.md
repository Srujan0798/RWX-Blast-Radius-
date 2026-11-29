# Risk and Failure Analysis — P07

| Risk | Likely failure mechanism | Consequence | Mitigation / gate |
|---|---|---|---|
| False-negative selection | Dynamic dependency omitted from graph/map | +300 s per affected commit | Conservative union, T3/T4 fallback, held-out miss accounting |
| Name graph cascade | Common names resolve to many definitions | Poor precision / huge selection | Context only where high-confidence; measure no-prune/prune ablation |
| Unsound pruning | Treat unobserved invocation as unreachable | Missed failure | Do not use invocation-based exclusion without permitted, adequate evidence; preserve ambiguous edges |
| Coverage false confidence | Baseline execution did not visit a relevant path | Missed affected behavior | Coverage is positive signal only; never use absence to exclude |
| Python interpreter mismatch | Bytecode/opcodes differ from scorer interpreter | Wrong metadata extraction / crash | Identify exact runtime; prefer AST for version portability; pin parser |
| Patch mapping error | Added/deleted/renamed spans mapped incorrectly | Relevant tests omitted | Old/new span-aware parser; uncertainty fallback; adversarial diff tests |
| Global import effects | Package initializers/module-level side effects | Under-selection from narrow graph | Track imports and module-level changes; broaden package/full suite |
| Fixture/config changes | Test setup dependency not represented | Tests skipped | Fixture/conftest/pytest config map; full test fallback if unresolved |
| Worker overhead | More virtual workers increase the 2s fee; a more complex assignment routine can increase selector CPU | Score worsens | k=1..8 measured sweep; include CPU |
| Over-complex architecture | More preprocessing/serialization/graph traversal than saved tests | Higher CPU, memory, failure surface | Incremental enablement; remove layers that fail ablation |
| Overfitting sample | Tune thresholds to 30 labelled commits | Final unseen patches fail | Fixed held-out commits; no answer lookup in product; freeze before final |
| Build artifact bloat | Metadata exceeds image/20MB repository budget | Invalid submission | Compact IDs, compressed arrays, build-size gate |
| Runtime invalid output | JSON mismatch, duplicates, missing commit, logs on stdout | Entire run rejected | Strict local schema validator and stdout/stderr separation |
| Nondeterminism | Hash iteration/order/concurrency changes output/cost | Inconsistent 3-run score | Stable sorting, deterministic scheduler, repeated-run tests |
| Rule ambiguity | Rich runtime-derived metadata not expressly permitted | Fairness/disqualification risk | Ask organizer; omit until clarified |
| Partial benchmark | Visible/labelled data not representative | False confidence | Change-type-based holdout, report limitations; final unseen evaluation remains uncertain |

## Red-team challenge against G

The integrated hybrid can fail by overengineering itself: a richer graph may increase startup CPU and image size; unioning weak relations may select nearly all tests; aggressive pruning may cause a 300-second miss; static metadata may not represent runtime plugin/registry behavior. A plain file-level fallback may score better if sqlglot's test suite is comparatively short or CPU overhead dominates. Therefore G must earn each layer through one-variable-at-a-time ablation. If the best score is A or D with a simple scheduler, use that simpler design.
