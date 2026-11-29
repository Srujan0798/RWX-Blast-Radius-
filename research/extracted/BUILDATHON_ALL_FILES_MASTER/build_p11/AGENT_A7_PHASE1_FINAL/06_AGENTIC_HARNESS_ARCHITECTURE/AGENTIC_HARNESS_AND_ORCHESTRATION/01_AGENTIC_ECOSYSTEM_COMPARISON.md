# 01 — AGENTIC ECOSYSTEM COMPARISON

P06 FILE 01 | AGENT A1 | 2026-11-21 | Protocol Section 4 executed: the four named environments investigated
from official documentation and publicly inspectable repositories (fetch window 2026-11-21T12:40-13:05Z,
R1/R2). No comparison rests on marketing descriptions: each cell below carries an evidence class from
P06 Section 15 - OD = OFFICIALLY DOCUMENTED, PUB = PUBLICLY IMPLEMENTED, IV = INDEPENDENTLY VERIFIED,
PD = PLATFORM-DEPENDENT, UNT = UNTESTED (by us). Sources S040-S046.

## 1. System A - Hermes Agent (NousResearch/hermes-agent)

What it IS (verified): MIT-licensed Python agent runtime, v0.23.3 released 2026-11-19/20 with commits
hours old at fetch time (repo + releases.atom). Entry points: CLI, gateway, ACP adapter, batch runner,
API server, Python library. Agent loop in agent/conversation_loop.py + turn_* modules; 70+ tools in 28
toolsets; SQLite+FTS5 session storage; three wire modes (Chat Completions, Responses-style, Anthropic
Messages) making it provider-agnostic (Nous Portal, OpenAI, Anthropic, DeepSeek, xAI, Gemini, Vertex,
Bedrock, Azure, Ollama/custom endpoints - documented providers page). Six terminal backends: local,
Docker, SSH, Modal, Daytona, Vercel Sandbox (+ plugin backends). Memory: bounded curated MEMORY.md
(2,200 chars) + USER.md (1,375 chars) injected at session start, agent-managed via a memory tool,
session_search FTS5 cross-session recall, pluggable providers. Skills: SKILL.md files in
~/.hermes/skills; the "self-improving loop" is concretely documented - the agent may create/modify/
delete skills, /learn converts docs/URLs/conversations into skills, progressive disclosure
(skills_list ~3k tokens then skill_view), agentskills.io-compatible, Skills Hub marketplace.
Subagents: yes (delegate_tool, per-subagent provider/model/limits). MCP: yes. Hooks: NO first-class
hooks feature (NOT FOUND as named feature; plugin-level PluginManager "discovery, loading, hooks" only).
Safety: 8-layer model (dangerous-command approval modes, YOLO flag, always-on hardline blocklist,
file-write sandbox, container isolation, MCP credential filtering, prompt-injection scanning,
cross-session isolation). Observability: /usage, /insights, /compress, desktop dashboard, batch
trajectory generation, prompt-cache lifecycle control. Install: one-line script (Linux/macOS/WSL2).

Verdict: IDEAS CONFIRMED + CONDITIONAL ADOPT as the second-lane/council harness IF the principal
supplies multi-vendor model keys. It is the only verified harness whose native design runs different
vendors' models behind one interface - exactly what a cross-vendor council needs. Not promoted to
primary: no first-class hooks (our control plane depends on deterministic PreToolUse blocking), and a
mid-sprint primary-harness switch violates stability (D-031).

## 2. System B - DeepSeek (API as harness) + DeepSeek Harness (DSH)

What is verified: (a) No standalone official "DeepSeek CLI" product found in the docs sitemap.
(b) HOWEVER the api-docs landing page states "DeepSeek Harness is now in developer preview for agent
harness developers worldwide", with a guide at deepseek-harness.github.io/deepseek-harness/en/guide/
quickstart (GitHub-Pages org; exact repo slug UNVERIFIED - raw README 404 on main/master): DSH = `dsh`
process + Web UI + Python SDK + plugins + MCP + memory integrations + permission-policy approvals
("The Web UI asks before operations that require approval"); the agent can "read and edit workspace
files, run commands, delegate work, and maintain a plan"; accepts a DeepSeek API key AND other
providers / custom OpenAI-compatible endpoints. Developer preview = unstable surface. (c) The
Anthropic-compatible endpoint (api.deepseek.com/anthropic) is documented field-by-field: auth via
x-api-key/Bearer; model mapping claude-opus* -> deepseek-v4-pro, other claude* -> deepseek-flash;
client tool use fully supported (name/input_schema/description, tool_choice with thinking-mode caveats);
thinking blocks supported, redacted_thinking NOT supported; server-side web_search tool; mcp_servers,
container, cache_control fields IGNORED; SSE streaming per Anthropic event shape. (d) Current models:
deepseek-flash (served by DeepSeek-V4.1-Flash-1017) and deepseek-v4-pro; strict-mode tool calls on the
/beta base URL; mid-conversation tool insertion only on Anthropic/Responses wire formats.

Verdict: CONDITIONAL. The endpoint is the documented cheap-tier backend behind Claude Code via
ANTHROPIC_BASE_URL (verified Claude Code feature) - IF the principal supplies a key (UNT). DSH preview
evaluation deferred to P3; nothing built on a dev-preview surface during the sprint.

## 3. System C - Grok Build / xAI CLI

What is verified: docs.x.ai/build/overview states "Grok Build is a coding agent for the terminal. Use
it as an interactive TUI, headlessly in scripts or bots, or through the Agent Client Protocol (ACP)";
banner "Grok Build 1.0.77 [stable]", model line "Grok 4.7 - auto-review"; install
curl -fsSL https://x.ai/cli/install.sh | bash; headless grok -p with --output-format streaming-json.
The docs sitemap documents: Modes & Commands, Plan Mode, Sessions, Background Tasks, Agent Dashboard,
Subagents, Worktrees, Headless and Scripting, AGENTS.md, Skills/Plugins/Marketplaces, MCP Servers,
Hooks, Status Line, Permissions, Sandbox, CLI Reference. API models page: "Meet grok-4.7 - Our
flagship model for code and everything else: agentic tool calling"; nav includes Multi Agent, Remote
MCP, Context Compaction. grok-code-fast: NOT FOUND in the current sitemap (prior lineage name retired
or renamed; UNVERIFIED). ANOMALY (logged): pages are literally branded "SpaceXSI Docs" ("Grok Build:
SpaceXSI's Coding Agent"); corporate meaning UNVERIFIED - pricing, terms, and account model could not
be verified without an account. Community superagent-ai/grok-cli: README explicitly unaffiliated with
xAI; MIT; TypeScript/Bun; sub-agents on by default; cites grok-4.3-era models.

Verdict: OFFICIALLY DOCUMENTED / UNTESTED by us. NOT ADOPTED this sprint (P3 - adds a second primary
harness with unverified account/terms; no headcount to operate it). P04's "no official xAI harness"
statement is superseded; the SKIP verdict for the community CLI stands unchanged.

## 4. System D - Claude Code (primary)

Independently re-verified this cycle from official docs (code.claude.com/docs, R2/R6/R7; S041):
33 hook events (SessionStart, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse, Stop,
SubagentStart/Stop, TaskCreated/Completed, PreCompact/PostCompact, SessionEnd, ...); 5 handler types
(command, http, mcp_tool, prompt, agent[experimental]); hooks can BLOCK deterministically (exit code 2
or permissionDecision deny) and inject additionalContext; settings precedence managed > CLI > project
local > project > user with deny-wins in every mode incl. bypassPermissions; permission modes
default/acceptEdits/plan/auto/dontAsk/bypassPermissions; sandboxed bash (macOS Seatbelt, Linux
bubblewrap) with write confinement + network proxy allowlist + credential masking; subagents defined in
.claude/agents/*.md with frontmatter (name, description, tools, disallowedTools, model, permissionMode,
maxTurns, skills, mcpServers, hooks, memory, background, isolation: worktree), concurrent limit 20,
nesting depth 3, fresh isolated context by default; skills (SKILL.md superset frontmatter incl.
when_to_use, paths, disable-model-invocation, allowed-tools turn-scoped; 3-stage progressive disclosure
per agentskills.io spec: metadata -> body -> supporting files; description cap 1,536 chars; listing
budget 1% of context); plugins via marketplace with sha/sha256/ref pinning and mandatory trust
inventory; headless -p with stream-json (system/init, assistant/user with parent_tool_use_id, final
result incl. total_cost_usd), --json-schema, --max-turns, --max-budget-usd, --worktree, --bare;
memory: CLAUDE.md hierarchy (managed/user/project/local) + @imports (4 hops) + .claude/rules/ +
auto memory (MEMORY.md index first 200 lines/25KB + topic files, per-project storage, toggle /memory);
compaction re-injects durable files (CLAUDE.md, auto memory, plan) and drops conversation-only text;
model routing: aliases opus/sonnet/haiku/fable (+opusplan), ANTHROPIC_DEFAULT_*_MODEL pins, per-subagent
and per-skill model fields, ANTHROPIC_BASE_URL/ANTHROPIC_AUTH_TOKEN gateways, Bedrock/Vertex; OTel
metrics (claude_code.session.count, token.usage, cost.usage, lines_of_code.count, commit.count,
code_edit_tool.decision, active_time.total, api_error) and events (user_prompt, tool_decision,
tool_result, compaction, subagent_completed, hook_execution_*, safety_event); transcripts
~/.claude/projects/<project>/<session>.jsonl (plaintext, 30-day default retention); first-class
worktrees (claude --worktree, .worktreeinclude, WorktreeCreate/Remove hooks); Agent SDK (Python/TS)
with programmatic hooks/subagents/MCP/permissions/sessions; MCP client with local/project/user scopes;
`claude mcp serve` exposes Claude Code AS an MCP server; apiKeyHelper for vault-rotated keys; OIDC
workload identity for CI. NOT DOCUMENTED: "#" memory shortcut (removed), per-SKILL.md version field
(plugin-level only), old headless "exit 2 = blocked" semantics on the current page (exit 0/non-zero/143
verified).

Verdict: USE DIRECTLY (reaffirms D-019 with much deeper evidence).

## 5. The Section-4 comparison table (15 categories x 4 systems)

Legend per cell: [class] source key. Sources: H1 hermes README (raw), H2 hermes docs security,
H3 hermes docs skills, H4 hermes docs providers, H5 hermes docs memory, H6 hermes docs architecture,
H7 hermes releases.atom; D1 api-docs.deepseek.com/guides/anthropic_api, D2 .../tool_calls,
D3 api-docs.deepseek.com, D4 deepseek-harness.github.io quickstart, D5 .../news261113;
G1 docs.x.ai/build/overview, G2 docs.x.ai sitemap feature pages, G3 docs.x.ai/developers/models,
G4 grok-cli README; C1 code.claude.com/docs/en/overview + R2 page set (S041); R0 = P04 R4 record.

| Category | A. Hermes Agent | B. DeepSeek (+DSH) | C. Grok Build (xAI) | D. Claude Code |
| --- | --- | --- | --- | --- |
| Architecture | PUB [H6]: CLI/gateway/ACP/batch/API server; AIAgent loop | PUB [D3,D4]: hosted API + DSH (dsh/WebUI/SDK), dev preview | OD [G1]: terminal TUI + headless + ACP | OD+IV [C1]: terminal/IDE/SDK/headless |
| Models | PUB [H4]: any provider, 3 wire modes | PUB [D1,D3]: deepseek-flash, deepseek-v4-pro only | OD [G1,G3]: grok-4.7 default; custom config | OD+IV [C1]: Claude family + gateways/Bedrock/Vertex |
| Agents (subagents) | PUB [H1,H6]: delegate_tool, per-subagent limits | PARTIAL [D4]: "delegate work"; details NOT FOUND | OD [G2]: Subagents page | OD+IV [C1]: frontmatter agents, conc. 20, depth 3 |
| Skills | PUB [H3]: SKILL.md, /learn, self-improving loop, hub | NOT FOUND in fetched DSH pages | OD [G2]: Skills/Plugins/Marketplaces | OD+IV [C1]: SKILL.md + plugins, 3-stage disclosure |
| Tools (shell/tool calling) | PUB [H1,H6]: 70+ tools/28 toolsets; 6 backends | PUB [D2,D4]: client tool calls incl. strict beta | OD [G1,G2]: coding tools + sandbox | OD+IV [C1]: full tool layer + sandbox |
| MCP | PUB [H1,H6]: mcp_tool.py + docs | SPLIT [D1,D4]: endpoint ignores mcp_servers; DSH has MCP | OD [G2,G3]: MCP Servers + Remote MCP | OD+IV [C1]: client all scopes + mcp serve |
| Memory | PUB [H5]: MEMORY.md/USER.md caps, FTS5 search | PARTIAL [D4]: "Memory integration", mechanics NOT FOUND | NOT FOUND in fetched pages | OD+IV [C1]: CLAUDE.md + auto memory + compaction |
| Context management | PUB [H6]: compaction, prompt caching, micro-compaction | PUB [D1,D2]: cache fields, KV-cache guide | OD [G3]: Context Compaction | OD+IV [C1]: /compact + autoCompactWindow + re-inject rules |
| Hooks | PARTIAL [H6]: plugin-level only; NO feature page | NOT FOUND | OD [G2]: Hooks feature page | OD+IV [C1]: 33 events, 5 handler types, blocking |
| Loops (iterative execution) | PUB [H6]: conversation_loop.py/turn_* | PARTIAL [D2]: client-side by design; DSH loop UNT | OD [G1]: documented agent steps | OD+IV [C1]: max-turns, budget, stream-json |
| Observability | PUB [H1,H7]: /usage /insights dashboard, trajectories | PUB [D1,D3]: usage counters/token docs | OD [G1,G2]: Agent Dashboard, /usage, status line | OD+IV [C1]: OTel metrics/events, /usage, transcripts |
| Safety (permissions/isolation) | PUB [H2]: 8-layer model, approvals, containers | PUB [D1,D4]: safety_check; DSH permission policy | OD [G2]: Permissions + Sandbox pages | OD+IV [C1]: deny-wins, 6 modes, Seatbelt/bubblewrap |
| Extensibility | PUB [H1,H3]: plugins, skills hub, importers | PARTIAL [D4]: plugins, custom endpoints | OD [G1,G2]: plugins/marketplaces | OD+IV [C1]: plugins+sha pinning, SDK, mcp serve |
| Performance overhead | PARTIAL [H6,H7]: machinery documented; numbers NOT FOUND | PARTIAL [D1]: cache pricing; overhead NOT FOUND | NOT FOUND | PARTIAL [C1]: OTel cost/token metrics; local overhead UNMEASURED (T0 task) |
| Adoption complexity | PUB [H1]: 1-line install; Git-only prereq per DeepSeek page | PUB [D1,D3]: env var + API key | OD [G1]: install script + account/API key | PUB [C1]: subscription/API key |

Claimed-but-not-verified register (S15 discipline): hermes quantified overhead; DSH mechanics/memory;
Grok memory page, performance data, and the SpaceXSI branding meaning; Claude Code per-skill version
field and GenAI-OTel semantic stability (GenAI semconv relocated to its own repo, status "Development",
pre-stable - R5). Nothing above is asserted as fact beyond its label.

## 6. Delta table - other runtimes (one line each, URL-anchored by R1)

| Runtime | Status 2026-11-21 | P06 verdict |
| --- | --- | --- |
| OpenAI Codex CLI | Apache-2.0 Rust agent, release 0.173.0-alpha.4 2026-11-21, docs developers.openai.com/codex | IDEAS ONLY (one-shot eval-loop pattern; redundant next to Claude Code) |
| Gemini CLI | enterprise-only pivot confirmed in README (individual free tier moved to Antigravity 2026-06-18); v0.71.0-preview | SKIP (unchanged) |
| Aider | alive but slowed: last main commit 2026-05-22, release v0.86.3.dev 2026-02-12 | IDEAS ONLY (git-per-edit + one-shot API loop; already absorbed into harness design) |
| OpenHands | repo now OpenHands/OpenHands; product "Agent Canvas" v1.43.0 2026-11-20; runs multiple agent runtimes incl. ACP | IDEAS ONLY (event-stream ledger + multi-runtime control center concept) |
| Block goose | transferred to Linux Foundation Agentic AI Foundation (aaif-goose/goose); v1.60.2; oi-kit Rust toolkit alpha; MCP-based, 85+ providers, goose acp | IDEAS ONLY (ACP backend mode relevant if a second harness is ever stood up) |

## 7. What is reusable vs integrable (Section 4 required split)

- Reusable CONCEPTUALLY (no install): Hermes self-improving skill loop (playbook versioning, file 08
  loop L8); OpenHands event-stream -> our JSONL event log (file 10); Codex layered hooks -> project-level
  gates inherited by every invocation; Aider one-shot + git-per-edit -> replay loop design; goose/ACP ->
  monitored, not used.
- Integrable PRACTICALLY today (verified mechanics, no new infra): Claude Code all capabilities in
  Section 4D; `just` recipes as the outer DAG; GitHub Actions as amd64 oracle and required-check gate.
- Integrable CONDITIONALLY (principal action required): DeepSeek endpoint behind ANTHROPIC_BASE_URL;
  Hermes council lane; Grok Build account. All three remain UNT until keys/accounts exist (R-028).
- NOT integrable this sprint: DSH dev preview (unstable), Gemini CLI (pivot), Prefect/Dagster/Temporal/
  Airflow (rejected P04, re-verified P06 R5), ECC/BMAD/GSD platforms (rejected, P04 audit stands).
