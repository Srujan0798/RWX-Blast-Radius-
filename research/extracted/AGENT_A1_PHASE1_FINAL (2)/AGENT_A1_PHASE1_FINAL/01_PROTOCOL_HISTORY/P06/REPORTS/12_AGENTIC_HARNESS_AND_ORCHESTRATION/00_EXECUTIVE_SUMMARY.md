# P06 — Executive Summary

**Agent:** AGENT_01 — Independent Competition Selector & Strategic Analyst  
**Target:** RWX — Blast Radius only  
**Protocol:** P06 — Agentic Ecosystem, Harness Engineering & Autonomous Development Architecture  
**Status:** Online architecture research complete; no framework installed and no RWX product built.

## Decision

Use **one primary coding harness already available to the team**, supported by a **small repository-local deterministic control plane**. Do not operate Hermes, DeepSeek Harness, Grok Build and Claude Code as four competing project orchestrators.

Recommended operating composition:

1. **Primary coding host:** Prefer the currently operational Claude Code environment if it is already configured for the team. It offers explicit scoped subagents, skills loaded on demand, hooks, MCP and tool permission rules. If unavailable, use the existing host that supports isolated worktrees, subagents, lifecycle hooks and permission controls. Do not lose time switching tools solely for feature parity.
2. **Independent model council:** Claude, GPT, Kimi or other actually accessible models are invoked for high-value decisions and adversarial reviews. Their outputs are evidence-bearing proposals, not authority to alter canonical state.
3. **Hermes Agent:** Study as a cross-provider agent runtime with persistent memory, toolsets, skills, plugins and delegation. Use as an optional research/automation environment, not as a shared-memory writer for every worker. Its docs explicitly caution against multiple agent processes sharing one Hermes home.
4. **Grok Build:** Strong candidate alternative/secondary coding CLI where access is available. Its documented worktrees, subagents, skills, hooks, MCP, headless mode, permission controls and sandbox are useful. Its sandbox is documented as off by default; permission approval and sandbox isolation are separate controls.
5. **DeepSeek Harness:** Study its Cordis plugin-first architecture and agent/subagent seams. Do not make it the core buildathon harness while the official site still describes public preview and evolving plugins/APIs.
6. **Control plane:** Versioned Markdown/YAML/JSON contracts + SQLite run/task index + append-only JSONL event log + Git branches/worktrees. Keep this deliberately small.

## Nine-part operating architecture

The seven core modes and two foundations are retained:

- Council of Kangs: diverse independent model analysis.
- Hierarchical multi-agent orchestration: chief architect, specialists, execution workers and verifiers.
- Research-paper integration: papers become hypotheses, experiments and engineering tasks.
- Skills/plugins/tools: on-demand, version-pinned and permission-scoped.
- Harness/loop engineering: bounded observe-plan-execute-test-review loops.
- Graph engineering: DAG for task dependencies; product dependency/test graph only where justified by P05 research and P02 rules.
- Dual-layer integration: development infrastructure stays outside the product; only deterministic permitted algorithmic components cross into the RWX artifact.
- Memory/state: Git-backed source of truth; SQLite/JSONL for structured execution state.
- Deterministic control: explicit state machine, ownership, retry ceilings, integration gates and rollback.

## Immediate P0 operating design

- One canonical repository and integration branch.
- One authoritative project-state file and decision ledger.
- One task registry with IDs, owners, dependencies, acceptance tests and budgets.
- Separate worktree/branch for each parallel code-owning workstream.
- Read-only research/reviewer agents by default.
- Bounded write access only for the task owner.
- Every merged change must pass targeted tests, full relevant regression tests, official output validation and scorer runs as applicable.
- No external services, models, MCP, skills or network dependencies in the final runtime path.

## Resource and time discipline

The competition clock is the limiting resource, not theoretical model capacity. Use high-tier models for architecture, difficult debugging, review and adversarial reasoning; use lower-cost/specialist agents for bounded code, test and documentation tasks. Limit concurrency to the number of genuinely independent tasks and available local CPU/RAM/disk. The MacBook Pro M4 Pro (24 GB unified memory, 512 GB storage) is a development machine, not the authoritative Linux/amd64 performance environment. Docker documents QEMU emulation as potentially much slower for compute-heavy builds; validate decisive timing on native amd64 when possible.

## What this report does not claim

- No named harness was installed, benchmarked or connected to the user's accounts.
- No model plan/usage entitlement was confirmed.
- No local hardware concurrency benchmark was performed.
- No agentic harness has demonstrated a better RWX score.
- No AI council is a substitute for the official scorer.

## Official sources inspected

See `P06_SOURCE_REGISTER.csv`. Main references: Hermes Agent docs and GitHub; DeepSeek Harness site and GitHub architecture; xAI Grok Build docs; Anthropic Claude Code docs; Docker Buildx docs; OpenTelemetry GenAI semantic conventions; LangGraph persistence docs.
