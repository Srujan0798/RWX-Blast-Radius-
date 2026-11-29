# 09 — MEMORY AND CONTEXT ENGINEERING

P06 FILE 09 | AGENT A1 | 2026-11-21 | Protocol Foundation 8 executed: persistent-intelligence subjects,
storage decisions with evidence, source-of-truth architecture, context compression, and cross-model
transfer. Headline decision: the DOSSIER IS THE MEMORY SYSTEM (D-032); we add conventions, not services.

## 1. The ten required memory subjects -> concrete stores

| Subject | Store | Mechanics |
| --- | --- | --- |
| Session memory | Claude Code session + transcript (~/.claude/projects/<project>/<session>.jsonl) | 30-day retention default; cleanupPeriodDays tuned; NOT decision state |
| Agent memory | auto memory (MEMORY.md index + topic files, per-project) + subagent `memory: project` frontmatter | index caps: first 200 lines / 25KB at session start (verified); topic files on demand |
| Task memory | task-graph JSON + delegation contracts + event log | every task's outcome is an event; contracts live in TASK_GRAPH.md |
| Workflow memory | sprint playbook skill (skill-creator authored, versioned) + justfile recipes | recipe = workflow that passed twice; playbook bumps on evidence only |
| Project memory | the dossier tree (README, ledgers, MANIFEST, all protocol directories) | git history = full back-history; sha256 manifest = integrity |
| Research memory | SOURCE_REGISTER + bibliography (R001-R044) + evidence-classed claims per file | corrections append-only (D-023/D-026/C-P06-5 precedent) |
| Architecture memory | P04 file 01/07 + this dossier file 02 + DECISIONS entries | contracts change only via ledger |
| Decision memory | DECISIONS.md (append-only, D-001..) | status changes are new entries |
| Execution history | EXECUTION_HISTORY.md + JSONL event log | human projection + machine log of the same events |
| Cross-model context transfer | structured handoff brief (Section 5 template) | file-based, vendor-neutral |

## 2. Storage evaluation (Section 8 required subjects, decided with evidence)

| Candidate | Verdict | Reason (URL-anchored in S043) |
| --- | --- | --- |
| Git-backed memory | ADOPT (primary) | officially endorsed pattern for long-running agents (Anthropic effective-harnesses: progress files committed to git with descriptive messages, recovery from git); we have run it P01-P05 |
| Markdown memory | ADOPT | native conventions (frontmatter + imports + .claude/rules/); auto-memory itself uses markdown+frontmatter |
| Structured JSON state | ADOPT (task graph, map contracts, config records) | machine-checkable; schema-validated by gate scripts |
| SQLite | ADOPT-CONDITIONAL | FTS5 verified capable (bm25/phrase/prefix/NEAR, trigram) for our corpus scale; build ONLY if ledger retrieval pain is measured (P2) |
| JSONL event log | ADOPT | spec-endorsed log format (jsonlines.org); event-sourcing replay (S044) |
| Vector retrieval | REJECT | corpus = a few hundred documents; FTS5 feature set covers that scale; no measured retrieval failure exists |
| Knowledge graphs | REJECT this sprint | mem0/Letta/Zep/HippoRAG evaluated on dialogue/RAG corpora (LOCOMO/DMR/LongMemEval) - wrong problem class; KG setup cost exceeds benefit in ~25 h |
| Hybrid retrieval | REJECT (vector part) / keep grep+FTS option | same evidence |
| Context compression | ADOPT as discipline (Section 4) | official compaction semantics + context-rot guidance |
| External memory services/plugins | REJECT | claude-mem precedent (D-018) + no official endorsement; native auto memory + dossier cover the documented use cases |

## 3. Source-of-truth architecture (no contradictory architecture versions)

1. THE TREE IS THE STATE. Any fact used for a decision must exist in the tree (charter rule, now
   enforced by routing: briefs pass PATHS, not recollections).
2. Every agent starts from: README (directory map) -> ledger tails -> the specific files its brief
   names. Nothing else is assumed.
3. Durable conclusions go to files BEFORE compaction ends a session (compaction re-injects
   CLAUDE.md/auto-memory/plan files and summarizes conversation-only text away - verified; this is
   THE mechanism that makes sessions interchangeable).
4. Single-writer ownership (file 04 Section 4) prevents concurrent mutation; ledgers merge only
   through the orchestrator; agents never keep private decision state (R-027 guard).
5. Integrity: MANIFEST sha256 at every protocol seal; placeholder scan at every gate.

## 4. Context compression practices (adopted)

- Keep CLAUDE.md minimal (pointer to dossier rules, not their text); use .claude/rules/ with paths:
  scoping for lane-specific conventions.
- Briefs carry pointers + tails; premium sessions target <= ~40k tokens input (file 03 Section 6).
- /compact with focus instructions when a session nears limits; /clear between unrelated tasks;
  /autocompact threshold set; autoCompactWindow per long-lived subagent where supported.
- Skill bodies load on invocation only; metadata listing is the standing cost (~1% context budget,
  verified) - 6 plugins stays under budget.
- Long reads are delegated to subagents so file contents stay out of the main context (official
  pointer-vs-contents pattern; MEMORY.md-style index + on-demand topic files).
- MEMORY.md-scale caps respected for any index-style file we author (200 lines / 25KB).

## 5. Memory checkpoints (operating procedure)

| Trigger | Action |
| --- | --- |
| End of any lane session | agent writes: (a) updated artifact(s); (b) event-log entry; (c) if decisions were made, a PROPOSED ledger entry for the orchestrator; (d) auto-memory topic notes for lane-specific conventions |
| Before any compaction | durable conclusions already in files; conversation-only insights promoted to a file first |
| Protocol boundary | orchestrator merges ledger proposals, regenerates manifest, appends EXECUTION_HISTORY (P01-P05 cadence, unchanged) |
| Crash/interrupt | recover from last completed event in the JSONL log + git status; never restart from memory (LangGraph checkpoint idea implemented as log replay) |

## 6. Cross-model context transfer (Section 8 required subject)

- Status: NO official standard exists (R4: cross-vendor transfer unaddressed in Claude Code docs,
  agents.md, or Anthropic platform docs - UNVERIFIED territory; PRACTICE-ONLY).
- Adopted practice: the handoff brief template - CONTEXT (project one-liner + phase), STATE (tree
  paths + ledger tails), TASK (objective/output/boundaries/acceptance), RULES (evidence classes,
  V-rules, anti-fabrication), BUDGET (tokens/turns/wall-clock). The brief is written to a file
  (worktree or briefs/ dir), so ANY harness/model can consume it verbatim - this is what makes the
  Hermes council lane (file 01) feasible without shared memory infrastructure.
- Council isolation note: independent drafts receive the SAME brief file and nothing else - shared
  context between council members is prohibited by design (file 02 Mode 1), which this template makes
  mechanical.

## 7. What would change these decisions (pre-registered triggers)

- Measured retrieval failure over ledgers (agent spends > ~5 min locating a known fact twice) ->
  build the FTS5 index (P2, REG slot).
- Principal supplies multi-vendor keys -> cross-model transfer becomes a TESTED path (run the same
  brief through two families; record divergence in the council measurement, file 13).
- Corpus grows beyond a few hundred active documents (unlikely at dossier scale) -> revisit vector
  retrieval with a measured benchmark, not before.
