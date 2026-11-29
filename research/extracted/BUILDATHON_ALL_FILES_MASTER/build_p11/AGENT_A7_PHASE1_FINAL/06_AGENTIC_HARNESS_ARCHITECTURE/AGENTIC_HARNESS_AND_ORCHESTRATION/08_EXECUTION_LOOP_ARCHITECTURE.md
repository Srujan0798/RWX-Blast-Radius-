# 08 — EXECUTION LOOP ARCHITECTURE

P06 FILE 08 | AGENT A1 | 2026-11-21 | Protocol Section 7 executed: the master 14-step lifecycle plus the
eight specialized loops, each with start/stop conditions, iteration caps, artifacts and owners. Design
rule: every loop is BOUNDED - uncontrolled recursive agent invocation is prohibited (protocol language)
and unbounded loops are evidence-linked to failure (MAST: premature termination and incomplete
verification are dominant failure modes, arXiv 2503.13657).

## 1. Master lifecycle (the Section 7 14 steps, bound to machinery)

| Step | Binding |
| --- | --- |
| 1. Observe project state | dossier + git status + ledger tails + MANIFEST (single source of truth) |
| 2. Identify outstanding objective | TASK_GRAPH.md open tasks + E-xx experiment queue |
| 3. Decompose the task | delegation contract (file 04 Section 2) |
| 4. Build/update task DAG | task-graph JSON edit + cycle/orphan check (`just graph-check`) |
| 5. Assign responsibility | owner per ownership matrix (file 04 Section 4) |
| 6. Select the correct model | file 03 routing procedure |
| 7. Load relevant skills/tools | activation conditions (file 05) + agent frontmatter |
| 8. Execute the task | lane worktree session or scripted batch |
| 9. Capture outputs and traces | stream-json capture + event log append |
| 10. Run acceptance tests | the task's predicate: script gate or AG-4 criterion |
| 11. Review the result | AG-4 for gated artifacts; automated scans otherwise |
| 12. Update memory and state | ledger rows + dossier edits + memory checkpoint |
| 13. Refine the next task | playbook bump only on evidence (file 07 Section 5) |
| 14. Escalate or recover on failure | file 03 Section 5 ladder; event-log replay for recovery |

## 2. The eight loops (start -> stop, caps, artifacts)

### L1 — Research loop (AG-3)
- START: an open question (Q-xx / UQ-xx) or an unverified pointer enters the graph.
- STEPS: register source -> fetch ORIGINAL (not summaries) -> extract mechanism + evidence class ->
  propose hypothesis (H-xx) + E-xx experiment, or reject with reason.
- STOP: hypothesis registered or rejection logged. CAP: one investigation = one subagent brief; if
  context overruns, split R-a/R-b (P05 precedent). Artifact: bibliography/register rows + section file.

### L2 — Coding loop (AG-5/AG-6/AG-7)
- START: a task whose acceptance predicate is checkable.
- STEPS: implement in lane worktree -> run task-local checks (TDD per Superpowers procedure) ->
  request review.
- STOP: acceptance predicate passes AND AG-4 review recorded (gated artifacts). CAP: 2 retries with
  failure logs; third failure escalates (no silent rewrites). Artifact: code + tests + ledger row.

### L3 — Testing loop (AG-6/AG-7)
- START: new/changed decision-path code.
- STEPS: unit tests -> sample replay (30 commits) -> mutant replay (~50 synthetic patches) ->
  per-kind miss breakdown.
- STOP: miss=0 on BOTH sets, or a classified failure is logged and the config is rejected. CAP: one
  full loop per candidate config; no config re-runs without a change. Artifact: BENCHMARK_LEDGER row.

### L4 — Debugging loop (AG-7 + premium pass)
- START: a gate failure or parity anomaly (e.g., C-01 drift class).
- STEPS: reproduce by script -> isolate (one variable per run) -> hypothesis -> fix -> re-run FULL
  L3 for the touched config.
- STOP: reproduced-and-fixed with green gates, or classified as environment/parity with mitigation
  logged. CAP: 45 minutes wall-clock per bug before escalation (sprint clock rule). Artifact:
  failure log + fix commit + ledger row.

### L5 — Performance loop (AG-6/AG-7)
- START: CPU budget pressure measured (py-spy/cProfile shows decision path above envelope).
- STEPS: profile -> single change (lazy map load, data-structure swap, no-subprocess refactor) ->
  replay A/B -> keep or revert.
- STOP: decision CPU within budget with recall unchanged. CAP: one change per cycle (attribution
  discipline). Artifact: profile archive + before/after ledger rows.

### L6 — Architecture review loop (AG-1 + AG-4)
- START: a contract change proposal, or T4 phase boundary.
- STEPS: impact scan over task graph -> objection round -> DECISIONS entry.
- STOP: entry appended or proposal rejected. CAP: one review per proposal. Artifact: decision record.

### L7 — Integration loop (orchestrator)
- START: lane worktree passes its gates.
- STEPS: merge to integration branch via required checks -> manifest regen + quality gate -> task
  graph update.
- STOP: integration green. CAP: n/a (event-driven). Artifact: merged commit + gate outputs.

### L8 — Adversarial verification loop (AG-4; council where stakes are total-loss)
- START: before any submission (P10 red-team) and at policy decisions.
- STEPS: attack the artifact (recall holes, banned-table boundary, stdout hygiene, determinism,
  unseen kinds) -> findings classified -> conservative fix or documented acceptance.
- STOP: no open objection. CAP: one full pass per candidate; council only for the four designated
  decision classes (file 02 Mode 1). Artifact: red-team report (P10 input).

## 3. Loop interlocks (what may and may not recurse)

1. Loops call LOOPS only downward (master lifecycle may trigger L1-L8; loops never re-enter the
   master lifecycle).
2. No agent spawns subagents beyond depth 1 for execution work (platform depth cap is 3; our rule is
   stricter: depth 1 default, depth 2 requires orchestrator approval for research fan-out).
3. A loop that hits its cap escalates and logs - it never widens its own budget.
4. Council sessions (Mode 1) are NOT a loop - they are scheduled events (4-6 total) with entry/exit
   criteria; convening requires an agenda + decision class from file 02.
5. Wall-clock interlock: any loop active past its cap during T5/T6 (freeze/submission ladder) is
   interrupted by the orchestrator - freeze policy (file 17) outranks loop completion.

## 4. Loop-to-phase map (ties to file 17 blueprint)

| Phase (P04 T-boxes) | Active loops | Inactive |
| --- | --- | --- |
| T0 bootstrap | L2 (scaffold) | - |
| T1 measurement | L3 first cycle (starter baseline) | - |
| T2 maps | L1 (map-contract citations), L2 (map scripts), L3 (map vs replay) | L5 |
| T3 selector v1 | L2, L3, L5 (CPU profile first pass) | - |
| T4 refinements | L5, L6 (council #2/#3), L3 after each change | L1 |
| T5 adversarial + freeze | L8, L4, L6 | L2 new features (frozen) |
| T6 submission ladder | L7, L8 final entry check | L1-L5 (fixes only, full L3 each) |
