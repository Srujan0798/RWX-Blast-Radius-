# Agentic Ecosystem Comparison

**Evidence cutoff:** 2026-11-21. All capabilities below are documented in public sources at the cited URLs; actual installation, account access and local compatibility remain unverified.

## Comparative matrix

| System | Documented strengths | Context/memory | Delegation & isolation | Skills / hooks / MCP | Safety and limitations | P06 decision |
|---|---|---|---|---|---|---|
| **Claude Code** | Coding CLI with read-only and action-capable subagents; model choice; custom toolsets; plan/research helpers | Project/user context and memory facilities; each subagent gets its own context; skills load their body when used | Custom subagents have independent context, custom tool access and permissions; can isolate high-volume or parallel work | Skills, lifecycle hooks, MCP integrations, permission rules | Permission rules are enforced by Claude Code, not by model instructions; tool usage consumes the same usage limits as parent. Need verify account/installation and exact model access. | **Preferred P0 coding host if already working.** Do not switch from another configured host just for this. |
| **Grok Build** | Terminal coding agent; plan mode; headless scripting; subagents; code review; background tasks | Documented session persistence and memory features | Independent subagent contexts; worktree isolation prevents parallel agents overwriting same working tree | Skills, plugins/marketplaces, hooks, MCP, AGENTS.md | Permission mode and sandbox are separate. Sandbox is documented as off by default; some network enforcement is Linux-only, and model/API calls are not blocked by child-network settings. Requires deliberate configuration. | **Strong alternate/secondary coding CLI** if account access and install are already available; use worktrees and explicit sandbox/permissions. |
| **Hermes Agent** | Cross-provider agent runtime; extensive tools/toolsets, browser, terminal, file editing, scheduling and plugins | Curated persistent MEMORY.md/USER.md, session search, context files, skill-based procedural memory | `delegate_task` and child agents with own contexts/toolsets; docs describe concurrent delegation and configurable toolsets | Progressive-disclosure skills, plugins, hooks, MCP, provider routing | Memory is bounded and loaded as a frozen session-start snapshot. Docs explicitly warn not to point two agent processes at the same Hermes home because memory writes can collide. Tool permissions/container backend need configuration. | **Optional research/orchestration companion**, not shared authoritative state or primary RWX runtime. Use separate profile/home per process if trialed. |
| **DeepSeek Harness (DSH)** | Open-source, composable plugin architecture using Cordis; model adapters, tool registry, session log and agent loop are pluggable | Session history/logging; persistence and plugin choices depend on selected bundles | Subagent packages support in-process and out-of-process backends (including ACP/other harnesses), child status and messaging | Plugins are a core abstraction; tools, profiles, web/headless/SDK/ACP bundles | Official site describes public preview with evolving core plugins/APIs. Plugin middleware must not automatically be treated as final permission enforcement; use documented guard/final-denial mechanisms. | **Architecture reference only in this time-constrained buildathon**; do not make preview runtime a critical dependency. |

## Findings that matter

### Claude Code

The official subagent documentation states that a subagent operates in its own context with a custom system prompt, restricted tool set and independent permissions. This directly supports bounded research, code review and implementation delegation. Skills load their body on demand rather than occupying every session's permanent context. Hooks can run at lifecycle points, and permission rules are enforced by the host. This is the cleanest match for a controlled coding workflow if it is already the user's main configured tool.

### Grok Build

Official docs cover interactive and headless modes, subagents, worktrees, skills, plugins, hooks, MCP, permissions and sandbox profiles. A subagent's independent context plus a separate worktree is valuable for parallel code modifications. The important trap: sandboxing is not the same as permission approval; the sandbox is off by default, and the docs note that network enforcement for read-only/strict child profiles is Linux-specific. Use explicit, verified settings rather than trusting defaults.

### Hermes Agent

Hermes provides toolsets, progressive-disclosure skills, persistent curated memory, context files, plugins, MCP, hooks and subagent delegation. It is attractive for longer-running research and cross-provider automation. But its memory design has operational boundaries: memory is injected as a frozen snapshot at session start, bounded by character limits, and the docs state that separate agent processes should not share the same Hermes home. This means Git and project state files remain the collective source of truth.

### DeepSeek Harness

DeepSeek Harness is particularly interesting architecturally: Cordis treats capabilities—including model adapters, tools, session log and agent loop—as plugins mounted into a shared context. The repository documents in-process and out-of-process child agents. This is useful inspiration for pluggable subsystems and interoperable runtimes. But the official web page describes public preview and evolving APIs; a preview product adds integration uncertainty that is difficult to justify as the critical path now.

## Do not build a four-harness mesh

Running four autonomous harnesses as co-equal orchestrators would create duplicated task states, conflicting memories, permission drift, multiple tool registries, overlapping subagents and merge conflicts. The right pattern is **one primary coding host + external models as reviewers/researchers + one neutral project ledger**. If a second CLI is used, it must receive a bounded task and isolated worktree.

## Selection gates for any harness

Before a harness is allowed to edit the RWX repository, verify:

1. It can use the required model/provider with actual credentials.
2. It supports the current macOS/Apple Silicon environment.
3. It can create an isolated worktree or separate clone.
4. Read-only vs write-capable tools can be separated.
5. Shell and network permissions are explicit.
6. Hooks can enforce task-specific acceptance checks, or an external wrapper can.
7. Output and execution traces can be exported.
8. It will not alter the product runtime packaging or add forbidden network dependencies.
9. The setup time is lower than the expected benefit.

## Sources

- Claude subagents: https://code.claude.com/docs/en/sub-agents
- Claude skills: https://code.claude.com/docs/en/skills
- Claude hooks: https://code.claude.com/docs/en/hooks
- Claude MCP: https://code.claude.com/docs/en/mcp
- Claude permissions: https://code.claude.com/docs/en/permissions
- Grok Build overview: https://docs.x.ai/build/overview
- Grok subagents: https://docs.x.ai/build/features/subagents
- Grok worktrees: https://docs.x.ai/build/features/worktrees
- Grok skills/plugins: https://docs.x.ai/build/features/skills-plugins-marketplaces
- Grok hooks: https://docs.x.ai/build/features/hooks
- Grok MCP: https://docs.x.ai/build/features/mcp-servers
- Grok permissions: https://docs.x.ai/build/features/permissions
- Grok sandbox: https://docs.x.ai/build/features/sandbox
- Grok headless: https://docs.x.ai/build/cli/headless-scripting
- Hermes overview: https://hermes-agent.nousresearch.com/docs/user-guide/features/overview
- Hermes tools: https://hermes-agent.nousresearch.com/docs/user-guide/features/tools
- Hermes memory: https://hermes-agent.nousresearch.com/docs/user-guide/features/memory
- Hermes architecture: https://github.com/NousResearch/hermes-agent/blob/main/website/docs/developer-guide/architecture.md
- DeepSeek Harness: https://www.deepseek.com/harness/en/
- DeepSeek architecture: https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md
- DeepSeek subagents: https://github.com/deepseek-ai/deepseek-harness/tree/master/packages/subagent
