# Phase 2 Experiment Queue

No experiments have been executed in P05. This is the proposed queue for local implementation and validation after the official starter and scorer are available.

| ID | Experiment | Baseline / alternatives | Measurements | Pass condition | Priority |
|---|---|---|---|---|---|
| EXP-01 | Reproduce starter scorer and baseline | Official starter | Output validity, score, wall, CPU, memory | Reproduce official baseline/result | Gate 0 |
| EXP-02 | Verify Python/runtime/container contract | Official Docker and local native amd64 or remote Linux | Python/package versions, build time, runtime | Exact environment facts documented | Gate 0 |
| EXP-03 | Build allowed file/import/fixture maps | Starter baseline | Build time, artifact size, mapping coverage | No rule violations; correct parser/index | High |
| EXP-04 | Per-test coverage map | File vs line/function granularity | Instrumentation overhead, map size, selector score, misses | Strictly better score or useful safety with bounded cost | High |
| EXP-05 | AST/name dependency graph | Import-only vs NameRTS-inspired | Graph size, build time, selected tests, missed failures | Zero sample misses plus lower score on held-out set | High |
| EXP-06 | NameRTS context pruning ablation | No prune / conservative context / aggressive context | Miss IDs, selection size, CPU, score | Pruning adds benefit without observed misses | High |
| EXP-07 | Dynamic-feature fallback | No fallback / package fallback / full suite | Trigger count, misses, score | Fallback catches edge cases at acceptable cost | High |
| EXP-08 | Dynamic metadata compliance and cost | Coverage/import/fixture vs accessed-name/probe artifacts | Organizer rule basis, build CPU/time, artifact size | Written compliance confidence and cost within limits | Gate before using advanced data |
| EXP-09 | Worker allocation | k=1..8, LPT vs greedy | makespan, worker charge, process CPU, total score | Lowest reproducible official score | High |
| EXP-10 | Compact representation | graph library vs integer adjacency/bitsets | RSS, startup, query time, package size | Measurable efficiency with exact same selections | Medium |
| EXP-11 | Patch edge cases | modifications/add/delete/rename/import/decorator etc. | parser correctness, fallback, selected set | No silent parse/drop behavior | High |
| EXP-12 | Repeated-run stability | 3 official runs | median, spread, validity | Three valid runs; no nondeterministic output | Gate |
| EXP-13 | Reordering test | Same selected set; different order | official score and CPU | Discard TCP if no material effect | Low |

## Test discipline

- Use only the starter's permitted public sample/evaluator.
- Never embed patch-to-failure-test or edit-kind answer lookup tables.
- Keep tuning/validation split separate.
- Record commit IDs, code revision, environment digest and exact command.
- Preserve failing-test IDs to understand safety, but do not convert those answers into selector lookup data.
- Any claim of a better algorithm requires a score comparison on the official scorer.
