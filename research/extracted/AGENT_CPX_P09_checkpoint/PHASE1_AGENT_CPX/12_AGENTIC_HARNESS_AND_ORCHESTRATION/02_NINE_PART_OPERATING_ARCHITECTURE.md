# 02 — Nine-part operating architecture
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

This file has two parts. **Part A** answers the protocol's questions for each of the nine operating parts. **Part B** specifies the nine implementation layers (protocol §11), each with its nine fields. P04's file 01 mapped the nine parts to RWX responsibilities; this file refines that mapping and does not replace it.

**Design stance (RECOMMENDED):** "find the simplest solution possible, and only increase complexity when needed" ([Anthropic, Building effective agents, S-155](https://www.anthropic.com/engineering/building-effective-agents)). The heavy lifting stays in deterministic code and tests; models fill bounded roles.

## Part A — the nine parts

### 1. Council of Kangs (multi-model council)
| Question | Answer | Evidence |
| --- | --- | --- |
| When should models reason independently? | Only for decisions that **no executable test can settle**: architecture choices (D-level), interpretation of an official rule (08/06), research claims, and the three gates G1–G3. The reviewer receives the artifact plus evidence, **not** the author's reasoning, which avoids anchoring. | S-155 (use multiple perspectives only "when multiple perspectives… are needed") |
| When should they collaborate? | Sequential critique: author → independent review → author response → A1 decides. **No debate rounds.** | Debate's gains are mostly explained by majority voting, and debate alone does not improve expected correctness (S-163). Multi-agent debate underperforms self-consistency at an equal number of responses (S-160, Table 7). |
| When is one model enough? | Every task with an objective acceptance test (most code, all mechanical work). The test is the judge. | Self-correction without external feedback does not improve, and can degrade, reasoning (S-160) |
| How do we prevent correlated failures? | (1) Use a **different family** for review (Claude ↔ GPT). (2) Resolve by tests and evidence, never by agreement. (3) The reviewer never sees the author's chain of reasoning. Kimi or other models join only after access is verified (UNTESTED). | Errors correlate strongly, even across providers; larger models are more correlated (S-162). LLM judges prefer their own outputs (S-165) and show position and verbosity bias (S-168). |
| How do we avoid token waste? | The council convenes only at G1, G2, G3 and for D-level decisions (estimated ≤ 8 sessions in Phase 2). No standing council. | Multi-agent systems use "about 15× more tokens than chats" (S-156) |
| How do we measure whether the council helps? | Review yield = findings that changed a test or rule **and** exposed a defect confirmed by a test, divided by reviews. Two consecutive gates with yield 0 → shrink to the A2 checklist only. | metric defined here (13); no published RWX number exists |

**Decision mechanism (D-33):** tests and authoritative evidence decide. LLM findings are advisory until tied to a failing test, an official rule or a reproducible measurement. **Majority voting is not used.**

### 2. Hierarchical orchestration (T1–T4)
There are 7 agents across 4 tiers. Details in 04; summary:
- T1: A1, under the human lead.
- T2: A3 and A4.
- T3: A5, A6 and A7.
- T4: A2 plus deterministic gates (CI, eval harness, validator).

Supervision without redoing work: seniors read **the acceptance result and the diff summary**, not the worker's whole trace. They re-enter a task only on failure (08).

### 3. Research integration
The research loop (08) produces **hypotheses with IDs** (H-xx, P05 file 15). It never produces code directly. A hypothesis becomes a DAG node only with a pass/fail test (P05 file 16). Citations are kept as source IDs (S-xxx) in task cards. Research findings and assumptions are separated by evidence class.

### 4. Skills (30-item catalogue)
- Of the 30 skills, 2 are loadable: 4 SKILL.md files copied from Superpowers, plus Graphify behind a gate.
- 1 is on demand (Diagram Design) and 1 is optional-off (Headroom).
- 3 are re-authored as patterns (Karpathy, Ponytail, gstack), 1 is format reference (Anthropic Skills), and 22 are ignored or rejected.
- Details in 05 and 06.

### 5. Harness and loop engineering
- Claude Code is the primary harness.
- Codex runs as a separate read-only reviewer process.
- Grok Build is the fallback.
- Hermes and DSH contribute patterns only.

Every loop has a start condition, a stop condition and a turn/retry budget (07, 08).

### 6. Graph engineering
- **No graph engine.** Phase 2 has 20 nodes and at most 3 useful concurrent streams.
- A 168-line validator handles cycles, ownership, critical path and scheduling in ≈ 40 ms (E-P6-3).
- A graph engine becomes justified only with conditional, long-running, resumable branches beyond what a JSON file and git can hold (11).

### 7. Dual layer
The development layer may use anything allowed. The product layer is stdlib Python, precomputed maps, Dockerfile and docs (D-19, D-34). A CI check enforces the boundary (15).

### 8. Memory and state
- **Git is the single source of truth.**
- Supporting state: CLAUDE.md/AGENTS.md (< 200 lines), DECISIONS.md, `ops/taskgraph.json`, `ops/events.jsonl` and per-task cards.
- Harness auto-memory is off (09).

### 9. Deterministic control plane
- **What work** is required: the task graph.
- **When** it can run: dependencies resolved and an owner free under the cap.
- **Who** owns it: the owner field, plus path ownership (F6).
- **What it depends on**: the deps field.
- **Whether it is accepted**: the acceptance test exits 0 and the reviewer differs from the owner (F7).

Covered in 10.

## Part B — the nine layers
Implementation candidates are RECOMMENDED for Phase 2 unless marked otherwise.

| Layer | Responsibility | Inputs | Outputs | Interfaces | State | Failure handling | Security boundary | Dependencies | Implementation candidate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 Command & decision authority | architecture, merges to `main`, gate decisions, submission | gate reports, DAG status, evidence | decisions D-xx, merges, submission record | git (protected `main`), DECISIONS.md | DECISIONS.md, `ops/final_pick.md` | undecidable → mark UNRESOLVED (18); never guess | only L1 merges to `main` and submits | L7, L8 | human lead + A1 (Claude Code, top model) |
| L2 Multi-model council | independent review at gates and D-level decisions | artifact + evidence pack (no author reasoning) | findings, each tagged test / rule / measurement | `reviews/*.md` | review files in git | reviewer unavailable → same family, fresh context (weaker; recorded) | read-only sandbox, no product writes | L6 evidence | Codex CLI `codex exec` read-only (S-146) |
| L3 Hierarchical agent runtime | run the agents with bounded scope | task card | diff in own worktree + task comment | CC subagents / `claude -p --bare` | worktree per task | `maxTurns` reached → `failed` → retry ≤ budget → escalate | path ownership; one worktree per task | L5, L7 | CC subagents with `isolation: worktree`, depth 1, ≤ 3 concurrent (S-130) |
| L4 Skill, tool & plugin registry | load only the skill relevant to the task | task class | loaded SKILL.md (progressive disclosure) | `.claude/skills/`, `.agents/skills/` | 05 CSV + pinned blob hashes | skill missing → task runs without it (logged) | text-only skills; no third-party hooks/MCP | L6 | 4 copied + 4 own project skills (06) |
| L5 Harness & execution environment | shell, files, tests, containers | commands | results, logs | CC Bash/file tools; Docker; GitHub Actions x64 | none (stateless) | tool error → PostToolUseFailure event logged; exit 75/78 semantics (10) | CC permission rules + bash sandbox; `disableBypassPermissionsMode`; deny reading `~/.ssh` (12) | — | Claude Code + Docker Desktop + GH Actions |
| L6 Memory & project state | known project state for every agent | commits, decisions, events | CLAUDE.md, DECISIONS.md, task cards | git | git history | conflicting versions → L1 resolves; agents never edit DECISIONS.md | only A1 writes CLAUDE.md / DECISIONS.md | — | git + Markdown + JSON (09) |
| L7 Task graph & event orchestration | what / when / who / depends / accepted | taskgraph.json | ready set, schedule, state transitions | `taskgraph.py`, `events.jsonl` | JSON + append-only JSONL | invalid graph → exit 1, no dispatch; illegal transition rejected | only A1 edits taskgraph.json | L6 | `tools/taskgraph.py` (E-P6-3) |
| L8 Evaluation & observability | measure each iteration | test results, eval JSON, events, costs | metrics table, reliability ledger | `eval/run.py`, CC JSON `total_cost_usd`, OTel optional | `eval/results/*.json` in git | flaky result → quarantine list (R-38) | read-only on product | L5, L7 | pytest + our eval harness + JSONL metrics (13) |
| L9 Product engineering & integration | build the stdlib selector that ships | maps, contracts | Docker image, chosen commit | `Dockerfile`, scorer contract (08/03–04) | product repo tree | build fails under limits → block merge | **no dev-layer files cross** (15) | L1–L8 (dev only) | stdlib Python 3.13 on python:3.13-slim, linux/amd64 |

**Simpler-architecture note:** in practice L2–L4 are configuration files, not services, and L7–L8 are two scripts. This is allowed by the protocol ("sophisticated internally while remaining minimal operationally") and supported by S-155 and E-P6-3.
