# Tool and Plugin Registry — P06

## Registry principles

A tool is not enabled simply because it exists. Each entry must declare owner, host compatibility, exact version/commit, permissions, credentials, allowed network domains, execution location and acceptance check.

| Tool class | Candidate | RWX use | Initial state | Policy |
|---|---|---|---|---|
| Coding agent host | Claude Code | Primary code editing, subagents, hooks, skills, MCP | Availability unverified | Prefer if already configured; one canonical host |
| Alternate coding CLI | Grok Build | Plan, worktrees, headless jobs, subagents | Availability unverified | Only as bounded alternate; never co-own same tree |
| Agent runtime | Hermes Agent | Research workflows, toolsets, persistent memory, delegation | Not installed/verified | Optional; per-agent profile/home, no shared memory writer |
| Harness framework | DeepSeek Harness / Cordis | Study pluggable agent loop and tool composition | Public preview; not adopted | Architecture reference only in current time window |
| Version control | Git | Immutable history, branch/worktree isolation | Required in Phase 2 | Canonical artifact provenance |
| Container build | Docker Desktop + Buildx | Reproduce competition image and target linux/amd64 | Local install unverified | Local validation plus native amd64 confirmation |
| Language tools | Python interpreter / AST, pytest as provided | Static inspection, test harness, fixture generation | Versions not yet verified | Pin to official starter requirements |
| Data store | SQLite | Task/run/attempt index; not model memory | Candidate, no install needed beyond Python stdlib | Single-writer transactions; schema versioned |
| Event store | JSONL | Append-only action/trace records | Candidate | Immutable append; redact secrets |
| Skill registry | Skill lock manifest | Track source, commit, host, activation and tests | Not installed | Progressive disclosure; verify before activate |
| MCP | Local stdio or allowlisted read-only remote MCP | Documentation/GitHub research only if needed | No server connected/verified | Disabled in product; no unapproved remote access |
| Observability | Structured JSON logs; OpenTelemetry semantics as reference | Track agent/task/tool timing, resource usage and evaluations | No collector installed | Start with JSONL; OTel only if low-cost |

## Plugin approval record

Before enabling any plugin/MCP server, record:
- publisher and source repository;
- version or commit SHA;
- license and transitive dependencies;
- filesystem/network/secret permissions;
- exact tools exposed and mutating capability;
- expected task benefit;
- test proving its output or effect;
- rollback command and data cleanup.

## MCP rule

MCP may expose GitHub/docs or other development tools to an agent, but it is a remote/development-time capability. Keep servers read-only by default. A server's presence does not imply trust. Do not expose private credentials or use remote MCP in the final offline selector.

## Skill registry lock fields

`skill_id, source_url, commit_sha, skill_path, supported_hosts, activation_condition, allowed_tools, required_permissions, inputs, outputs, acceptance_test, last_verified_at, status`.

No registry entry may be marked `installed` unless a local install and invocation test has succeeded.
