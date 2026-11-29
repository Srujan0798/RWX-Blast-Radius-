# 06 — Harness Capability Map

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. Repository metadata comes from the GitHub API, retrieved at 10:37 UTC. Docs were read at ~10:38–10:42 UTC.

## Ecosystems checked

| Harness | Source | License / activity | Documented capabilities relevant to us | Class | Verdict |
| --- | --- | --- | --- | --- | --- |
| Claude Code | S-073 repo; docs S-076 (subagents), S-077 (hooks) | repo pushed 2026-11-21 | subagents with their own context window, tool allowlist, `model`, `skills`, `hooks`, `memory`, `isolation: worktree`. Default concurrency limit 20 (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`). 30+ hook events incl. `PreToolUse` (block via exit 2 or `permissionDecision: deny`), `PostToolUse`, `Stop`, `SubagentStop`, `PreCompact`. Project config in `.claude/settings.json` (S-076, S-077). | COMPATIBLE, UNTESTED on team Mac | **RECOMMENDED primary** |
| OpenAI Codex CLI | S-074 | Apache-2.0, pushed 2026-11-21 | "Lightweight coding agent that runs in your terminal" (repo description). Other features not verified in P04. | COMPATIBLE, UNTESTED | second model family for independent review (A2), if the team has access |
| Grok Build (xAI CLI) | S-072 | Apache-2.0, pushed 2026-09-29 | TUI, headless mode for scripting/CI, Agent Client Protocol embedding, "MCP servers, skills, plugins, hooks, headless mode, sandboxing" (README). Prebuilt binaries for macOS/Linux. | COMPATIBLE, UNTESTED | alternative reviewer harness. No install unless the team already uses it. |
| Hermes Agent (Nous Research) | S-070 | MIT, pushed 2026-11-21 | learning loop that creates and edits skills from experience; isolated subagents; cron scheduler; six terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox) (README) | COMPATIBLE, UNTESTED | **not adopted.** Self-modifying skills make agent behaviour drift during a 29 h build, which conflicts with determinism of the process (Foundation 9). Idea borrowed: a remote SSH/Docker backend for native-x86 timing (09). |
| DeepSeek Harness (`dsh`) | S-071 | MIT, pushed 2026-11-18 | "everything-is-a-plugin" (Cordis), Web UI via `npx @deepseek-ai/dsh web` | PUBLICLY AVAILABLE | **REJECTED**: "developer preview … THERE WILL BE COMPATIBILITY-BREAKING CHANGES" (README) |
| MCP | S-075 | spec 2026-07-28 | JSON-RPC 2.0; servers expose tools/resources/prompts. Explicit consent and caution requirements. | PUBLICLY AVAILABLE | local stdio servers only (05 §C) |

## Loop design: ideas we incorporate and where they come from

| Loop element | Our mechanism | Source of the idea | Measurable effect in Phase 2 |
| --- | --- | --- | --- |
| Execution loop | PLAN → EDIT → TEST → EVAL (held-out) → REVIEW → MERGE | P01 Mode 5; Superpowers TDD (S-040) | each merged change has eval numbers (misses, seconds) attached |
| Persistent context | `PLAN.md` + ledgers in git. A `SessionStart` hook prints the current plan and best candidate. | S-077 (SessionStart) | agent restart → productive in ≤ 5 min (01 §8) |
| Tool management | per-agent `tools` allowlist | S-076 | A2 (reviewer) has no write tools |
| Skill loading | per-agent `skills` frontmatter. Only the ACTIVATE/ADAPT skills from 02. | S-076 | no global skill bloat; ≤ 3 skills per agent |
| Hooks: protection | `PreToolUse` denies writes to `kit/`, `maps/` (except A3), `corpus/heldout/` (except A6) | S-077 | blocked-attempt count in the hook log; 0 unauthorised writes in git |
| Hooks: quality | `Stop` / `SubagentStop` runs `pytest -q tests_fast/` plus the determinism check | S-077 | broken builds on `main` = 0 |
| Subagents | one per agent role (04), `isolation: worktree` | S-076 | merge conflicts = 0 on owned paths |
| Model selection | `model` field per subagent (03 tiers) | S-076 | per-tier E-P4-3 decision recorded |
| State handling | experiment JSON files in `eval/results/`, append-only | Foundation 8 | every number in docs traces to a file |
| Error recovery | retries capped at 2 per DAG node, then escalate to A1. The labeller has per-test timeouts. | Foundation 9; pytest-timeout S-020 | no silent infinite loops; timeout events counted |
| Tracing | hook logs (`PostToolUse`) + git history | S-077 | — |
| Evaluation | `eval/run.py`: corpus → selector → `ref_scorer.py` (P02, 26 checks) | 08 tools | misses and seconds per candidate |
| Continuous refinement | only through the held-out metric (D-16). Practice submissions are measurement, not tuning (O-6). | P03 | number of practice submissions used ≤ plan |

## What we do not build
- No custom harness framework. The documented hooks and subagents cover the need.
- No multi-harness mesh. One primary harness plus one independent reviewer channel.
- No self-improving skills during the build (Hermes-style). Instructions are frozen per gate.

## Verification of the harness choice (Phase 2, first 30 minutes)
1. Install Claude Code on the Mac (team action) and confirm the version.
2. Create two subagents with `isolation: worktree` and confirm that they write to separate worktrees.
3. Add one `PreToolUse` deny rule and confirm that a write to `kit/` is blocked.

If any step fails, fall back to plain git worktrees + shell scripts. The design does not depend on a particular harness.
