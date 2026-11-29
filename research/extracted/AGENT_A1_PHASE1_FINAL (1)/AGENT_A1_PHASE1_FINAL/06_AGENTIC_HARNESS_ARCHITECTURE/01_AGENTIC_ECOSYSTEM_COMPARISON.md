# RWX Blast Radius — Agentic Ecosystem Comparison

**Protocol:** P06 — Core Mode 5
**Date:** 2026-11-21

---

## 1. Comparison Framework

Four major agentic environments were investigated against 15 criteria. The evaluation prioritizes features that directly improve RWX engineering productivity within the remaining ~35 hours.

---

## 2. Claude Code (Anthropic)

**Official Documentation:** https://code.claude.com/docs  
**Repository:** https://github.com/anthropics/claude-code (private)  
**Evidence Quality:** OFFICIALLY DOCUMENTED + PUBLICLY IMPLEMENTED + INDEPENDENTLY VERIFIED

### Architecture
- Agent loop powered by models + tools; the harness provides tools and manages context
- Single codebase entry point: `AIAgent` async generator (~1,700 lines)
- Tool system unified under single `Tool` abstraction (file I/O, shell, web search, subagents, MCP)
- Parallel tool execution: read-only tools concurrent; write tools sequential
- Headless mode (`claude -p`) for scripted/CI execution
- Agent SDK available as Python/TypeScript packages for programmatic control

### Models and Routing
- Supports multiple Claude models (Claude 4 Opus, Sonnet, Haiku)
- Model selection via CLI flags or programmatic API
- Subagents can use different models (e.g., Haiku for fast research, Opus for architecture)

### Agents
- **Subagents:** Stable, production-ready. Isolated context, custom system prompt, specific tool access, independent permissions. Cannot spawn other subagents. Return summarized results to parent.
- **Agent view:** Research preview. Background session monitoring from one screen.
- **Agent teams:** Experimental, disabled by default. Lead session coordinates teammates with shared task list and inter-agent messaging. Known limitations around session resumption and coordination.
- **Dynamic workflows:** JavaScript scripts orchestrate many subagents at scale. Runtime executes in background.
- **Projects:** Cloud/desktop app with parallel threads.

### Skills
- Load on demand: descriptions at session start, full content when used
- Low context cost (descriptions only until invoked)
- `disable-model-invocation: true` keeps description out of context entirely
- User-level and project-level skills

### Hooks
- Fire at specific session points (PreToolUse, PostToolUse, etc.)
- Zero context cost (run externally, not loaded into model context)
- Can block, allow, or ask for approval on tool calls
- JSON input via stdin (stdio hooks) or POST body (HTTP hooks)

### MCP
- MCP servers provide tools, resources, prompts as slash commands
- Tool names loaded at session start; full schemas fetched on demand
- Low context cost until tool is used

### Memory
- **CLAUDE.md:** User-written instructions loaded at every session start. Full content cost.
- **Auto memory:** Claude-written learnings saved to `MEMORY.md`. First 200 lines or 25KB loaded at session start. Four types: user, feedback, project, reference.
- **Subagent memory:** Subagents can maintain their own auto memory.

### Context Management
- Context window visualization available
- Compaction via `/compact` command
- Prompt caching markers for Anthropic models
- Context pressure warnings injected ephemerally

### Observability
- Execution traces visible in session
- Tool-call records in conversation history
- Token usage tracking
- Headless mode supports `--output-format json` and `--output-format streaming-json`

### Safety
- Tool approval system (Y/n/always/skip)
- `--always-approve` flag for headless mode
- `--allowedTools` flag to restrict tool access
- PreToolUse hooks for policy enforcement
- Worktree isolation for sessions

### Extensibility
- Custom skills (Markdown files)
- Custom hooks (stdio or HTTP)
- MCP server integration
- Subagent definitions
- CLAUDE.md rules

### Performance
- Parallel read-only tool execution reduces latency
- Prompt caching reduces token cost for repeated prefixes
- Skills load on demand (not all at once)
- Context compression when threshold exceeded

### Adoption and Setup
- `npm install -g @anthropic-ai/claude-code` or `brew install claude-code`
- Works on macOS, Linux, WSL
- No additional infrastructure required

### RWX Fit: EXCELLENT
Already the user's primary interface. Headless mode enables scripted builds. Subagents enable parallel workstreams. Skills and hooks provide reusable procedures and safety gates. Memory persists project state across sessions. All features needed for RWX development are available and stable.

---

## 3. Grok Build / xAI CLI

**Official Documentation:** https://docs.x.ai/build  
**Repository:** https://github.com/xai-org/grok-build (public)  
**Evidence Quality:** OFFICIALLY DOCUMENTED + PUBLICLY IMPLEMENTED

### Architecture
- Terminal-based AI coding agent with TUI and headless modes
- Rust-based implementation (crates architecture)
- ACP (Agent Client Protocol) over JSON-RPC for IDE integration
- Control plane lives on a server (some operations require network)

### Models and Routing
- Primarily Grok models (grok-build profile)
- Model override via `--model` flag
- Agent definitions support custom profiles

### Agents
- **Subagents:** Work in parallel for larger tasks
- **Worktree integration:** Deep git worktree support for session isolation
- **ACP mode:** `grok agent stdio` for external tool integration

### Skills, Hooks, MCP
- Skills, plugins, hooks, and MCP servers supported (per `grok inspect`)
- Configuration discovered from directory

### Memory and Context
- Sessions stored in `~/.grok/sessions`
- Resume and continue flags for session management

### Observability
- Agent Dashboard via `grok dashboard`
- Worktree management via `grok worktree`
- JSON and streaming JSON output formats

### Safety
- `--always-approve` for auto-approval
- `--no-alt-screen` for inline execution
- Worktree isolation

### Extensibility
- Plugins via plugin system
- MCP server management
- ACP protocol for external integration

### Performance
- Rust-based, potentially faster than Node.js-based alternatives
- Server-side control plane may add latency

### Adoption and Setup
- Requires xAI API key
- `grok login` for authentication
- Rust toolchain for building from source

### RWX Fit: LIMITED
Good reference for subagent patterns and worktree integration. However, requires xAI API key, less mature ecosystem, and the server-side control plane dependency makes it less suitable for offline development. Not recommended as primary harness for RWX.

---

## 4. Hermes Agent (NousResearch)

**Official Documentation:** https://hermes-agent.nousresearch.com/docs  
**Repository:** https://github.com/NousResearch/hermes-agent (public)  
**Evidence Quality:** OFFICIALLY DOCUMENTED + PUBLICLY IMPLEMENTED + INDEPENDENTLY VERIFIED

### Architecture
- Synchronous orchestration engine (`AIAgent` facade)
- Agent loop in `agent/conversation_loop.py` and `agent/turn_*.py`
- Prompt system: `system_prompt.py` + `prompt_builder.py` with tiered assembly (stable → context → volatile)
- Context compressor: summarizes middle conversation turns when threshold exceeded
- Provider resolver: maps (provider, model) tuples to API modes

### Models and Routing
- 18+ providers supported (OpenAI, Anthropic, Google, etc.)
- OAuth flows, credential pools, alias resolution
- Three API modes: chat_completions, codex_responses, anthropic_messages

### Agents
- Single agent loop serves CLI, gateway, ACP, batch, and API server
- Platform differences live in entry points, not the agent core
- Session lineage tracking (parent/child across compressions)

### Tools
- 70+ registered tools across ~28 toolsets
- Self-registering tool files
- Terminal tools support 6 backends (local, Docker, SSH, Daytona, Modal, Vercous Sandbox)
- Plugin backends (Singularity)

### Skills and Memory
- Autonomous skill creation and self-improvement
- SQLite session storage with FTS5 full-text search
- Honcho dialectic user modeling
- Cross-session recall with LLM summarization

### Observability
- Session tracing
- Tool-call records
- Token usage tracking
- Per-platform isolation

### Safety
- Tool approval system
- Isolated backends for shell execution
- Atomic writes with contention handling

### Extensibility
- Plugin architecture for tools and backends
- MCP integration
- Custom providers

### Performance
- Context compression when >50% threshold exceeded
- Prompt caching for Anthropic models
- Concurrent tool execution via thread pool

### Adoption and Setup
- Python-based installation
- Requires provider API keys configuration
- More complex setup than Claude Code

### RWX Fit: LOW
Excellent architectural reference for harness design (prompt tiers, context compression, provider resolution, tool registry). However, 18+ providers is overkill for single-project use. Complex setup and configuration overhead exceed value for time-bounded competition. Use as reference for harness design patterns, not as primary tool.

---

## 5. DeepSeek Harness

**Official Documentation:** https://deepseek-harness.github.io  
**Repository:** https://github.com/deepseek-ai/deepseek-harness (public)  
**Evidence Quality:** OFFICIALLY DOCUMENTED + PUBLICLY IMPLEMENTED

### Architecture
- Plugin-based architecture powered by Cordis framework
- Tool execution pipeline: pre-execute → execute → post-execute
- Agent lifecycle: driver → session → tool dispatch → result persistence
- TypeScript-based

### Models and Routing
- DeepSeek models primarily
- Extensible through plugin system

### Agents
- Turn-based execution: driver claims queued prompt, opens turn on session
- System prompt assembly from logs
- LLM streaming via seam
- Tool dispatch through registry
- Facts appended back to logs for next turn derivation

### Tools
- ToolSchema with model-facing fields, output schema, execute function
- Registry holds definitions; loop dispatches calls
- Three-stage pipeline: pre-execute (allow/deny/ask), execute (timeout/retry/metrics), post-execute (inspect/replace)
- Effect-based registration (disposing plugin unregisters tool)

### Skills and Extensibility
- Cordis plugin architecture
- Extension cookbook for custom plugins
- `run_in_background` pattern

### Observability
- Tool result events
- Session event logging
- Streaming output

### Safety
- Pre-execute waterfall for allow/deny gates
- Monotonic guard
- Timeout and retry wrappers
- Execution identity protection (immutable exec.token)

### Performance
- Around-dispatch wrappers for timeout/retry/metrics
- Signal-based cancellation
- Concurrent execution where safe

### Adoption and Setup
- Developer preview with breaking changes warning
- TypeScript-focused
- npm/yarn installation

### RWX Fit: LOW
Sophisticated tool execution pipeline design (pre/post-execute waterfalls, effect-based registration, immutable execution identity) is excellent reference for custom harness design. However, developer preview status, TypeScript focus, and breaking change risk make it unsuitable for time-bounded competition. Use as reference for tool pipeline architecture only.

---

## 6. Comparative Matrix

| Criterion | Claude Code | Grok Build | Hermes Agent | DeepSeek Harness |
|---|---|---|---|---|
| **Stability** | Production | Production | Production | Developer Preview |
| **Headless mode** | YES (`claude -p`) | YES | YES (batch/ACP) | Limited |
| **Subagents** | Stable | YES | Limited | Limited |
| **Agent teams** | Experimental | Unknown | No | No |
| **Skills** | YES (load on demand) | YES | YES (autonomous creation) | Plugin-based |
| **Hooks** | YES (zero context cost) | YES | Limited | Pre/post-execute |
| **MCP** | YES | YES | YES | Plugin-based |
| **Memory** | Auto + CLAUDE.md | Sessions | SQLite + FTS5 | Logs |
| **Parallel tools** | YES (read-only concurrent) | Unknown | YES (thread pool) | Concurrent where safe |
| **Context compression** | YES | Unknown | YES | Unknown |
| **Prompt caching** | YES | Unknown | YES | Unknown |
| **Output formats** | plain, json, streaming-json | plain, json, streaming-json | Multiple | Streaming |
| **Tool count** | ~20 built-in | ~15 built-in | 70+ | Extensible |
| **Setup complexity** | LOW | MEDIUM | HIGH | MEDIUM |
| **Provider flexibility** | Anthropic only | xAI only | 18+ providers | DeepSeek primarily |
| **Offline capability** | YES (local execution) | Partial (server CP) | YES | YES |
| **Programmatic API** | Agent SDK (Python/TS) | ACP (JSON-RPC) | Python API | TypeScript |
| **RWX Fit** | **EXCELLENT** | LIMITED | LOW (reference) | LOW (reference) |

---

## 7. Decision: Claude Code as Primary Harness

**Rationale:**
1. Already the user's established workflow — no context switching cost
2. All required features are stable and production-ready
3. Headless mode enables scripted, reproducible execution
4. Subagents provide sufficient parallelism for our 7-agent hierarchy
5. Skills and hooks provide reusable procedures and safety gates at low context cost
6. Auto memory persists project state across sessions
7. Agent SDK enables programmatic control if needed
8. No additional API keys or infrastructure required
9. Parallel tool execution reduces latency for read-only operations
10. Prompt caching reduces token cost for repeated prefixes

**Reference-only tools:**
- Grok Build: worktree integration patterns, ACP protocol design
- Hermes Agent: prompt tier architecture, context compression, provider resolution, tool registry design
- DeepSeek Harness: tool execution pipeline (pre/post-execute), effect-based registration, immutable execution identity
