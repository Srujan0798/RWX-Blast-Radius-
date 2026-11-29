# 11 — Graph and task orchestration
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## When a graph engine is necessary, and when a task queue is enough
| A graph **engine** (LangGraph-style runtime with checkpointed state, conditional edges, resumable branches) is justified when… | A **task file + validator + ready queue** is enough when… |
| --- | --- |
| nodes are created and branched dynamically by models at runtime in large numbers | nodes are planned by one authority (A1) and number in the tens |
| many concurrent writers need transactional state | one writer (A1) changes state; git provides history |
| long-running, resumable, automated pipelines run unattended for days | a 27-hour build has a human lead present |
| conditional routing must execute without a human | conditions are gate decisions (G1–G3) taken by A1/human |

Phase 2 sits entirely in the right-hand column: 20 nodes, 1 writer, ≤ 3 useful parallel streams (E-P6-3). **Decision D-31: no graph engine; JSON task file + `taskgraph.py` + git.**

This matches Anthropic's advice to "start by using LLM APIs directly", and its warning that frameworks add abstraction that obscures prompts and responses and can encourage unnecessary complexity (paraphrased, S-155). It is also consistent with Agentless: a fixed 3-phase pipeline reached 32.00 % on SWE-bench Lite at $0.70 per issue (S-167). That is a paper-reported result on a different task, not an RWX result.

## Which graphs exist, and where
| Graph | Layer | Representation | Built by | Needed? |
| --- | --- | --- | --- | --- |
| Master project DAG / engineering task graph | dev | `ops/taskgraph.json` | A1 | **yes** (one graph serves both) |
| Agent delegation graph | dev | implicit: owner field + depth 1 → a star, not a graph | — | no separate artifact |
| Research dependency graph | dev | hypothesis → test → node links in P05 file 16 / cards | A1 | as links only |
| Repository dependency graph (imports) | **product data** | precomputed map (P04 E-P4-1 method) | A3 code (N3) | **yes** (ships as data) |
| Test dependency graph (fixtures, coverage) | **product data** | precomputed map (N4) | A3 code | **yes** (ships as data) |
| Skill/tool relationship graph | dev | 05 CSV + 06 table (flat; no edges needed) | A1 | no |
| Evaluation graph | dev | eval results keyed by candidate commit | A6 | as a table |

Only the two product graphs need graph algorithms (traversal, reachability). Those are written in our stdlib code and tested (P04/P05). The dev-side "graphs" are tables.

## Required properties → how they are met
| Property | Mechanism |
| --- | --- |
| Representation | JSON list of nodes with `deps` (adjacency by predecessor) |
| Dependency resolution | Kahn topological order (`taskgraph.py`) |
| Scheduling | priority = longest remaining path; 1 task per owner; global cap 3 |
| Parallelism | ready set = all nodes whose deps are done; simulated makespan (10) |
| Conditional execution | gates G1–G3 are nodes; failed gate → A1 edits graph (new nodes), never automatic branches; `optional: true` nodes (N11) run only if slack exists |
| State propagation | `status` per node; done = merged to `main` (because worktrees branch from main, S-130) |
| Failure propagation | a `failed`/`escalated` node blocks all descendants automatically (they never become ready) |
| Incremental updates | A1 edits the JSON; validator re-run (≈ 40 ms) |
| Cycle detection | F3 (seeded cycle detected, E-P6-3) |
| Observability | events.jsonl replay; latest-finish deadlines; slack per node |
| Dynamic task generation | only A1; workers propose via `STATUS: blocked` + proposed node |
| Agent availability | owner busy → the node waits (simulation constraint) |
| Integration bottleneck | the simulation shows the binding owner conflict is **A3** (N3 and N4 both ready at S+2.25; N3 is critical). Owner limits add 1.25 h over the CPM path (16.0 vs 14.75 h). **Fix (D-40):** move N4, a mechanical coverage run, to A5 with A3 as reviewer → 14.75 h at cap 3 (E-P6-3 what-if). A4 (N6, N7, N9) is the next-busiest owner; N7 has 4.5 h slack |

## Phase 2 task graph (20 nodes; bold = critical path)
Generated from `evidence/phase2_taskgraph.json` by the validator (E-P6-3). Deadlines are **derived** latest-finish times for a Sun 22 Nov 10:00 UTC freeze (P04 N12). They are CPM values, which ignore owner limits; with owner limits, start ≥ 1.25 h earlier. Estimates come from P04 file 14 (range midpoints) and P05 file 16; N0, N13, N14 and N15 are P06 estimates.

| ID | Name | Owner | Objective | Tier | Deps | Skills | Tools | Inputs | Outputs | Acceptance | Est. h | Deadline = latest finish (CPM) | Slack h | Retry | Review | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **T0** | harness verification | A1 | prove the dev harness works before engineering | T1 | — | — | claude, codex, docker, git | P04/14 T0 table | `ops/t0_report.md` | all 7 T0 checks pass or fallback recorded | 0.5 | Sat 19:45Z | 0 | 1 | A2 | todo |
| **N0** | control-plane setup | A1 | CLAUDE.md, AGENTS.md, 4 project skills, 2 hooks, taskgraph.json | T1 | T0 | — | claude, git | 12/10, 12/07 | `.claude/`, `CLAUDE.md`, `AGENTS.md`, `ops/taskgraph.json`, `ops/events.jsonl` | taskgraph.py exit 0; deny-hook blocks a write to kit/ | 0.75 | Sat 20:30Z | 0 | 1 | A2 | todo |
| **N1** | repo scaffold + Dockerfile | A7 | image builds under scorer limits | T3 | N0 | S01 | claude, docker | 08/07 | `Dockerfile`, `README.md`, `COMPLIANCE.md` | CI job green on linux/amd64 | 0.5 | Sat 21:00Z | 0 | 2 | A1 | todo |
| **N2** | freeze interfaces | A1 | map schemas, selector I/O, label format | T1 | N1 | — | claude | 08/03-04 | `contracts/` | A2 review passed; schema hash recorded | 0.5 | Sat 21:30Z | 0 | 1 | A2 | todo |
| N15 | selector I/O parse/validate/emit | A7 | contract-exact I/O | T3 | N2 | S01 | claude, pytest | contracts/ | `selector/io.py`, `tests_dev/test_io.py` | golden I/O tests pass | 1.0 | Sun 00:00Z | 1.5 | 2 | A2 | todo |
| **N3** | import+symbol+fixture map builder | A3 | deterministic static maps | T2 | N2 | S01, S08 | claude, graphify | sqlglot@eb11aec | `tools/build_maps/static/`, `maps/static/` | byte-identical rebuild; <= 2 s CPU | 2.5 | Sun 00:00Z | 0 | 2 | A2 | todo |
| N4 | coverage map at eb11aec | A3 | line/file -> tests | T2 | N2 | S01 | claude, coverage | sqlglot@eb11aec | `tools/build_maps/coverage/`, `maps/coverage/` | every test id mapped or explained | 1.25 | Sun 00:00Z | 1.25 | 2 | A2 | todo |
| N14 | checksum-rule safety (E-P5-Q8) | A3 | docstring/line-number sensitivity | T2 | N2 | — | claude, rg | sqlglot tests | `analysis/checksum_rule.md` | 0 failing tests on checksum-equal edits | 0.5 | Sun 05:00Z | 7.0 | 1 | A2 | todo |
| N5 | corpus generator + blind split (E-P5-Q1) | A6 | >= 200 mutants, >= 12 kinds, labelled | T3 | N2 | S01 | claude, pytest | sqlglot@eb11aec | `corpus/` | double-label agreement 100 % | 3.5 | Sun 03:00Z | 2.0 | 2 | A2 | todo |
| N13 | suite determinism (E-P5-Q6) | A5 | list nondeterministic tests incl. test_generator_memory | T3 | N1 | — | docker, pytest | image | `bench/determinism/` | 5 runs + 2 orders; list published | 0.75 | Sun 04:30Z | 6.75 | 1 | A2 | todo |
| **N6** | selector rules | A4 | diff -> entities -> tests, conservative fallback | T2 | N3, N4, N15 | S01 | claude, pytest | maps/ | `selector/decide.py` | 0 misses on sample + practice | 3.0 | Sun 03:00Z | 0 | 2 | A2 | todo |
| N7 | packer LPT + fill + exact small-n (E-P5-Q3) | A4 | optimal packing | T2 | N2 | S01 | claude, pytest | contracts/ | `selector/pack.py` | = brute force for n <= 10 | 1.0 | Sun 03:00Z | 4.5 | 2 | A2 | todo |
| **N8** | eval harness + regression table (E-P5-Q2) | A6 | score every candidate identically | T3 | N5, N6, N7 | S01 | pytest | corpus/; selector/ | `eval/` | results JSON in git, reproducible | 1.5 | Sun 04:30Z | 0 | 2 | A2 | todo |
| **G1** | gate G1 | A2 | 0 held-out misses + compliance review | T4 | N8, N13 | — | codex | eval/; COMPLIANCE.md | `reviews/G1.md` | pass/fail recorded with evidence | 0.5 | Sun 05:00Z | 0 | 0 | A1 | todo |
| **N9** | refinements (E-P4-4, E-P3-2) | A4 | fewer seconds at 0 misses | T2 | G1, N14 | S01 | claude, pytest | eval/ | `selector/decide.py` | dseconds < 0 at dmisses = 0 on held-out | 3.0 | Sun 08:00Z | 0 | 2 | A2 | todo |
| N10 | native x86 CPU profile (E-P5-Q4) | A5 | selector CPU ms per commit | T3 | N8 | — | gh-actions | image | `bench/cpu/` | median of 5 recorded | 1.0 | Sun 08:00Z | 2.5 | 1 | A2 | todo |
| **G2** | gate G2 practice submission | A1 | practice score + misses | T1 | N9, N10 | — | git | eval/ | `ops/submissions.md` | board read with UTC time | 0.5 | Sun 08:30Z | 0 | 0 | A2 | todo |
| N11 | dynamic verification (optional, E-P3-3) (optional) | A4 | only if time | T2 | G2 | S01 | claude | D-17 | `selector/verify_dynamic.py` | identical selections 5/5 | 2.0 | — (excluded) | — | 1 | A2 | todo |
| **N12** | final pick + docs | A1 | freeze ~Sun 10:00 UTC | T1 | G2 | — | git | ops/submissions.md | `ops/final_pick.md` | chosen commit recorded | 1.0 | Sun 09:30Z | 0 | 0 | A2 | todo |
| **G3** | gate G3 cross-family final review | A2 | 0 open findings | T4 | N12 | — | codex | final diff | `reviews/G3.md` | sign-off | 0.5 | Sun 10:00Z | 0 | 0 | A1 | todo |

The full schema per node is: id, name, owner, objective, deps, tier, skills, tools, inputs, outputs, acceptance, deadline, status, retry, review (+ est_h, source, optional). It is checked by F1–F8 (10).
