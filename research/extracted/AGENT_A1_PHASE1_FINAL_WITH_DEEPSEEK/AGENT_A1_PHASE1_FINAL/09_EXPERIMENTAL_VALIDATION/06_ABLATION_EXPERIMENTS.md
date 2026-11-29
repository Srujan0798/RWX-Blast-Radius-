# Architecture Comparison and Ablation Experiments

## Controlled comparison protocol

All candidates receive identical patch bytes, `tests.json`, duration values, environment limits, scorer version and run repetitions. Keep the external answer labels in the evaluator only. Each implementation has a frozen Git commit and configuration hash. Compare per-commit selections before comparing aggregate scores.

## Candidate matrix

1. Starter baseline, untouched.
2. A: file/coverage/import/fixture candidate.
3. A+E: add uncertainty and conservative fallback.
4. A+E+F: add score-aware virtual worker scheduling.
5. A+E+F+AST: enable AST changed-symbol evidence.
6. A+E+F+NameGraph: enable NameRTS-inspired relationships only if compliance gate passes.
7. A+E+F+AST+NameGraph: gated combined graph.
8. D2 shadow variant: selective corroboration, evaluated but not promoted unless it preserves safety.

## Ablation matrix

| ID | Remove/disable | Question | Required comparison |
|---|---|---|---|
| ABL-01 | AST analysis | Does AST reduce score beyond A+E+F? | full vs no AST |
| ABL-02 | Name edges | Do name-use edges add unique value? | full vs no name edges |
| ABL-03 | Import graph | Are import relations materially useful? | full vs no import graph |
| ABL-04 | Coverage map | Does coverage add unique test evidence? | full vs no coverage |
| ABL-05 | Fixture map | Does fixture awareness prevent misses or reduce candidates? | full vs no fixtures |
| ABL-06 | Transitive propagation | Is closure necessary or excessive? | direct-only vs bounded/transitive |
| ABL-07 | Context pruning | Does pruning improve total without misses? | prune vs no prune |
| ABL-08 | Uncertainty fallback | Does fallback protect unseen structures? | fallback on vs off in synthetic/holdout |
| ABL-09 | LPT scheduler | Is worker assignment better than input order? | LPT vs baseline assignment |
| ABL-10 | Worker-count sweep | Does adaptive `k` beat fixed `k`? | k=1,2,4,8 vs adaptive |
| ABL-11 | Cache/index | Is caching worth CPU/memory complexity? | cached vs recompute |
| ABL-12 | Compact serialization | Does compact metadata/output affect CPU or size? | representation variants |

## Decision rule

A component is retained only when the full architecture has a measurable advantage on the official total score or materially improves safety/generalization without breaking resource limits. If removing a component does not worsen held-out safety or total score beyond repeatability noise, prefer removing it. A component that introduces an unexplained miss is disabled regardless of average score gains.

## Small sample limitation

Thirty commits provide limited statistical power. Report raw per-commit outcomes, change-category coverage and run-to-run variation. Do not declare statistical significance from a handful of samples. Use synthetic tests for targeted semantics, not as a replacement for real commit evaluation.
