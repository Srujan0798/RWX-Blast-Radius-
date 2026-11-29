# 16 — IMPLEMENTATION PRIORITY (P0-P3)

P06 FILE 16 | AGENT A1 | 2026-11-21 | Protocol Section 13 executed against the live clock (~25.5 h to
the displayed 16:00 UTC cutoff at P06 execution; R-002 update). Ranking rule: what protects the two
unrecoverable resources (wall-clock and hourly submission slots) ranks first. The protocol's warning is
honored literally: no generalized agent platform is built where a lightweight task manager suffices.

## P0 — ESSENTIAL FOR IMMEDIATE ENGINEERING (without these, implementation is unreliable)

| # | Item | Owner | Timebox | Why P0 | Skip-cost |
| --- | --- | --- | --- | --- | --- |
| P0-1 | T0 bootstrap: Claude Code installed + configured (settings precedence, permission rules, hooks skeleton, worktrees), auto-update pinned | AG-7 | 30 min + smoke | every lane depends on it | no controlled execution |
| P0-2 | Docker Desktop config (Apple VMM + Rosetta, VM 8 GB, disk cap) + 30-min smoke checklist | AG-7 | 50 min | local replay loop | FATAL: no local iteration; slots burn for debugging |
| P0-3 | `just` taskfile + task_graph.json + gate scripts (graph-check, gate, manifest, placeholder scan) | AG-2 | 1-1.5 h | the control plane | command drift; ungoverned lanes |
| P0-4 | CI workflow: amd64 build + RUN_FLAGS smoke + determinism + size + pytest; required checks ON | AG-7 | 1-2 h | amd64 truth between slots | FATAL: no correctness oracle |
| P0-5 | Replay harness reproduces kit ground truth (~1210.5 s starter reproduction) | AG-7 | 2 h | measurement backbone | no trustworthy A/B |
| P0-6 | Maps pipeline: G2 coverage inversion + G1 closure + G5 fixture map; MAP CONTRACT frozen | AG-5 | 3-4 h (parallel from T2) | the selection backbone | selection stays static-closure grade |
| P0-7 | Selector v1: parse -> changed files -> closure -> fail-safe -> no-op gate -> adaptive-k LPT -> emit | AG-6 | 4-6 h (after g2) | the product | no product |
| P0-8 | Mutant harness: ~50 synthetic patches, >= 10 kinds | AG-6/AG-7 | 3-4 h | unseen-kind insurance (R-008) | recall exposure unchecked |
| P0-9 | Submission ladder execution per D-016 (early defensible entry <= hour 23; final ~hours 26-27) | orchestrator | continuous | tie-band + deadline (R-010/R-016/R-019) | rank loss or missed cutoff |

## P1 — HIGH-VALUE ACCELERATORS (materially improve productivity or correctness)

| # | Item | Owner | Timebox | Rationale |
| --- | --- | --- | --- | --- |
| P1-1 | Activate 4 recommended skills (Superpowers, Matt Pocock, Ponytail, anthropics/skills) with smoke tests | AG-2 | 25 min | discipline + review quality; registry procedure |
| P1-2 | Council sessions #1-#4 (parser/packaging; policy thresholds; unseen-kind rules; final-entry + audit red-team) | AG-1/AG-4 | 4 x 30 min | total-loss-stake decisions; evidence-gated value measurement |
| P1-3 | RULE_PROVENANCE.md derivation chains for every baked constant | AG-3 | 2 h (parallel) | audit survival (R-012); g4 requirement |
| P1-4 | CPU-thrift pass (py-spy profile, lazy map load, integer-ms LPT) | AG-6 | 1.5 h | CPU is score (C-7) |
| P1-5 | Playbook skill authored + version bump procedure wired into L3/L8 loops | AG-2 | 45 min | measured continuous improvement |
| P1-6 | Event log live from first task (dual-write to EXECUTION_HISTORY at phase boundaries) | AG-7 | 30 min | recovery + attribution |

## P2 — OPTIONAL ENHANCEMENTS (only if they fit remaining time)

| # | Item | Condition | Cost | Note |
| --- | --- | --- | --- | --- |
| P2-1 | Graphify activation | comprehension pain measured + repo re-audited (C-P06-3 license check) | 30-45 min | conditional per P04/P06 |
| P2-2 | Archify activation | P08/P11 diagram work begins | 20-30 min | validation quality for figures |
| P2-3 | SQLite FTS5 ledger index | retrieval pain measured twice (file 09 trigger) | 1 h | not before |
| P2-4 | OTel collector + dashboards | token/cost attribution needed for council measurement | 1-1.5 h | /usage + event log suffice until then |
| P2-5 | Hermes council lane | principal supplies multi-vendor keys (R-028) + P2 gate passes | 1-2 h | cross-vendor diversity evidence is directional only |
| P2-6 | DeepSeek endpoint A/B sanity batch | key supplied | 45 min | mechanical-tier only (file 03 Section 5) |

## P3 — DEFERRED / REJECTED (do not materially improve the final submission)

| Item | Verdict | Reason |
| --- | --- | --- |
| DeepSeek DSH harness evaluation | DEFER | dev-preview surface; endpoint already covers the use case |
| Grok Build adoption | DEFER | official but UNTESTED account/terms; second-primary-harness cost |
| MCP servers (any) | REJECTED by default | no observed integration gap; triggers pre-registered (file 06 Section 3) |
| Multi-harness federation (Claude Code + Hermes + Grok concurrently) | REJECTED | operational overhead >> benefit at 1+7 scale |
| Vector memory / KG retrieval / external memory services | REJECTED | evidence: wrong problem class (file 09) |
| Agent platforms: ECC, BMAD, GSD, gstack, Caveman, Understand-Anything | REJECTED | P04 audit stands; redundancy vs protocol ladder; supply-chain/license risks |
| Workflow engines: Temporal, Airflow, Dagster, Prefect | REJECTED | verified overkill (file 10) |
| Graph engine beyond JSON DAG + topo sort | REJECTED | file 11 verdict; revisit triggers pre-registered |

## Budget verdict

P0 sums to ~15-19 agent-hours against ~25.5 wall-clock hours with parallel lanes (AG-3 || AG-5 ||
AG-7 from T0; AG-6 after g2) - identical feasibility conclusion to P04 file 12, now with every
mechanism verified at the feature level (S040-S046). Buffer rules: no new capability after T5
(freeze); anything unvalidated by T6 does not ship (D-021 margin); council sessions stop by T5.

## What NOT to build (explicit, per protocol final directive)

No custom harness (Claude Code exists), no agent memory service (dossier exists), no scheduler beyond
the task graph, no evaluation framework beyond gates + ledger + CI, no plugin ecosystem beyond six
entries. Maximum verified engineering output per unit of time comes from operating the verified
minimal stack hard, not from building more stack.
