# Development-Time Architecture

## Recommended architecture

```mermaid
flowchart TB
    H[Human team owner] --> C[Chief architect / control plane]
    C --> L[Git + task registry + SQLite + JSONL]
    C --> M[Independent model council]
    C --> O[Primary coding harness]
    O --> SUB[Scoped subagents]
    SUB --> SK[On-demand skill registry]
    SUB --> TO[Allowlisted tools / optional MCP]
    SUB --> WT[Isolated Git worktrees]
    WT --> RUN[Build / tests / profiler / scorer]
    RUN --> OBS[Run manifests + traces]
    OBS --> RV[Read-only verifier / red team]
    RV --> C
    C --> INT[Approved integration branch]
```

## Operating choice

- One primary coding host owns interactive implementation and tool loops.
- Other models are called as independent reviewers/researchers through their own controlled session/API route.
- Do not give two harnesses write access to the same checkout.
- Agents communicate through task contracts, Git artifacts and structured reports—not shared unversioned chat memory.
- One orchestrator owns task state and integration branch.

## Work allocation by phase

### Before product code
- A1 checks P02/P03 constraints and signs off architecture.
- A5 retrieves research and cites original papers.
- A2/A3 prepare static-analysis/graph design with no starter modifications.
- A4 defines safety/selection acceptance tests.
- A6 prepares reproducible test/build harness from official instructions.
- A7 challenges assumptions and forbidden information leakage.

### During implementation
- A2/A3/A4/A6 own separate interfaces and worktrees.
- A5 maintains research-to-experiment mapping and is read-only over code.
- A7 reviews diffs and tests independently.
- A1 resolves interfaces, prioritizes, and merges.

## Skill/tool activation

Skills are attached to task type, not every agent. Load TDD for implementation, debugging for reproducible failures, codebase mapping for repository exploration, review for diffs, and benchmark procedures for measurement. No design/video/marketing skill is needed for the RWX submission.

## Model council protocol

For major decisions:
1. Create a short decision brief with hard constraints.
2. Ask two/three models independently for alternatives and failure cases.
3. Do not show their conclusions to one another initially.
4. Compare assumptions and predicted tests.
5. Ask a separate adversarial reviewer to attack the leading hypothesis.
6. Resolve by official rule, source inspection or controlled experiment.
7. Record the final decision and rationale.

## Context and storage

Git is the durable source of truth; SQLite is the operational index; JSONL records execution. Skills are versioned and loaded on demand. Memory systems may retrieve older facts but cannot overwrite canonical records.
