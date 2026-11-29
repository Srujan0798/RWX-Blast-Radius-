# 01 — Agentic ecosystem comparison
Agent CPX · P06 v1.0 · 2026-11-21 (evidence retrieved 12:17–12:40 UTC) · RWX — BLAST RADIUS

## Scope and method
- **Five harnesses compared:** Claude Code (CC), OpenAI Codex CLI, Grok Build, Hermes Agent and DeepSeek Harness (DSH).
- **What was read:** official documentation: Claude Code pages downloaded as Markdown (S-130…S-135, S-137…S-145; hashed in E-P6-0), plus the Agent Skills spec, Codex and Grok Build docs read through a reader fetch (S-136, S-146…S-148, S-152; not hashed), plus repositories cloned at pinned commits (S-149…S-154).
- **What was probed:** an automated path-pattern probe over source files (E-P6-1). It counts files by path, so it is a signal of where a capability lives, not proof that the capability works.
- **What was NOT done:**
  - None of these harnesses was installed or run on the team Mac.
  - No model was called through them.
  - Every runtime behaviour below is therefore OFFICIALLY DOCUMENTED or PUBLICLY IMPLEMENTED, never INDEPENDENTLY VERIFIED.
- **Hardware fit:** stated against a MacBook Pro M4 Pro (24 GB) dev machine. The product runtime is linux/amd64.

| Repo (clone 12:17:52Z) | Commit | Commit date | Licence | Language |
| --- | --- | --- | --- | --- |
| anthropics/claude-code | 26a5b52 | 2026-11-21 | "© Anthropic PBC. All rights reserved" (commercial terms) | repo holds plugins/examples/mods, **not the harness source** |
| openai/codex | 1145028 | 2026-11-21 | Apache-2.0 | Rust |
| xai-org/grok-build | 2bdd1d6 | 2026-09-29 | Apache-2.0 ("Copyright 2023-2026 SpaceXAI") | Rust; source v1.0.45 vs docs v1.0.77 → public source lags the binary |
| NousResearch/hermes-agent | aeb5a071 | 2026-11-21 | MIT | Python ≥3.11,<3.15 |
| deepseek-ai/deepseek-harness | 2e39e704 | 2026-11-18 | MIT | TypeScript (v0.2.2-rc.5) |

## Comparison (15 dimensions)
Cells give the documented fact and its source; "—" means the docs read did not say.

| Dimension | Claude Code | Codex CLI | Grok Build | Hermes Agent | DeepSeek Harness |
| --- | --- | --- | --- | --- | --- |
| Architecture | closed CLI; main loop plus subagents (S-130) | open Rust CLI; subagents as TOML (S-147) | Rust TUI/CLI; headless `grok -p`; ACP agent mode (S-151) | Python agent with gateway, `delegate_task`, SQLite Kanban (S-149) | Cordis "everything-is-a-plugin"; event-sourced session log (S-150) |
| Models | Anthropic family; subagent `model:` sonnet/opus/haiku/fable/full ID/inherit (S-130, S-142) | OpenAI models | xAI models; needs account or `XAI_API_KEY` (S-152) | many providers incl. OpenRouter; per-task model override (S-149) | DeepSeek plus adapters; can run CC/Codex as one-shot subagents (S-150) |
| Agents | subagents: up to 20 concurrent, depth 3 by default, both env-configurable (S-130). Agent teams are experimental (S-137) | subagents on by default, `agents.max_concurrent_threads_per_session`; inherit parent permissions (S-147) | subagents on by default, max nesting depth 1; personas (S-151) | `delegate_task`: 10 concurrent children, depth 1 (code: config_defaults.py:1310–1330); Kanban workers (S-149) | in-process subagents (fresh/fork); team package with shared task board (S-150) |
| Skills | `.claude/skills`, plugins; Agent Skills format (S-132) | `.agents/skills` from CWD up to the repo root, `~/.agents/skills`, `/etc/codex/skills`; list ≤2 % of context or 8,000 chars (S-148) | scans `.grok/`, `.agents/skills`, `.claude/skills`, `.cursor` (S-151) | `~/.hermes/skills`; **agent may modify its own skills**; a curator archives unused ones (S-149) | skill package (S-150) |
| Tools | built-in file, bash and web tools; Agent tool (S-130) | shell and file tools; approvals (S-146) | file, shell and web tools (S-151) | large tool set; terminal back-ends local/docker/ssh/modal/daytona/vercel (S-149) | tool plugins (S-150) |
| MCP | yes (S-143) | yes | yes | yes | mcp package |
| Memory | CLAUDE.md (target <200 lines); auto memory loads the first 200 lines or 25 KB of MEMORY.md; path rules; AGENTS.md (S-133) | AGENTS.md | experimental, off by default; reads CLAUDE.md/AGENTS.md (S-151) | MEMORY.md 2,200 chars, USER.md 1,375 chars, frozen at session start (S-149) | compaction package |
| Context | auto-compaction; subagent `autoCompactWindow`; `omitClaudeMd` (S-130) | progressive skill disclosure (S-148) | — | context compression | compaction package |
| Hooks | many lifecycle events incl. PreToolUse (can block, exit 2), PostToolUse, Stop, SubagentStart/Stop, TaskCreated/Completed, Pre/PostCompact; handlers: command/HTTP/MCP/prompt/agent (S-131) | — (not covered in the pages read) | PreToolUse block, Stop force-continue, PostToolUse redact (S-151) | 4 systems: gateway, plugin, shell (pre_tool_call can block), webhooks (S-149) | guard package |
| Loops | headless `-p`, `--max-budget-usd` (S-138) | `/goal` | headless `grok -p --output-format streaming-json` | `/goal` (judge-model loop), `/loop` (timer); Kanban dispatcher every 60 s (S-149) | goal and workflow packages |
| Observability | OpenTelemetry (`CLAUDE_CODE_ENABLE_TELEMETRY=1`); JSON output with `total_cost_usd` (S-138, S-140) | — | — | — | telemetry package |
| Safety | 6 permission modes; `disableBypassPermissionsMode`; sandbox off by default, **shell only** (file tools, MCP and hooks run outside it); reads include `~/.ssh` unless denied (S-134, S-135) | read-only / workspace-write / danger-full-access; Seatbelt on macOS, bwrap + seccomp on Linux; network off in workspace-write (S-146) | OS-level sandbox for the agent process (Landlock/Seatbelt); off by default (S-151) | docker/ssh back-ends; "One agent per Hermes home" | **SAFETY.md: not security-audited, "must not be treated as secure or production-ready"** (S-150) |
| Extensibility | plugins, subagents, skills, hooks, MCP | open source (Apache-2.0) | open source, but source lags the binary | MIT, very large (~6,930 non-test source files, E-P6-1) | plugin-everything, but "compatibility-breaking changes" ahead (README) |
| Performance (resource overhead) | closed binary, Node-based; overhead UNTESTED (measure RSS at T0) | Rust binary; UNTESTED | Rust binary; UNTESTED | Python process plus SQLite and gateway; UNTESTED | Node plus pnpm, web UI on port 3080; UNTESTED |
| Adoption (setup and operational complexity) | 1 installer + login; **P04 audit and T0 check already planned** (low) | 1 binary + login (low) | 1 binary + xAI account (low–medium; pricing unstated) | Python env, config, provider keys, gateway (high) | `npx @deepseek-ai/dsh web`, preview breakage (high) |

## Fit for RWX Phase 2 (≈27 h left at 12:40Z; 1 human orchestrator)

| Harness | P06 classification | Role | Why (evidence) |
| --- | --- | --- | --- |
| Claude Code | **RECOMMENDED · PLATFORM-DEPENDENT** | primary builder (A1, A3, A4, A6, A7) | Documented subagent limits, worktree isolation, a blocking PreToolUse hook and headless budgets cover every control we need (S-130, S-131, S-138). Unchanged from P04 (D-21). Install plus 2 worktrees plus 1 deny hook is still the T0 check, because none of this has been run by us (UNTESTED). |
| Codex CLI | **RECOMMENDED** | second-family reviewer (A2) | Different model family against self-preference bias (S-165) and correlated errors (S-162). Its documented read-only sandbox (S-146) suits review. Run it as a **separate `codex exec` process**: subagents inherit the parent's permissions and get no separate read-only sandbox (S-147). |
| Grok Build | **ALTERNATIVE · UNTESTED** | fallback builder if CC is unavailable | It reads `.claude/skills`, `.agents/skills`, CLAUDE.md and AGENTS.md (S-151), so our files port unchanged. Not chosen as primary: the public source lags the binary, and pricing and limits were not stated (S-152). |
| Hermes Agent | **REJECTED as a harness; PATTERNS adopted** | none | Agent-modified skills and a curator cause instruction drift, which is incompatible with a frozen, reviewed instruction set. Adopted as patterns (10, 11): the Kanban claim lock and heartbeat, exit codes 75 (rate-limited, requeue without failure) and 78 (terminal error, circuit breaker), and the rule that "a commit or diff alone never automatically completes a task". |
| DeepSeek Harness | **REJECTED** | none | Its own SAFETY.md says it is not production-ready, and its README warns of breaking changes (S-150). The event-sourced log idea is adopted as a pattern (10). |
| CC agent teams | **REJECTED for Phase 2** | — | Experimental and off by default. About 7× the tokens in plan mode (S-139). Not available headless. Fixed lead, no resume of in-process teammates. "Two teammates editing the same file leads to overwrites" (S-137). Our file-ownership check (E-P6-3, F6) plus subagents covers the need. |

## Implemented vs claimed vs reusable
| Item | Status |
| --- | --- |
| Hermes Kanban (SQLite tasks table, `task_links`, claim lock + heartbeat, dispatcher) | **PUBLICLY IMPLEMENTED** (`hermes_cli/kanban_db.py:777, :880`) — reused **conceptually** in 10 |
| Hermes `delegate_task` limits (10 children, depth 1, 250 iterations) | **PUBLICLY IMPLEMENTED** (`hermes_cli/config_defaults.py:1310–1330`) |
| DSH event-sourced session log | OFFICIALLY DOCUMENTED in repo docs (`docs/agent-lifecycle.md`); reused **conceptually** (JSONL event log, 10) |
| DSH running CC/Codex as one-shot subagents | OFFICIALLY DOCUMENTED in package names/docs; UNTESTED |
| Grok Build source vs binary | **claimed by the repo** ("synced periodically from the SpaceXAI monorepo"); public source v1.0.45 ≠ docs v1.0.77 → features in docs may not be in the public code |
| Claude Code internals | **not publicly implemented** (repo has no harness source) → every CC claim here is OFFICIALLY DOCUMENTED only, verified by T0 |
| Headroom 21–57 % token savings | **claimed** (own README), not verified |
| Agent Skills format portability (CC, Codex, Grok, Hermes read SKILL.md) | OFFICIALLY DOCUMENTED by each (S-132, S-148, S-151, S-149) — **integrated practically**: we author skills once |

## What this comparison does not establish
- That any harness performs better on RWX tasks: no harness benchmark was run, and none is invented here.
- Token or price figures: none beyond the documented multipliers (S-139, S-156).
- Anything about models we have not called. Model access for the team is still UNTESTED (P04 R-26).
