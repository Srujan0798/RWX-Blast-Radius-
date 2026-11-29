# 06 — TOOL AND PLUGIN REGISTRY

P06 FILE 06 | AGENT A1 | 2026-11-21 | Protocol Section 16 deliverable 6: the registry of tools/plugins
(MCP integration plan included), with registration schema, version pinning, dedup/conflict policy,
audit trail, and installation ledger procedure. Skill VERDICTS live in file 05; this file governs HOW
anything enters the dev-time environment.

## 1. Registry schema (every entry carries all fields)

| Field | Rule |
| --- | --- |
| REG_ID | REG-001.. sequential |
| Name + source URL | canonical repo/marketplace |
| Version pin | commit sha / release tag / package version; "floating" is FORBIDDEN for anything that executes |
| License | verified file or README statement (file-level check at install) |
| Evidence class | P06 S15 vocabulary |
| Environment | where it runs (coordination env / MacBook lanes / CI) |
| Owner | single AG or orchestrator |
| Permissions | what it may access; permission rules it needs |
| Install command | exact command recorded BEFORE running |
| Smoke test | the acceptance check that must pass before first real use |
| Status | REGISTERED -> INSTALLED -> SMOKE-PASSED -> TRUSTED (or REJECTED) |
| Audit trail | OTel plugin events + /doctor prompt-audit availability |

## 2. The registry (Phase 2 entries)

| REG | Entry | Version pin | License | Evidence | Owner | Status target |
| --- | --- | --- | --- | --- | --- | --- |
| REG-001 | Claude Code (primary harness) | current stable at T0; auto-update PINNED (P04 rule) | Anthropic terms | OD+IV (S041) | orchestrator | TRUSTED after smoke checklist |
| REG-002 | Superpowers plugin | marketplace sha (v7.0.2, 2026-11-03) | MIT | PUB+COMPAT (S025/S045) | AG-1/AG-2 | INSTALLED T0 -> smoke -> TRUSTED |
| REG-003 | Matt Pocock Skills plugin | marketplace sha (2026-11-19) | MIT | PUB+COMPAT | AG-4/AG-6/AG-7 | same |
| REG-004 | Ponytail plugin | marketplace sha (2026-10-29) | MIT | PUB+COMPAT | AG-6 | same |
| REG-005 | anthropics/skills (skill-creator + doc skills) | marketplace sha (2026-11-16) | Apache-2.0 per README; verify per-skill LICENSE (C-P06-6) | VERIFIED SPEC | AG-2/orchestrator | same |
| REG-006 | Graphify (CONDITIONAL) | pin sha ONLY at activation; re-audit first (C-P06-3; root LICENSE file missing) | Apache-2.0 stated, file UNVERIFIED | PUB | AG-3/AG-5 | REGISTERED (not installed) |
| REG-007 | Archify (CONDITIONAL) | pin sha at activation (same-day commit 2026-11-21 diff-checked first) | Apache-2.0 (LICENSE verified) | PUB | AG-2 | REGISTERED (not installed) |
| REG-008 | uv | 0.13.x pinned in CI + lockfile | MIT/Apache-2.0 | PUB (S031) | AG-7 | TRUSTED (reproducibility chain) |
| REG-009 | just | current stable | CC0 | PUB (S044) | AG-2/AG-7 | TRUSTED (outer DAG) |
| REG-010 | Docker Desktop + buildx | Apple VMM + Rosetta ON; VM 8 GB; disk cap | Docker terms | OD (S031) | AG-7 | TRUSTED after 30-min smoke |
| REG-011 | GitHub Actions workflows (amd64 build + RUN_FLAGS smoke + determinism + size gate) | repo-committed; ubuntu-latest native x64 | - | VERIFIED (S031) | AG-7 | TRUSTED (amd64 oracle) |
| REG-012 | coverage.py 7.17.4 (build-time maps) | uv-locked | Apache-2.0 | PUB (S039) | AG-5 | TRUSTED |
| REG-013 | grimp 3.20 (import graph) | uv-locked | BSD-2 | PUB | AG-5 | TRUSTED |
| REG-014 | unidiff 1.0.1 (PRODUCT dependency) | requirements.lock | MIT | PUB (P04 whitelist) | AG-6 | product whitelist (D-020) |
| REG-015 | build_manifest_A1.py + quality-gate scripts | repo scripts/ | internal | VERIFIED AVAILABLE | A1 | TRUSTED |
| REG-016 | MCP servers | NONE registered by default (see Section 3) | - | - | orchestrator | EMPTY by decision |

Everything else considered this protocol (Codex CLI, Gemini CLI, Aider, OpenHands/Agent Canvas, goose,
DeepSeek DSH, Grok Build, Hermes Agent) is classified in file 01; none receives a registry slot beyond
"Hermes council lane" (CONDITIONAL, REG-017 placeholder - registered only if the principal supplies
multi-vendor keys and file 16 P2 gate passes).

## 3. MCP integration plan (Section 16 deliverable)

Default stance: NO MCP servers (reaffirms P04 file 05; D-034). Rationale: filesystem/git are CLI-covered;
every MCP server is an extra supply-chain + permission surface against a ~25 h clock.

| Trigger (observed failure) | Server to consider | Scope | Approval |
| --- | --- | --- | --- |
| A hosted results/leaderboard tracker becomes required | custom stdio server over official endpoints (S018/S019) | project (.mcp.json, committed, requires approval) | orchestrator + entry in this registry first |
| Repeated structured DB queries over the dossier beat grep | SQLite MCP server (read-only, dev tree only) | local scope | AG-2 proposal + smoke |
| A second harness must interoperate (Hermes lane) | Hermes MCP bridge OR Claude Code `mcp serve` as a tool source for Hermes | local | council note + DECISIONS entry |

Claude Code MCP mechanics (verified, S041): transports stdio/HTTP/SSE/WebSocket; scopes local (default) /
project (.mcp.json committed, requires approval) / user; `claude mcp add|list|get|remove`; disabled via
`disabledMcpServers`; permission rules `mcp__server__tool`; `claude mcp serve` exposes Claude Code itself
as an MCP server. DeepSeek's Anthropic-compatible endpoint IGNORES mcp_servers fields (documented) -
gateway-adjacent MCP expectations must not be assumed (S040).

## 4. Version pinning and supply-chain rules

1. Plugins: install from the OFFICIAL marketplace only; record the marketplace add command with a
   `#ref` pin; entry-level `sha:` (40-char) or archive `sha256` where available (verified marketplace
   reference, S045). Anthropic's own catalog pins SHAs "for nearly every entry" and refuses mismatched
   commits - mirror that practice for our internal entries.
2. Python deps: uv universal lockfile (`uv sync --locked`); product deps additionally in
   requirements.lock (kit convention). Base image pinned by multi-arch INDEX digest (P04 rule; the kit
   digest is an index digest - per-arch pinning fails cross-arch, verified R7-P04).
3. No floating `latest` anywhere that executes. Marketplace/catalog drift is re-checked at each
   protocol boundary (this file's delta check is the P06 instance).
4. Mirror hygiene (RES-01 standing rule): PyPI/npm/Docker Hub official registries only; SEO-spam
   skill mirrors documented in P04 apply to marketplace entries too - source URL must be the canonical
   repo.

## 5. Duplicate capability and conflict policy

- One capability, one owner tool: overlap check at REGISTRATION (Graphify vs Understand-Anything
  precedent - the overlap was a documented rejection reason, not a co-install).
- Skill namespace: plugin skills are directory-qualified; same-named personal/project skills are
  case-insensitive collisions - keep our project skills in .claude/skills/ with unique prefixes
  (rwx-*) so marketplace names never collide.
- skillOverrides ("off" / "name-only" / "user-invocable-only") is the documented lever if listing
  noise or duplicate triggers appear; listing budget is ~1% of context (verified) - 6 plugins is far
  under it.
- Hook/permission conflicts: hooks defined at multiple levels MERGE; managed policy cannot be
  overridden locally; our project-level gates live in committed .claude/settings.json and are
  inherited by every invocation (Codex layered-config idea, implemented on verified Claude Code
  mechanics).

## 6. Skill/audit trail (Section 5 investigation requirements)

- OTel events plugin_installed / plugin_loaded / skill_activated + hook_execution_* give the
  machine-readable audit; enable CLAUDE_CODE_ENABLE_TELEMETRY with OTLP exporter in USER/managed
  settings (repo settings cannot set exporter vars - verified R7).
- /doctor prompt-audit + /skill-doctor for unused/high-cost skills (verified R6); /permissions for
  rule review.
- Every install appends a row to EXECUTION_HISTORY (ENTRY convention) + a registry status change here.
  Installation is never silent (P04 Section 11 rule carried forward).

## 7. Installation ledger procedure (T0)

1. Record REG entry (fields above) -> 2. run install command with pin -> 3. review the mandatory
   trust inventory ("Will install" component list) -> 4. run the smoke test -> 5. status ->
   SMOKE-PASSED; 6. EXECUTION_HISTORY entry. A failed smoke = REJECTED this sprint (skip-cost
   documented in P04 file 12; do not debug installs on the sprint clock beyond 15 min).
