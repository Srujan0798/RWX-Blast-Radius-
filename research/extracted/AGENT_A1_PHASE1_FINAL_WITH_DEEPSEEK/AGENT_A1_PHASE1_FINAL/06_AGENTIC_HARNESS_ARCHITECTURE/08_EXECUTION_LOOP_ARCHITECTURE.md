# Execution Loop Architecture

## Master closed loop

```mermaid
flowchart TD
    O[Observe canonical project state] --> G{Objective exists?}
    G -- No --> STOP[Stop / request human priority]
    G -- Yes --> D[Decompose into bounded tasks]
    D --> DAG[Resolve dependency DAG and resource constraints]
    DAG --> A[Assign owner, reviewer, model and skill]
    A --> W[Execute in isolated workspace]
    W --> T[Run deterministic acceptance checks]
    T --> R[Independent review / red-team]
    R --> Q{Accepted?}
    Q -- Yes --> I[Integrate via central authority]
    I --> U[Update state, hashes, evidence and metrics]
    U --> O
    Q -- No --> F{Retry budget remains?}
    F -- Yes --> C[Create focused correction task]
    C --> W
    F -- No --> E[Escalate / block / rollback]
```

## Named loops

| Loop | Trigger | Work | Stop condition | Required record |
|---|---|---|---|---|
| Research | Open question or design uncertainty | Retrieve paper/docs, check primary source, compare, extract hypothesis | Claim supported or marked unknown | Citation + evidence label + transfer question |
| Architecture | Interface/scoring decision | Build alternatives, constraints and failure cases | Decision accepted or experiment requested | ADR with alternatives and rationale |
| Coding | Accepted task contract | Implement one bounded scope | Acceptance tests pass; scope unchanged | Commit, diff, tests |
| Debugging | Reproducible failure | Minimize, diagnose, fix one cause, rerun | Reproducer passes and regression suite passes | Root-cause report |
| Performance | Correctness gate passes | Pinned benchmark, profiler, compare score components | Improvement reproducible or no benefit | Run manifest and metrics |
| Review | Worker proposes artifact | Read-only check against spec, safety and interfaces | No blocker, or findings assigned | Review checklist |
| Integration | Reviewed worktree ready | Merge, resolve, run integrated suite | Main branch green and scorer valid | Merge commit and run IDs |

## Control values

- Iterations per bounded task: 3 maximum before senior escalation.
- Retry transient process/tool failure: up to 2 times.
- Retry a deterministic test failure only after a new diff or changed environment has been recorded.
- No self-generated work expansion without a new task ID and authority approval.
- Any unverified score claim is rejected.

## Observability events

`task_created`, `task_ready`, `agent_started`, `tool_called`, `tool_failed`, `artifact_written`, `tests_started`, `tests_finished`, `review_passed`, `review_failed`, `merge_attempted`, `merge_accepted`, `rollback`, `budget_exhausted`, `task_blocked`.

Every event carries a run/task/agent ID, timestamp, state transition, repo SHA, input/output artifact hashes and redacted metrics. Keep prompts, credentials and private data out of event attributes by default.
