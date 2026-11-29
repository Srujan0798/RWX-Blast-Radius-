# RWX Blast Radius — Deterministic Control Plane

**Protocol:** P06 — Foundation 9
**Date:** 2026-11-21

---

## 1. Purpose

The deterministic control plane ensures that the development system operates predictably, safely, and accountably. It governs what work is required, when it can execute, who owns it, what it depends on, and whether its output is accepted.

---

## 2. State Machine Architecture

The project operates as a finite state machine with defined phases, transitions, and guards.

### States

| State | Description | Entry Guard | Exit Guard |
|---|---|---|---|
| INIT | Project initialization; dossier setup | — | P01 complete |
| INTEL | Intelligence collection (P01–P06) | P01 complete | All P01–P06 complete |
| BUILD_MAPS | Build-time map construction | INTEL complete | All maps built and validated |
| DEV_SELECTOR | Selector algorithm development | BUILD_MAPS started | Selector passes unit tests |
| INTEGRATE | Integration of maps + selector + Docker | DEV_SELECTOR complete | Docker build succeeds |
| VALIDATE | Validation on sample set | INTEGRATE complete | Zero misses on sample set |
| OPTIMIZE | Score optimization | VALIDATE complete | Score < 150s on sample set |
| SUBMIT | Competition submission | OPTIMIZE complete | Submission accepted |
| POST_MORTEM | Analysis and documentation | SUBMIT complete | — |

### Transitions

```
INIT → INTEL → BUILD_MAPS → DEV_SELECTOR → INTEGRATE → VALIDATE → OPTIMIZE → SUBMIT → POST_MORTEM
```

### Guards
Each transition requires:
1. All tasks in current phase complete
2. Acceptance criteria met
3. A1 approval
4. No critical risks active
5. Time budget allows

---

## 3. Event-Driven Task Orchestration

### Event Types

| Event | Triggered By | Handled By | Action |
|---|---|---|---|
| TASK_CREATED | A1 assigns task | Task queue | Add task with status PENDING |
| TASK_STARTED | Agent begins work | Task queue | Update status to ACTIVE |
| TASK_COMPLETED | Agent finishes | A1 + reviewer | Queue for validation |
| TASK_FAILED | Agent reports failure | A1 | Trigger recovery protocol |
| TASK_BLOCKED | Dependency not met | A1 | Update status, notify blocker owner |
| VALIDATION_PASSED | A7 or automation | A1 | Mark task complete, trigger dependents |
| VALIDATION_FAILED | A7 or automation | A1 | Return to agent with feedback |
| EXPERIMENT_COMPLETE | A5 finishes | A1 + A6 | Evaluate go/no-go decision |
| BUILD_SUCCESS | A3 reports | A7 | Trigger validation |
| BUILD_FAILURE | A3 reports | A1 + A3 | Trigger recovery |
| SUBMISSION_RESULT | Competition response | A1 | Update strategy if needed |
| RISK_TRIGGERED | A7 detects | A1 | Assess impact, trigger mitigation |
| DECISION_REQUIRED | Any agent | A1 | Convene council if needed |

### Event Log
All events are logged in EXECUTION_HISTORY.md with:
- Timestamp
- Event type
- Triggering agent
- Affected task(s)
- Action taken
- Result

---

## 4. Agent Lifecycle Management

### Lifecycle States

| State | Description | Transition To |
|---|---|---|
| IDLE | Agent has no active task | ACTIVE (on assignment) |
| ACTIVE | Agent executing assigned task | COMPLETING or BLOCKED |
| BLOCKED | Agent waiting for dependency | ACTIVE (when unblocked) |
| COMPLETING | Agent finished, awaiting validation | VALIDATED or FAILED |
| VALIDATED | Task accepted | IDLE |
| FAILED | Task rejected or failed | ACTIVE (on retry) or ESCALATED |
| ESCALATED | Failure requires A1 intervention | RESOLVED or ABANDONED |

### Lifecycle Rules
1. An agent can only have one ACTIVE task at a time
2. BLOCKED agents must report blocker to A1 within 15 minutes
3. FAILED tasks must be retried or escalated within 30 minutes
4. ESCALATED tasks must be resolved by A1 within 1 hour
5. Agents in IDLE state are available for new assignments

---

## 5. Model Routing and Selection

### Routing Decision Table

| Condition | Primary Model | Fallback | Escalation |
|---|---|---|---|
| Architecture decision, >10s score impact | Claude 4 Opus | Claude 4 Sonnet | A1 decides |
| Algorithm design, safety-critical | Claude 4 Opus | Claude 4 Sonnet | A1 + A2 |
| Python AST/graph implementation | Claude 4 Sonnet | Claude 4 Opus | A4 requests |
| Docker/build configuration | Claude 4 Sonnet | Claude 4 Opus | A3 requests |
| Benchmark/experiment execution | Claude 4 Sonnet | Script | A5 decides |
| Validation and compliance | Claude 4 Sonnet | Claude 4 Opus | A7 requests |
| Mechanical/scripted task | Script | Claude 4 Haiku | N/A |

### Routing Enforcement
- A1 specifies model tier in task assignment
- Agent may request model change with justification
- A1 approves or denies model change requests
- Default model for unassigned tasks: Claude 4 Sonnet

---

## 6. Retry Policies

| Task Type | Max Retries | Backoff Strategy | Escalation After |
|---|---|---|---|
| Build task (Docker) | 3 | Immediate retry, then 5min, then 10min | 3 failures → A3 + A1 |
| Map construction | 2 | Immediate retry, then 10min | 2 failures → A4 + A1 |
| Selector implementation | 2 | Immediate retry, then 5min | 2 failures → A6 + A1 |
| Validation | 3 | Immediate retry | 3 failures → A7 + A1 |
| Experiment | 2 | Immediate retry, then 10min | 2 failures → A5 + A1 |
| Submission | 2 | 1 hour between attempts | 2 failures → A1 + A3 |

---

## 7. Recovery Protocols

### Recovery Level 1: Agent Self-Recovery
**Trigger:** Task fails but agent understands the issue
**Actions:**
1. Agent documents failure and root cause hypothesis
2. Agent implements fix
3. Agent re-runs validation
4. If successful: report completion
5. If unsuccessful: escalate to Level 2

### Recovery Level 2: Peer Review Recovery
**Trigger:** Agent cannot self-recover or validation repeatedly fails
**Actions:**
1. A1 assigns peer reviewer (domain expert agent)
2. Peer reviewer analyzes failure and proposes fix
3. Original agent or peer implements fix
4. Re-validate
5. If successful: report completion
6. If unsuccessful: escalate to Level 3

### Recovery Level 3: Architecture Review Recovery
**Trigger:** Failure indicates architectural or algorithmic flaw
**Actions:**
1. A1 convenes council (A2 + relevant domain agent + A6)
2. Council analyzes root cause and proposes architectural fix
3. A1 approves fix approach
4. Implementing agent applies fix
5. Full re-validation
6. If successful: document lesson learned
7. If unsuccessful: consider pivot or scope reduction

---

## 8. Permission and Approval Model

### Approval Levels

| Level | Action | Approver | Documentation |
|---|---|---|---|
| L0 (Automatic) | Read files, run non-destructive commands | None | Log only |
| L1 (Agent) | Write code, edit files in owned domain | Owning agent | Commit message |
| L2 (A1) | Modify shared architecture, change decisions | A1 | DECISIONS.md update |
| L3 (Council) | Change core algorithm, safety strategy | A1 + A2 + A6 | DECISIONS.md with rationale |
| L4 (Submission) | Submit to competition | A1 | Final checklist complete |

### Protected Operations
The following operations require explicit approval:
- Modifying DECISIONS.md, RISKS.md, or MANIFEST.json
- Changing the core selection algorithm
- Adding or removing map layers
- Modifying risk stratification thresholds after calibration
- Submitting to competition
- Changing Docker build configuration significantly
- Adding external dependencies

---

## 9. Observability and Logging

### Log Levels

| Level | Description | Examples |
|---|---|---|
| DEBUG | Detailed execution traces | Tool call parameters, intermediate values |
| INFO | Normal operation events | Task started, task completed, validation passed |
| WARN | Potential issues | Retry triggered, context pressure, slow operation |
| ERROR | Failures requiring action | Build failure, validation failure, crash |
| CRITICAL | System-threatening issues | Data loss, rule violation, submission failure |

### Log Destinations
- EXECUTION_HISTORY.md: Major events and protocol completions
- Task-specific logs: In task output directories
- Git commits: All file changes with messages
- Claude Code session history: Tool calls and responses

### Metrics Collection
- Task completion rate
- First-pass correctness rate
- Average task cycle time
- Escalation rate
- Build time trends
- Sample set score trends
- Leaderboard position tracking

---

## 10. Determinism Guarantees

### For the Product (RWX Submission)
1. Selector uses only Python standard library
2. No randomness, no time-dependent behavior
3. Same inputs always produce same outputs
4. Maps are static JSON files (not generated at runtime)
5. Algorithm is deterministic (no heuristics with random tie-breaking)

### For the Development Process
1. Task assignments are recorded in task queue
2. All outputs are saved to files
3. All decisions are recorded in DECISIONS.md
4. All changes are committed to git
5. Build process is scripted and reproducible
6. Experiments are documented with exact configurations
