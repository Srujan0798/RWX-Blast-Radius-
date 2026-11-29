# 06 — Tool, skill, plugin and MCP registry
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Registry rule (D-35):** anything not listed here is not loaded. A new entry needs A1 approval, a pinned version, a licence check and an acceptance test. Everything here is **development-time only**; nothing crosses into the product (15).

## A. Skills on disk in the dev repo (8, + 1 on demand)
Format: Agent Skills spec. `name` is 1–64 characters (lowercase, digits, hyphens) and matches the directory; `description` is ≤ 1,024 characters; the body is < 500 lines / < 5,000 tokens recommended (S-136). Location: `.claude/skills/<name>/SKILL.md`, mirrored to `.agents/skills/<name>/SKILL.md` for Codex and Grok Build (S-148, S-151).

| Skill | Origin | Pin | Loaded when (description trigger) | Used by |
| --- | --- | --- | --- | --- |
| test-driven-development | Superpowers (MIT) copy | blob 46838cc9 @ 22f0b463 | implementing a feature or bugfix | A4, A6, A7 |
| systematic-debugging | Superpowers copy | blob 62fc752a | a test fails | A3–A7 |
| verification-before-completion | Superpowers copy | blob 7d45333c | before status → review | all workers |
| writing-plans | Superpowers copy | blob 4cf0275d | decomposing a DAG node | A1 |
| rwx-task-protocol | **ours** | git | every task: card fields, ownership, 5-line return | all |
| rwx-compliance-check | **ours** | git | touching maps, selector rules, Dockerfile | A2, A1 |
| rwx-eval-run | **ours** | git | evaluating a selector candidate | A6, A5 |
| rwx-review | **ours** (includes the re-authored Ponytail "remove, don't add" lens and the gstack checklist idea; no copied text) | git | G1/G2/G3 and diff review | A2 |
| diagram-design (on demand) | Diagram Design (MIT) copy | d74d8c2d | a docs task asks for an SVG | A7 |

The copies keep their upstream MIT notice in `.claude/skills/THIRD_PARTY.md`. The size of the 4 copied bodies (measured): 9,578 + 9,530 + 3,646 + 10,335 bytes, about 8 k tokens in total at 4 characters per token (an estimate). They are loaded only when triggered, through progressive disclosure (S-132, S-148).

**Not loaded as skills:** Graphify is a CLI tool (0 SKILL.md, E-P6-2). Karpathy's guidance is re-authored as 4 lines in CLAUDE.md, because the repo has no licence file.

## B. Plugins
**None installed (RECOMMENDED).** Reasons:
- Several catalogue plugins install hooks on global events. Per E-P6-2:
  - Superpowers: SessionStart.
  - Ponytail: SessionStart, SubagentStart, UserPromptSubmit and PreToolUse.
  - Claude-Mem: 10 events and 4 MCP files.
  - ECC: 8 events.
- Plugin subagents ignore `hooks`, `mcpServers` and `permissionMode` (S-130), so plugins also cannot carry our controls.

## C. Hooks (2, project scope, `.claude/settings.json`)
| Hook | Event | Effect | Fail mode |
| --- | --- | --- | --- |
| `guard.py` | PreToolUse (Edit, Write, Bash) | **blocks** (exit 2, S-131): (1) writes outside the current task's `outputs`; (2) any write to or execution of `kit/` and the starter archive; (3) `git push` to `main` by non-A1; (4) network commands (`curl`, `pip install`) outside the setup task | fail **closed**: if the task card can't be read, block |
| `log_event.py` | PostToolUse, PostToolUseFailure, SubagentStart/Stop, Stop | appends 1 JSON line to `ops/events.jsonl` (time, session, agent, tool, exit, files) | fail **open**: logging never blocks work; a missing line is detected by seq gaps |

Hooks are deterministic code (the protocol's control plane). Any new hook requires A1 approval (D-36).

## D. MCP servers
**None in Phase 2 (RECOMMENDED).**
- MCP servers run **outside** the Claude Code bash sandbox (S-135).
- Their tool definitions consume context.
- Every need is met by a CLI: `gh` for GitHub, `git`, `docker`, and plain HTTP reads for docs.
- Condition for adding one: a task that a CLI cannot do, approved by A1, with a pinned version and a read-only scope.

## E. CLI tools (dev host)
| Tool | Purpose | Pin / check at T0 | Evidence class |
| --- | --- | --- | --- |
| `claude` (Claude Code) | primary harness | record `claude --version`; stable channel | OFFICIALLY DOCUMENTED, UNTESTED on Mac |
| `codex` | second-family reviewer, `codex exec` read-only | record version | OFFICIALLY DOCUMENTED (S-146), UNTESTED |
| `grok` (Grok Build) | fallback harness | only if CC is unavailable | OFFICIALLY DOCUMENTED (S-152), UNTESTED |
| `git` ≥ 2.5 (worktrees) | isolation, history, memory of record | — | measured: worktree create 0.13–0.15 s, 17.4 MB each (E-P6-4) |
| `gh` | Actions runs (x64 CPU timing), PRs | auth by human | — |
| Docker Desktop | amd64 image builds under scorer flags | Apple Virtualization + Rosetta; 10 GB VM (P04) | PLATFORM-DEPENDENT |
| `uv` + `graphifyy==0.9.114` | gated N3 cross-check (S08) | PyPI version | PUBLICLY IMPLEMENTED |
| Python 3.13, pytest, coverage.py | maps, corpus labelling, eval | pinned in `requirements-dev.txt` (never in the image) | — |
| `taskgraph.py` | control plane validator/scheduler | this dossier, E-P6-3 | INDEPENDENTLY VERIFIED on the sandbox (6/6 seeded faults caught) |

## F. Duplicate-capability and conflict checks (applied)
| Capability | Candidates | Kept | Rule |
| --- | --- | --- | --- |
| engineering methodology | Superpowers, Matt Pocock, Agent Skills, ECC, BMAD, GSD | Superpowers subset | one methodology only (P04) |
| code map | Graphify, Understand Anything, our stdlib builder | stdlib builder (product); Graphify (dev cross-check) | deterministic over LLM-derived |
| memory | Claude-Mem, CC auto memory, git dossier | git dossier | one source of truth (09) |
| context reduction | Headroom, Caveman, `pytest -q` | `pytest -q -rf` + summariser | measured need first |
| diagrams | Diagram Design, Archify | Diagram Design | one tool |
| review lens | Ponytail, gstack | patterns inside rwx-review | no hooks |

**Skill auditing at T0:**
- Compute `sha256` of every file under `.claude/skills` and `.agents/skills` and compare with this table.
- `ls ~/.claude/skills ~/.agents/skills` must show no user-level skills that could be invoked; subagents can invoke unlisted user skills (S-130).
