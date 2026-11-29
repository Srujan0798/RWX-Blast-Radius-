# Deterministic Control Plane

## Responsibility

The control plane answers the user's intended four questions: **WHAT** work is required, **WHEN** it may run, **WHO** owns it, and **WHETHER** output is accepted. The language model may propose transitions; deterministic code enforces permitted transitions and ownership.

## State machine

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> READY: contract validated
    READY --> RUNNING: dependencies accepted + resources available
    RUNNING --> VERIFYING: worker returns artifact
    VERIFYING --> ACCEPTED: deterministic checks + reviewer pass
    VERIFYING --> REWORK: fixable failure
    REWORK --> READY: correction task issued
    VERIFYING --> BLOCKED: ambiguity / safety issue
    RUNNING --> FAILED: hard failure or budget exhaustion
    FAILED --> READY: explicit retry authorization
    ACCEPTED --> INTEGRATED: A1 merge approval
    INTEGRATED --> [*]
    BLOCKED --> READY: blocker resolved
```

## Minimum task schema

```yaml
id: RWX-XXX
parent: null
objective: one bounded result
owner: A2
reviewer: A7
status: READY
base_commit: <git-sha>
worktree: <path>
read_scope: [<paths>]
write_scope: [<paths>]
dependencies: []
model_tier: specialist
skills: []
tools_allowlist: [read, grep, test-command]
network: denied
budget:
  max_iterations: 3
  max_retries: 2
  wall_seconds: <bounded>
input_artifacts: []
expected_outputs: []
acceptance:
  commands: []
  required_evidence: []
stop_conditions: []
```

## Determinism requirements

- Stable task IDs and input hashes.
- One owner for each write scope.
- Validated dependency graph (no cycles unless a loop is explicit and bounded).
- Explicit state transitions and timestamps.
- Idempotent task claims and no double execution of the same task attempt.
- Persist commands, tool versions and environment identifiers.
- Human/architect approval for merges, permissions expansion and irreversible operations.
- No hidden retry loops.

## Implementation recommendation

For the buildathon, use a small Python CLI (or shell wrapper) plus SQLite and tracked YAML. Do not introduce a general workflow engine unless the existing environment already uses one and it saves measurable setup time. A single-writer coordinator avoids state races; workers submit artifacts and structured result JSON.

## Event model

Every transition writes an append-only event:
`event_id, occurred_at_utc, task_id, attempt_id, agent_id, event_type, from_state, to_state, repo_sha, artifact_hashes, tool, exit_code, duration_ms, status, redacted_metadata`.

The database may be rebuilt from the Git artifacts and event stream. Never store API secrets, raw credentials, or unredacted private prompt content in the log.
