# 13 — Evaluation and observability
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

Two layers must not be confused:
- **Product metrics** come from the scorer formula (08/02) and our eval harness.
- **Harness metrics** tell us whether the agent workflow itself is productive.

The product metric always wins. A harness that "completes tasks" while held-out misses rise is failing.

## Product metrics (decide everything)
| Metric | Definition | Source | Threshold |
| --- | --- | --- | --- |
| held-out misses | failing tests not selected, on the blind corpus | `eval/run.py` (N8) | **0** for any candidate past G1 |
| selected seconds | scorer cost: max worker load + 2,000 ms per non-empty worker, + selector CPU µs (08/02) | P02 `ref_scorer` replica | lower is better at 0 misses |
| selector CPU | median of 5 on native x86 (N10) | GH Actions x64 | budget per P05 H-09 |
| practice score | official board, read with UTC time | official site | recorded, never estimated |
| build | image builds under 4 cores / 8 GB / 10 min | CI | pass |

## Harness metrics (from events.jsonl, taskgraph.json and costs.csv)
| Metric | Definition | Use |
| --- | --- | --- |
| task completion rate | done / dispatched | throughput |
| **first-pass correctness** | acceptance passes on attempt 1 / tasks | main routing signal (03) |
| regression rate | merges that worsened misses or broke tests / merges | must be 0; any → revert |
| review rejection rate | review fail / reviews | card quality |
| review yield | confirmed findings (changed a test/rule and exposed a real defect) / reviews | council value (02) |
| agent execution time | `running`→`review` wall time | estimate calibration |
| tokens / cost | `total_cost_usd` per scripted run (S-138); `/cost` interactive | budget |
| model/tool failure rate | PostToolUseFailure + provider errors / calls | circuit breaker |
| test coverage (dev code) | coverage.py on selector unit tests | ≥ every rule branch tested |
| resource consumption | peak RSS / CPU of test runs (E-P6-4 method) | allocator tokens (10) |
| integration success | first rebase+merge success / merges | conflict detection |
| estimate error | actual / est_h per node | re-plan the critical path |

## Reliability ledger: learning which workflows are reliable
`ops/reliability.csv` has one row per (task class, model, skill set, loop template), with columns `n, first_pass, regressions, mean_time`.

| Rule | Purpose |
| --- | --- |
| update only from **objective outcomes** (acceptance exit codes, eval results), never from the agent's own report | avoids reinforcing claims that weren't checked (S-160) |
| no routing change before **n ≥ 3** observations | avoids learning from a single sample |
| a workflow with **first_pass < 1/3 after 3** is demoted (smaller cards, higher tier, or a different model) | stops repeating failure |
| a success is credited to a workflow only if its acceptance test existed **before** the work | avoids rewarding tests written to pass |
| changes are proposed by a script and **approved by A1** | no automatic self-modification |

## Failure classification (MAST taxonomy, S-164)
MAST classified 1,600+ traces from 7 frameworks into 14 failure modes (κ = 0.88). Each failed task is tagged with one mode; the most frequent modes drive fixes.

| MAST category | Most frequent modes in MAST | Our control |
| --- | --- | --- |
| FC1 system design | FM-1.3 step repetition 15.7 %, FM-1.5 unaware of termination 12.4 %, FM-1.1 disobey task spec 11.8 % | budgets and stop conditions (08); acceptance command in the card |
| FC2 inter-agent misalignment | FM-2.6 reasoning-action mismatch 13.2 %, FM-2.3 task derailment 7.4 %, FM-2.2 fail to ask for clarification 6.8 % | `STATUS: blocked` path; one owner per coupled area (S-158) |
| FC3 task verification | FM-3.3 incorrect verification 9.1 %, FM-3.2 incomplete verification 8.2 %, FM-3.1 premature termination 6.2 % | executable acceptance; reviewer ≠ owner; "presence of a verifier is not a silver bullet" → scripts first |

The percentages are MAST's distribution over its own traces. They are not predictions for us.

## Continuous integration
| Job | Trigger | Content |
| --- | --- | --- |
| `unit` | every push | selector unit/property tests, `taskgraph.py` on ops/taskgraph.json |
| `eval` | push to `main`, PR | held-out eval → results JSON committed; fail if misses > 0 |
| `boundary` | every push | 15's product-boundary test |
| `x64-timing` | on demand (A5) | CPU median of 5 on the GitHub x64 runner |

## Observability of the agents themselves
- Event replay gives the per-task timeline: dispatch → acceptance → review → merge.
- Bottleneck view: actual vs CPM latest finish per node (11). Any node past its latest finish triggers a re-plan.
- Tokens: Claude Code OTel export is optional (`CLAUDE_CODE_ENABLE_TELEMETRY=1`, S-140). It is not set up in Phase 2 unless costs.csv proves insufficient (P2 priority, 16).
