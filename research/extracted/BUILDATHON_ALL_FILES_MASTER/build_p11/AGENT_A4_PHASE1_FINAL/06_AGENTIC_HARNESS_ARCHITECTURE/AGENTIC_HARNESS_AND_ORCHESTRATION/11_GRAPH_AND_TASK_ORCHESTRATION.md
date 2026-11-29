# 11 — GRAPH AND TASK ORCHESTRATION

P06 FILE 11 | AGENT A1 | 2026-11-21 | Protocol Section 10 executed: the unified project task graph with
its 16-field task record, dependency resolution, parallel execution, conditional branches, dynamic task
generation, priorities, critical path, bottlenecks - and the graph-engine-vs-queue verdict.

## 1. Task record (16 fields; protocol Section 10 requirement)

| # | Field | Example (T3.2) |
| --- | --- | --- |
| 1 | task_id | T3.2 |
| 2 | name | selector decision path v1 |
| 3 | owner | AG-6 |
| 4 | objective | parse -> changed files -> closure -> no-op detect -> k-sweep -> emit passes just gate |
| 5 | dependencies | T2.1 (map contract frozen), T1.1 (harness trusted) |
| 6 | required_model_tier | standard |
| 7 | required_skills | Superpowers, Ponytail |
| 8 | required_tools | uv venv, kit score.py, pytest |
| 9 | input | maps (G2/G1/G5), P02 output contract, E-xx spec |
| 10 | output | selector.py + packing code + CPU profile |
| 11 | acceptance_criteria | just gate: validity=1 AND miss=0 (sample+mutants) AND CPU <= budget |
| 12 | deadline | T3 end (hour 9) |
| 13 | status | pending / in_progress / blocked / done / rejected |
| 14 | retry_policy | 2 retries with logs, then AG-4 (file 10 Section 5) |
| 15 | review_requirement | AG-4 pass on gated artifacts |
| 16 | events_ref | JSONL event ids |

## 2. Graph structure

- NODES = tasks (record above) + GATES (g0-g6, file 10) + MILESTONES (T0..T6 boundaries, defensible
  submission, freeze).
- EDGES = depends_on (hard, blocks scheduling), feeds (soft: artifact handoff), gates (task must pass
  g-x to enter state S), review_of.
- REPRESENTATION: task_graph.json in the dossier tree (versioned with the repo); rendered view lives
  in TASK_GRAPH.md (AG-2 owner). Schema mirrors the task record 1:1.
- The eight dev-time candidate graphs from P04/P06 (master project DAG, delegation, research deps,
  engineering tasks, repo deps, test deps, skill/tool relations, evaluation) COLLAPSE into this one
  graph + the ownership matrix + ledger refs: at seven-agent scale, separate graph stores would be
  duplication, not engineering (protocol's anti-unnecessary-abstraction rule).

## 3. Dependency resolution and cycle detection

- Scheduling = topological order over depends_on edges, then priority, then lane availability
  (stdlib graphlib.TopologicalSorter or a 30-line equivalent - verified standard mechanics; Tarjan SCC
  already verified P05 for cycle reporting).
- `just graph-check` runs on every edit: (a) acyclicity, (b) every dependency id exists, (c) every
  task has owner+acceptance+deadline (16-field completeness), (d) no task outside a phase.
- Failure propagation: a failed task marks downstream depends_on tasks blocked (state propagation
  through the event log, not memory); feeds edges never block - they carry artifact refs only.

## 4. Parallel execution and lane availability

- Parallel lanes: AG-3 || AG-5 || AG-7 from T0; AG-6 after g2 (map contract frozen) - carried from
  P04 and unchanged by P06 evidence.
- Binding constraint is the MacBook allocator (file 07 Section 7), NOT platform limits (verified
  platform ceilings: 20 concurrent subagents / depth 3 - far above need).
- Concurrency groups: one CI run per lane (cancel-in-progress) keeps the CI lane single-flight
  (verified mechanics, S046).

## 5. Conditional branches and dynamic task generation

- Conditional branches are encoded as gate-guarded state transitions (file 10 Section 1), not
  graph-side conditionals: e.g., g3 FAIL -> loop L4 (debugging) branch; g4 derivation-chain review
  FAIL -> RULE_PROVENANCE remediation branch.
- Dynamic generation: the E-xx experiment queue (P05 file 16) is the sanctioned generator - each
  executed experiment may append follow-up tasks (max depth 1: an experiment spawns at most one
  follow-up task; more requires an AG-2 graph edit). Unplanned work discovered mid-lane becomes an
  E-xx/T-xx proposal, never an unauthorized task.

## 6. Priority scheduling and critical path

- Priority classes: (P0) submission-path tasks (replay harness, maps, selector, gate, package,
  ladder) - always first; (P1) evidence tasks that unlock P0 decisions (calibration corpus, mutant
  kinds); (P2) refinements; (P3) deferred (file 16).
- Critical path: T0 bootstrap -> T1 harness trust -> T2 map contract freeze -> T3 selector v1 ->
  g3 gates -> T4 refinements -> T5 mutant robustness -> defensible submission (target <= hour 23) ->
  final entry (~hours 26-27, R-019 margin). The path is LENGTHENED by nothing in this dossier: every
  P06 mechanism (hooks, registry, loops) runs inside existing timeboxes (file 17).
- Integration bottleneck: the single merge lane (orchestrator) and the single Docker lane - both are
  serialized by design; the mitigation is small, gate-clean merges (L7) rather than wider pipes.

## 7. Agent availability and reassignment

- Availability is recorded in the event log (TASK_ASSIGNED/STARTED/COMPLETED); a blocked owner
  (two failed retries) triggers reassignment per file 03 Section 5 - the task moves UP a tier with
  logs attached, never sideways to an equally-loaded lane.
- If a lane is unavailable (quota, illness-class outage), its P0 tasks fall to the orchestrator with
  the same contracts; P1/P2 tasks wait.

## 8. Execution observability (graph-side)

- TASK_CREATED/ASSIGNED/STARTED/COMPLETED + GATE_RESULT events give the live projection; TASK_GRAPH.md
  is refreshed at phase boundaries; OTel per-lane counters give volume (tokens/cost/sessions).
- The plane answers "is the sprint healthy?" from the log: open P0 tasks count, blocked count, gates
  failed in last 2 h, submission slots remaining vs plan.

## 9. Verdict: graph engine vs simple task queue

A simple task queue + JSON DAG + topological sort + guards is SUFFICIENT (R5 verified every needed
mechanism dependency-free). Rejected for this sprint: LangGraph (idea reference only - checkpoint/interrupt
concepts adopted at design level), Temporal (durable execution without its server is exactly our JSONL
replay), Airflow/Dagster/Prefect (data-platform overkill, P04 verdict re-verified), DVC (deps/outs stage
format borrowed as a schema idea only). Revisit triggers: multi-machine lanes, retry-with-backoff
semantics beyond the 10-line shell loop, or fan-out research beyond depth 2 (file 18 OQ list).
