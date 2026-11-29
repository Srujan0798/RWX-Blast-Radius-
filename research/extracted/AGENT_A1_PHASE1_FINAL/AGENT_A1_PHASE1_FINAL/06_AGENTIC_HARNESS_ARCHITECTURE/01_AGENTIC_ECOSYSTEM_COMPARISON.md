# Agentic Ecosystem Comparison (Verified Documentation & Repos)

| Dimension | Claude Code | DeepSeek Harness | Grok Build (xAI CLI) | Hermes Agent |
| --- | --- | --- | --- | --- |
| **Source** | [code.claude.com](https://code.claude.com/docs/en/how-claude-code-works) (`OFFICIALLY DOCUMENTED`) | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) (`PUBLICLY IMPLEMENTED`) | [xai-org/grok-build](https://github.com/xai-org/grok-build) (`PUBLICLY IMPLEMENTED`) | [nousresearch/hermes-agent](https://github.com/nousresearch/hermes-agent) (`PUBLICLY IMPLEMENTED`) |
| **Execution Arch** | Terminal agentic loop | Everything-is-a-plugin workspace | Fullscreen TUI + parallel CLI (`PLATFORM-DEPENDENT`) | Multi-provider agent platform |
| **Models / Routing** | Claude family | Tuned for DeepSeek V4.1 Flash / V4 Pro | xAI Grok models | Explicit multi-model routing |
| **Subagents** | Native subagent delegation | Plugin / explicit routing needed | Parallel tasks + `grok-build-plugin-cc` | Native coordinator patterns |
| **Skills & Hooks** | Native `SKILL.md` + hooks | Composable plugins | Connectors & skills | Skill + memory loop |
| **Memory & Context** | `CLAUDE.md` + `MEMORY.md` (first 200 lines / 25 KB) | Workspace & session state | Session transfer | Persistent memory |
| **Observability** | Tool logs & OTel | Tool calls, execution traces, stats (`INDEPENDENTLY VERIFIED`) | TUI & trace logs | Task logs |
| **Setup & RWX Fit** | **P0 Primary Orchestrator** (lowest friction on macOS) | **P1 Batch Worker** (`31.4m/task`, `95%` cache hit) | **P1 Council Reviewer** (via CC plugin) | **P3 Reference Only** (skip full install) |
