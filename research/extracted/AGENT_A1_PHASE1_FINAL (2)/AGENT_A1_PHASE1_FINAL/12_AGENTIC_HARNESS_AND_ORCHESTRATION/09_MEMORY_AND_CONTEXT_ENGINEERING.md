# Memory and Context Engineering

## Source-of-truth hierarchy

1. Official competition rules and pinned starter/scorer files.
2. Git commit history and tracked project documents.
3. Versioned decisions, requirements and task contracts.
4. SQLite task/run/attempt state and JSONL event history.
5. Agent-local working memory and conversation summaries.

Agent memory is a cache and convenience layer, never the authority for competition requirements or project truth.

## Recommended storage

| Store | Content | Writer | Durability / controls |
|---|---|---|---|
| Git Markdown | Architecture, requirements, ADRs, risk register, skill activation policy | A1 / designated doc owner | Reviewed commits; history preserved |
| Git YAML/JSON | Task templates, skill lock, tool registry, runtime config | A1 only for canonical files | Schema validation; versioned |
| SQLite | Tasks, dependencies, agent runs, attempts, event pointers, benchmark metadata | Single orchestrator writer | Transactions, migrations, backups |
| JSONL | Append-only tool/task/test/benchmark events | Agent-specific log writer or orchestrator | Per-run files; redact secrets; immutable once closed |
| Agent memory | Short-lived project notes and learned tool quirks | One agent/profile owner | Not shared mutable canonical state |
| Vector/graph retrieval | Optional search over long research or docs | Only if retrieval bottleneck proved | P2/P3; source chunks and citations must be preserved |

## Why not shared agent memory?

Hermes docs describe bounded files injected as a frozen snapshot at session start and warn against two agent processes sharing one Hermes home because automatic memory writes can contaminate one another. Therefore, if Hermes is trialed, each concurrently operating agent gets a distinct profile/home. Shared knowledge crosses through reviewed Git artifacts, not a shared memory file.

Other coding agents may have different memory semantics. Record host-specific behavior and never assume cross-session writes are immediately visible.

## Context assembly protocol

At task start, load only:
- one stable root instruction file (`AGENTS.md` or host equivalent);
- current task contract;
- interface/spec files needed by task;
- relevant source files and small diffs;
- selected skills (on demand);
- latest accepted ADRs affecting the scope;
- current tests and command.

Avoid injecting the full history, all 30 skill descriptions, all papers or all agent logs.

## Context compaction and recovery

Before compaction/session handoff, write:
- current task ID and state;
- branch/worktree and base SHA;
- files changed;
- last command and exact output location;
- tests pass/fail;
- unresolved blocker;
- next single action;
- artifacts and hashes.

A new agent must be able to resume from this compact, versioned handoff without relying on the previous model's memory.
