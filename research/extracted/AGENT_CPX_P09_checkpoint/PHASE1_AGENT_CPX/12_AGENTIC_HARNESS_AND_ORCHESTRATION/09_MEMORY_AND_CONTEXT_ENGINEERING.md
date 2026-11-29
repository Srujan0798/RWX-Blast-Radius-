# 09 — Memory and context engineering
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## Source-of-truth architecture (D-38)
**One source of truth: the `main` branch of the dev repo.** Every agent starts from a known commit; the task card names it (`inputs: main@<sha>`). Nothing outside git is authoritative.

```
main@sha ─┬─ CLAUDE.md / AGENTS.md   project rules (< 200 lines; A1 writes)        ← architecture memory
          ├─ DECISIONS.md            D-xx with evidence (A1 writes)                 ← decision memory
          ├─ contracts/              frozen interfaces after N2                     ← architecture memory
          ├─ ops/taskgraph.json      tasks, owners, status (A1 writes)              ← task / workflow memory
          ├─ ops/events.jsonl        append-only events (hook writes)               ← execution history
          ├─ ops/reliability.csv     per task class × model first-pass results     ← workflow memory
          ├─ research/               claims with source IDs + quotes               ← research memory
          └─ dossier (this P01–P06 tree, read-only reference)                      ← project memory
```

**Contradictory versions are prevented structurally:**
- Only A1 writes CLAUDE.md, DECISIONS.md, contracts/ and taskgraph.json; the guard hook enforces this.
- Worktrees branch from `main` (S-130), so a worker can never act on an architecture version that was never merged.

## Memory types → storage
| Type | Storage | Lifetime | Writer |
| --- | --- | --- | --- |
| Session | harness context window (compaction default) | one session | harness |
| Agent | **none persistent** (subagent `memory:` unset; auto memory off) | — | — |
| Task | task card + task comments in taskgraph.json | until done | owner (comment), A1 (status) |
| Workflow | 4 loop templates (08) + reliability.csv | Phase 2 | A1 |
| Project | dossier + README | permanent | A1 |
| Research | `research/*.md` with S-xxx IDs + exact quotes | permanent | A1/A2 |
| Architecture | CLAUDE.md, contracts/ | versioned | A1 |
| Decision | DECISIONS.md | append-only | A1 |
| Execution history | events.jsonl + git log | append-only | hook |
| Cross-model context transfer | **files, not chat:** the Codex reviewer reads the same card, diff and evidence pack from disk | — | — |

## Options evaluated
| Option | Verdict | Reason |
| --- | --- | --- |
| Git-backed memory | **RECOMMENDED** | versioned, diffable, survives crashes; already the memory of P01–P06 |
| Markdown | **RECOMMENDED** for rules/decisions | read natively by every harness (CLAUDE.md, AGENTS.md: S-133, S-148, S-151) |
| Structured JSON | **RECOMMENDED** for task state | validated by `taskgraph.py` (E-P6-3) |
| SQLite | REJECTED for Phase 2 | needed only for concurrent writers or a daemon dispatcher (Hermes Kanban uses it, S-149); we have one writer (A1) |
| Vector retrieval | REJECTED | corpus is small; just-in-time `rg` is exact and deterministic; Anthropic notes the CC hybrid of up-front CLAUDE.md + grep/glob (S-157) |
| Knowledge graph | REJECTED as memory | graph structure needed only in product maps (built by code), not for agent memory |
| Hybrid retrieval | not needed | — |
| Context compression | default compaction only; Headroom OPTIONAL-OFF (05) | over-aggressive compaction "can result in the loss of subtle but critical context" (S-157) — mitigated because state lives in files |
| CC auto memory / Hermes MEMORY.md / Claude-Mem | REJECTED | memory outside git = unreviewed state; Hermes snapshot is frozen per session and capped at 2,200 chars (S-149); CC auto memory loads 200 lines/25 KB of a file we don't review (S-133) |

## Context engineering rules
| Rule | Source |
| --- | --- |
| "smallest possible set of high-signal tokens" → card + listed inputs only | S-157 |
| Context rot: recall falls as context grows → fresh subagent per task, not one long session | S-157 |
| Subagents return 1,000–2,000-token summaries; detail stays on disk | S-157 |
| Structured note-taking: task comments + events.jsonl are the agent's notes, persisted outside the window | S-157 |
| CLAUDE.md < 200 lines; path-scoped `.claude/rules/` for area rules (maps/, selector/) | S-133 |
| Share full context for coupled decisions (Cognition principle 1): cards link the D-xx they depend on; tightly coupled work (N6 → N9) stays with **one owner** | S-158 |
| Skill bodies loaded on trigger only (progressive disclosure) | S-136 |

## Continuity across compaction and crashes
- After compaction or a crash, the agent re-reads its card, `git status` and the last 20 events, and nothing else (Anthropic's note-taking pattern, S-157).
- A1 rebuilds global state from `taskgraph.py --log ops/events.jsonl`. Illegal transitions are rejected (E-P6-3: 1/1 seeded violation detected).
