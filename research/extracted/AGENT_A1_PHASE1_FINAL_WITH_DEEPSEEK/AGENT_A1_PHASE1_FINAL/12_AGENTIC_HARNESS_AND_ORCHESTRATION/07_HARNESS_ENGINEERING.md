# Harness Engineering — Recommended RWX Development Harness

## Definition

The harness is the controlled execution environment around an AI worker: it sets context, tools, permissions, workspace, budget, observation, validation and stop conditions. It is not synonymous with the model, prompt, or multi-agent framework.

## Minimal harness contract

1. **Initialize:** load repository rules, current task state and only relevant skill(s).
2. **Constrain:** select worktree, file ownership, allowed commands, write scope and network policy.
3. **Plan:** request a bounded plan with expected files and tests.
4. **Execute:** run tool calls and capture command exit code/stdout/stderr metadata.
5. **Observe:** record diff, tests, time, CPU/memory where useful, and tool failures.
6. **Verify:** execute deterministic acceptance checks independent of the worker's statement.
7. **Review:** read-only reviewer inspects changed files and risks.
8. **Commit/rollback:** preserve accepted commit or revert rejected worktree.
9. **Update state:** task status, artifact hash and evidence ledger.

## Harness comparisons

| Design pattern | Best documented example(s) | Reuse for RWX | Do not copy blindly |
|---|---|---|---|
| Per-task custom context/tool permissions | Claude Code subagents | Role-scoped agents, read-only Explore/Review agents, custom specialist descriptions | Too many agents add token/usage cost; one context per trivial task not justified |
| Lifecycle hooks around tool calls | Claude Code, Hermes, Grok Build | Pre-tool policy, post-edit tests, stop gate and trace capture | Hooks differ by host and do not automatically create a secure sandbox |
| Worktree-isolated parallel agents | Grok Build worktrees; Git native worktrees as general mechanism | Independent modules can be edited simultaneously without overwriting same files | Worktree isolation does not solve semantic integration or shared-resource contention |
| On-demand skills / progressive disclosure | Claude Code, Hermes, Grok Build | Load TDD/debug/review skill only for a matching task | Loading all 30 skills increases noise and conflicts |
| Plugin-composed runtime | DeepSeek Harness / Cordis; Hermes plugins | Learn modular capability boundaries and replaceable tools | Building a new plugin runtime now would be costly; DSH is preview |
| Persistent memory + session search | Hermes; other hosts have their own mechanisms | Durable lessons across work sessions | Memory is not source of truth; shared mutable memory creates conflicts |
| Headless machine-readable execution | Grok Build | Optional scripted bounded tasks and JSON result capture | Headless does not imply deterministic, permission-safe or free execution |

## Hooks that are worth having

P0 hooks or external scripts:
- before any write: check task ownership and worktree ID;
- after file edits: run fast syntax/lint/unit tests for owned component;
- before completion: verify acceptance artifacts and tests;
- before merge: full regression, output contract and compliance checks;
- after run: append redacted event record and record hashes.

If the active harness cannot provide suitable hooks, a wrapper script and CI gate are preferable to switching frameworks.

## Bounded-loop policy

- Maximum 3 plan/execute/review iterations for a bounded task before escalation.
- Maximum 2 automated retries for transient command/tool failures; no retry for deterministic test failures without a changed patch.
- A model cannot increase its own budget, expand its permissions or merge its own work.
- A timeout, repeated test failure, interface change or scope drift blocks completion.
- Stop when the acceptance test passes and reviewer has no blocking finding.

## Tool output and context

Send agents focused inputs, not the whole repository. Put large logs and search results in the worktree/report and return a short structured summary with paths. Persist evidence and diffs; do not rely on a compressed chat transcript to reconstruct state.
