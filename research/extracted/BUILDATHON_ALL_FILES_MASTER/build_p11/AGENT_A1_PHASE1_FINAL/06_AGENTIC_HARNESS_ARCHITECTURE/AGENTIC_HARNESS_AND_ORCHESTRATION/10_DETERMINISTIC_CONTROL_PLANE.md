# 10 — DETERMINISTIC CONTROL PLANE

P06 FILE 10 | AGENT A1 | 2026-11-21 | Protocol Foundation 9 executed. The control plane answers, for
every unit of work: WHAT is required, WHEN it may execute, WHO owns it, WHAT it depends on, and
WHETHER its output is accepted. Implementation candidate: a small Python controller + `just` + Claude
Code hooks + GitHub Actions - no orchestration framework (evidence: R5 verified every needed mechanism
dependency-free; Temporal/Airflow/Dagster/Prefect rejected with reasons).

## 1. State machine (sprint phases; guards are pure checks, statecharts pattern)

```
[BOOTSTRAP] --g0--> [MEASURE] --g1--> [MAPS] --g2--> [SELECTOR] --g3--> [VALIDATE]
--g4--> [PACKAGE] --g5--> [SUBMIT_LADDER] --g6--> [FREEZE] --> (final entry submitted)
   ^                                                                    |
   +--------------------- failure rollback (g7) -----------------------+
```

| Guard | Pure check (script) | Blocks what |
| --- | --- | --- |
| g0 | smoke checklist green (docker amd64 run, RUN_FLAGS fail-modes, kit make sample, byte-identical rerun, CI green) | anything before T0 completes |
| g1 | replay harness reproduces archived starter baseline (~1210.5 s local reproduction; C-01 logged not averaged) | map work starting on an untrusted harness |
| g2 | map vs full-suite replay miss=0 on sample; MAP CONTRACT frozen | AG-6 (selector) starting |
| g3 | just gate: validity=1 AND miss=0 (sample + mutants) AND CPU <= budget | packaging |
| g4 | package freeze: digest-pinned base, no cache mounts, maps byte-identical in CI, size <= 20 MB, stdout hygiene, derivation-chain review (AG-4) | submission ladder |
| g5 | per-slot: AG-4 sign-off recorded + gate green at submission time | each submission slot |
| g6 | no new work inside last 3 h (D-021); final entry selected by worst-case mutant robustness | new capabilities; late churn |
| g7 | rollback = last miss-free config restored; incident logged | silent continuation on a bad config |

## 2. Event log (append-only JSONL; event-sourcing pattern)

Schema (one JSON object per line):

```json
{"ts":"2026-11-21T14:05:00Z","type":"GATE_RESULT","gate":"g3","task":"T3.2","owner":"AG-6",
 "config":"cfg-014","outcome":"PASS","detail":{"miss":0,"cpu_s":1.8,"validity":1},
 "refs":["BENCHMARK_LEDGER:row-42"]}
```

| Field | Rule |
| --- | --- |
| ts | UTC ISO-8601 |
| type | TASK_CREATED / TASK_ASSIGNED / TASK_STARTED / TOOL_RUN / GATE_RESULT / REVIEW_RECORDED / DECISION_REF / SUBMISSION / INCIDENT / LOOP_ESCALATION / MEMORY_CHECKPOINT |
| gate/task/owner | identifiers matching the task graph and AG IDs |
| outcome | PASS/FAIL/BLOCKED/ESCALATED |
| refs | pointers to artifacts (ledger rows, file paths) - payloads stay small (pointer-not-contents rule) |

Properties: current state is always derivable by replaying the log (crash recovery = resume from last
completed event); the log is committed to git with the tree; EXECUTION_HISTORY.md is the curated
human projection of the same events (dual-write rule at protocol boundaries).

## 3. Agent lifecycle management

| Concern | Mechanism |
| --- | --- |
| Initialization | lane session starts from brief file + tree state (file 09 Section 3) |
| Assignment | orchestrator dispatches contract; TASK_ASSIGNED event |
| Execution | lane worktree; hooks enforce protected paths + phase guards |
| Completion | acceptance predicate passes -> TASK_COMPLETED + artifact refs |
| Failure | retry policy (Section 5) -> LOOP_ESCALATION event -> ladder (file 03 Section 5) |
| Isolation | worktree-per-lane; single-writer; one heavy container at a time |
| Resource allocation | file 07 Section 7 allocator; Docker VM cap; CI overflow |

## 4. Enforcement points (three layers, all verified)

1. IN-SESSION: Claude Code PreToolUse hooks - the only verified mechanism that BLOCKS agent actions
   before execution (exit code 2 or permissionDecision deny); used for protected paths (P01-P05
   directories), phase guards (deny edits while PHASE=frozen), and destructive-command denies.
   Hook caveat encoded in file 12: repo-committed hooks run unreviewed in -p sessions of OTHER
   checkouts; our hooks live only in OUR repo settings.
2. PIPELINE: `just` recipes with once-only dependencies and fixed shell (set shell := ["bash","-uc"]);
   every state-changing step is a recipe (bootstrap, replay, mutants, gate, package, submit).
3. MERGE-TIME: GitHub Actions required status checks on the integration branch (fails -> dependents
   skipped via needs: DAG; concurrency group per lane with cancel-in-progress; workflow_run chaining
   for post-build gates) - tamper-resistant because the agent cannot mark them green.

Division of truth: agents may PROPOSE; only scripts/gates may CONFIRM. No acceptance is recorded
without a machine check or an AG-4 written pass.

## 5. Retry policies (per class)

| Class | Policy |
| --- | --- |
| Scripted gates | no retry - deterministic; a failure is a finding |
| Bounded implementation | max 2 retries with failure logs attached; 3rd -> AG-4 triage |
| Research briefs | 1 split (R-a/R-b) if context overrun; else escalate |
| Council decision | 1 re-draft with adversarial framing if drafts converge on unverified premises; then adjudicate as-is with the uncertainty logged |
| Debugging | 45-minute wall-clock cap, then escalate (file 08 L4) |
| Submission slots | NEVER a retry target: a burned slot is a cost unit; the hook exists to protect it (R-005) |

## 6. Recovery

- Crash/interrupt: replay event log + git status -> resume at last completed event; worktree cleanup
  inspects uncommitted work (verified behavior).
- Bad config discovered post-merge: rollback to last miss-free config (g7); incident event + RISKS
  note; the submission ladder (D-016) keeps a defensible entry already on the board.
- Harness distrust: if the local loop ever disagrees with CI on validity, CI wins (amd64 oracle,
  R-004) and the local lane is re-smoked before reuse.

## 7. Model routing and dependency tracking inside the plane

- Model routing is a plane decision (file 03): the controller records tier/model per task event, so
  token/cost attribution per lane is computable from the log + OTel counters.
- Dependency tracking: the task graph JSON carries deps + artifacts (deps/outs, dvc.yaml-inspired);
  the graph-check recipe validates acyclicity + orphan closure on every edit (file 11 Section 3).

## 8. Observability of the plane itself

Every gate writes GATE_RESULT; every submission writes SUBMISSION with the slot number and the
feedback triplet (simulated s, CPU s, miss count); EXECUTION_HISTORY and this log stay consistent by
dual-write. OTel counters (token/cost/session per lane) complement with volume metrics; GenAI semantic
conventions remain pre-stable ("Development" status, relocated to their own repo) and are NOT cited as
a stable contract (S044).

## 9. What the plane decides (protocol language, now operative)

WHAT: the task graph + E-xx queue. WHEN: guards g0-g6 + loop interlocks (file 08 Section 3).
WHO: ownership matrix (file 04 Section 4). DEPENDS: task graph deps + map-contract freeze point.
ACCEPTED: acceptance predicates + AG-4 passes + CI required checks - never an agent's self-report.
