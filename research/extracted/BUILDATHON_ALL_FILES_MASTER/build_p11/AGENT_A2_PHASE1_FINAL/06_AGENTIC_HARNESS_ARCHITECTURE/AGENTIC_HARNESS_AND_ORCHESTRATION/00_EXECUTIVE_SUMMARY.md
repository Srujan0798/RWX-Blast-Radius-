# 00 — EXECUTIVE SUMMARY

P06 FILE 00 | AGENT A1 | 2026-11-21 | Protocol P06 (Agentic Ecosystem, Harness Engineering & Autonomous
Development Architecture). Seven independent investigations (R1-R7) executed in parallel; all findings
URL-anchored with P06 Section 15 evidence classes. This file is the executive layer; details live in
files 01-18.

## 1. What P06 changed (corrections logged non-silently, V4)

| # | Correction | Effect |
| --- | --- | --- |
| C-P06-1 | DeepSeek officially ships an agent harness: "DeepSeek Harness (DSH) is now in developer preview" (api-docs.deepseek.com + deepseek-harness.github.io guide; dsh CLI + Web UI + Python SDK + plugins + MCP + memory + permission approvals). P04/D-019 stated "no harness exists". | DeepSeek verdict upgraded: CONDITIONAL backend + separately-evaluated DSH preview (P3). Access still UNTESTED (no key). |
| C-P06-2 | "Grok Build" is a REAL, OFFICIAL xAI product: docs.x.ai/build/overview - "coding agent for the terminal", Grok Build 1.0.77 stable, grok-4.7, install script, and documented subagents / worktrees / headless / AGENTS.md / skills+marketplaces / MCP / hooks / permissions / sandbox. P04 only knew the unaffiliated community grok-cli. | Grok verdict upgraded: OFFICIALLY DOCUMENTED / access UNTESTED; not adopted this sprint (P3). Community grok-cli remains SKIP. Anomaly logged: docs are branded "SpaceXSI Docs" (corporate meaning UNVERIFIED). |
| C-P06-3 | Graphify-Labs/graphify re-activated 2026-11-20 (P04 recorded "~6 months stale"). | CONDITIONAL verdict stands, but staleness note withdrawn; re-audit before any activation; root LICENSE file NOT FOUND (README-stated Apache-2.0, file-level UNVERIFIED). |
| C-P06-4 | Claude Code "# memory shortcut" REMOVED from current docs (changelog confirms add-then-remove); auto memory (MEMORY.md index + topic files) is now an officially documented feature. | Memory design (file 09) uses documented mechanics only. |
| C-P06-5 | Skeptical multi-agent-debate paper is arXiv 2311.17371 ("Should we be going MAD?"); 2311.08152 is a different paper (Multi-Agent Peer Review Collaboration). Citation hygiene enforced in files 01/02. | Council design cites the corrected ID. |
| C-P06-6 | anthropics/skills root LICENSE file not found at probed paths (README states Apache-2.0; per-skill licenses stand). | License verification moved into the activation acceptance procedure (file 06). |

## 2. The operating architecture in one line per part (details: file 02)

1. COUNCIL OF KANGS - ADOPT, BOUNDED: independent premium drafts -> single adjudication; majority
   voting forbidden AND evidence-weakest; 4-6 sessions max; token budget armed (15x multiplier evidence).
2. HIERARCHICAL ORCHESTRATION - ADOPT: four tiers realized as the standing seven agents AG-1..AG-7
   (P04), now with verified Claude Code subagent mechanics (concurrent cap 20, depth cap 3, isolation
   worktrees, per-agent model/permission/memory frontmatter).
3. RESEARCH-PAPER INTEGRATION - ADOPT: dossier + RULE_PROVENANCE remain the research memory; the
   research loop (file 08) formalizes discover -> read-original -> extract -> verify -> task-ify.
4. SKILLS/PLUGINS/TOOLS - ADOPT, 6 OF 30: activation architecture (file 05/06) with version pinning,
   permissions, acceptance smoke tests; 24 rejections preserved.
5. HARNESS & LOOPS - ADOPT: Claude Code primary (33 hook events, sandboxing, headless stream-json,
   Agent SDK, first-class worktrees, OTel); `just` outer DAG; GitHub Actions amd64 oracle; replay
   harness unchanged from P04.
6. GRAPH ENGINEERING - ADOPT, NO ENGINE: dev-time task DAG as JSON + topological sort + guarded FSM;
   product graphs remain the P04 precomputed tables G1-G5.
7. DUAL-LAYER INTEGRATION - ENFORCED: the Mode-7 wall (file 15) is unchanged in substance; product
   ships stdlib+unidiff selector + maps inside 20 MB; nothing agent-like crosses.
8. MEMORY & STATE - ADOPT: dossier-as-memory (git-backed markdown/CSV + JSONL event log + sha256
   manifest); vector DBs and external memory services rejected on evidence (file 09).
9. DETERMINISTIC CONTROL PLANE - ADOPT: guarded state machine + append-only JSONL event log +
   PreToolUse hooks (verified blocking) + CI required checks; no Temporal/Airflow/Dagster/Prefect.

## 3. Ecosystem verdicts (details + 15-category tables: file 01)

| System | Evidence class (P06 S15) | Verdict |
| --- | --- | --- |
| Claude Code | OFFICIALLY DOCUMENTED + INDEPENDENTLY VERIFIED (R1/R2/R6/R7 live fetches) | USE DIRECTLY - primary harness (D-031) |
| Hermes Agent (NousResearch) | OFFICIALLY DOCUMENTED + PUBLICLY IMPLEMENTED (MIT, v0.23.3, provider-agnostic, 6 execution backends, verified self-improving skill loop) | IDEAS CONFIRMED; CONDITIONAL second-lane/council harness IF principal supplies multi-vendor keys (UNTESTED) |
| DeepSeek (API + DSH preview) | OFFICIALLY DOCUMENTED / UNTESTED | CONDITIONAL cheap-tier backend via documented Anthropic-compatible endpoint (claude-opus* -> deepseek-v4-pro, claude* -> deepseek-flash); DSH evaluation = P3 |
| Grok Build (xAI official) | OFFICIALLY DOCUMENTED / UNTESTED | NOT ADOPTED this sprint (P3); community grok-cli SKIP (unaffiliated) |
| Codex CLI / OpenHands(Agent Canvas) / Aider / goose | PUBLICLY IMPLEMENTED | IDEAS ONLY (patterns absorbed: eval-loop, event-stream, git-per-edit, MCP tool layer) |
| Gemini CLI | PUBLICLY IMPLEMENTED (enterprise pivot) | SKIP (transition churn; unchanged from P04) |

## 4. Priority summary (details: file 16)

- P0 (must-have): T0 bootstrap stack (Claude Code config + permissions + hooks, `just`, uv, Docker
  config + 30-min smoke, CI workflow), replay harness, maps pipeline (G2/G1/G5), selector v1, mutant
  harness, submission ladder. All previously timeboxed in P04 file 14 - unchanged, now with verified
  mechanics.
- P1: activate 4 recommended skills, council sessions 1-4, RULE_PROVENANCE.md, CPU-thrift pass,
  playbook refinement loop.
- P2: conditional skills (Graphify re-audited / Archify), SQLite FTS5 ledger index, OTel collector,
  Hermes council lane (only with keys).
- P3/P-REJECTED: DSH + Grok Build evaluation, MCP servers (none by default), multi-harness federation,
  vector memory, agent platforms (ECC, BMAD, GSD, gstack...), Prefect/Dagster/Temporal/Airflow.

## 5. Acceptance gate status (P06 Section 17)

| Criterion | Status | Evidence |
| --- | --- | --- |
| Named agentic environments investigated | PASS | file 01 (A-D + deltas), R1/R2 reports |
| Available vs unverified distinguished | PASS | P06 S15 classes throughout; UNVERIFIED/NOT FOUND labels preserved |
| All 30 repositories considered | PASS | file 05 (30 rows, delta-checked 2026-11-21) |
| Model routing designed | PASS | file 03 (+ D-031/D-034) |
| Hierarchical responsibilities defined | PASS | file 04 (AG-1..AG-7 -> 4 tiers) |
| Harness architecture specified | PASS | files 06/07 |
| Autonomous loops bounded | PASS | file 08 (every loop has start/stop + iteration caps) |
| Memory and context continuity addressed | PASS | file 09 |
| Graph/task orchestration documented | PASS | files 10/11 |
| Security and permissions addressed | PASS | file 12 |
| Evaluation measurable | PASS | file 13 |
| Development and product layers separated | PASS | files 14/15 (two distinct diagrams) |
| Implementable on our hardware within the deadline | PASS | file 16/17 vs ~25.5 h remaining clock (R-002 update) |

STATUS: P06 COMPLETE (see EXECUTION_HISTORY ENTRY 045).
