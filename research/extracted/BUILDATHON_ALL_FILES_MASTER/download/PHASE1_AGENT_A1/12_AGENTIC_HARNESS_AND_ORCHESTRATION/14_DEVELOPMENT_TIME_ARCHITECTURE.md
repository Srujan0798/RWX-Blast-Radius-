# 14 — DEVELOPMENT-TIME ARCHITECTURE (LAYERS 1-9)

P06 FILE 14 | AGENT A1 | 2026-11-21 | Protocol Section 11 executed: the nine-layer implementation
design. For every layer: Responsibility / Inputs / Outputs / Interfaces / State / Failure handling /
Security boundary / Dependencies / Implementation candidate. Section 3 gives the protocol-permitted
simplification with its justification.

## 1. Diagram

```
L1 COMMAND & DECISION AUTHORITY (Central Protocol Orchestrator + A1)
   |  contracts, merges, adjudication, submission authority
L2 MULTI-MODEL INTELLIGENCE COUNCIL (independent premium drafts -> adjudication; Hermes lane CONDITIONAL)
   |
L3 HIERARCHICAL AGENT RUNTIME (AG-1..AG-7 in Claude Code: agents/, worktrees, subagents, model routing)
   |                                    |
L4 SKILL/TOOL/PLUGIN REGISTRY      L5 HARNESS & EXECUTION ENVIRONMENT
   (6 activated / 24 rejected;        (hooks+skills+headless+SDK; just outer DAG;
    pinning, smoke, audit)             Docker amd64 replay; CI oracle)
   |                                    |
L6 MEMORY & PROJECT STATE (dossier = truth: git + ledgers + JSONL events + manifest)
   |
L7 TASK GRAPH & EVENT ORCHESTRATION (task_graph.json + guards g0-g6 + loops L1-L8)
   |
L8 EVALUATION & OBSERVABILITY (gates, AG-4, CI required checks, OTel, failure taxonomy)
   |
L9 PRODUCT ENGINEERING & INTEGRATION (maps pipeline, selector, packaging, submission ladder)
```

## 2. Layer specifications

### LAYER 1 — COMMAND AND DECISION AUTHORITY
- Responsibility: architecture ownership, task ownership, integration approval, council adjudication,
  final decisions, submission authority (protocol Section 8 list).
- Inputs: ledger tails, gate results, lane escalations, official pages (re-verified each protocol).
- Outputs: contracts, DECISIONS entries, merges, submissions, dossier seals.
- Interfaces: delegation contracts; just submit (guarded); ledger merges.
- State: the tree + ledgers (no private state).
- Failure handling: escalation ladder terminus; rollback authority (g7).
- Security boundary: owns all approval gates (file 12 Section 7).
- Dependencies: L7 event log (it must see what happened), L8 (it must trust gates).
- Implementation candidate: orchestrator session(s) + A1 authoring lane (operating now, P01-P06).

### LAYER 2 — MULTI-MODEL INTELLIGENCE COUNCIL
- Responsibility: independent reasoning on total-loss-stake decisions; disagreement resolution WITHOUT
  voting.
- Inputs: agenda + brief file (identical for all members) + evidence pointers.
- Outputs: independent draft artifacts + adjudication record (DECISIONS entry).
- Interfaces: brief template (file 09 Section 6); Hermes lane IF keys (CONDITIONAL).
- State: none between sessions (isolation is the design).
- Failure handling: degenerate-council rule (single family); re-draft with adversarial framing once;
  uncertainty logged.
- Security boundary: no shared context between members; no tool access needed (pure reasoning) except
  dossier reads.
- Dependencies: L1 (convenes + adjudicates), model access (principal, R-028).
- Implementation candidate: 2 premium Claude Code sessions with isolated contexts; Hermes sessions
  with other families when available.

### LAYER 3 — HIERARCHICAL AGENT RUNTIME
- Responsibility: AG-1..AG-7 execution per tier mapping (file 04).
- Inputs: contracts; Outputs: artifacts + events; Interfaces: .claude/agents/*.md, worktrees, hooks.
- State: lane worktrees + auto memory; never decision state.
- Failure handling: retry policies (file 10 Section 5); escalation ladder.
- Security boundary: per-lane permission model (file 12 Section 1).
- Dependencies: L4 (skills/tools), L5 (harness mechanics), L6 (memory), L7 (graph).
- Implementation candidate: Claude Code subagents + lane sessions (verified mechanics, S041).

### LAYER 4 — SKILL, TOOL AND PLUGIN REGISTRY
- Responsibility: what may run where, pinned how, audited by what (file 06).
- Inputs: catalogue + audit (file 05); Outputs: registry entries + installed/trusted set.
- Interfaces: marketplace commands; OTel audit events; smoke tests.
- State: registry table (file 06 Section 2) + install ledger rows.
- Failure handling: failed smoke = REJECTED this sprint (15-min debug cap).
- Security boundary: official marketplace only; sha pinning; trust inventory review.
- Dependencies: L5 (Claude Code plugin system), L1 (approvals).
- Implementation candidate: file 06 as the registry of record + .claude/settings.json gates.

### LAYER 5 — HARNESS AND EXECUTION ENVIRONMENT
- Responsibility: controlled execution for every agent invocation + the measurement backbone.
- Inputs: briefs; Outputs: code/artifacts/run captures; Interfaces: hooks, just recipes, CI, Docker.
- State: run captures + event log + worktrees.
- Failure handling: gate FAIL -> loops (file 08); CI wins parity disputes (R-004).
- Security boundary: sandbox + deny-first rules + protected paths (file 12).
- Dependencies: MacBook allocator (file 07 Section 7); L4 entries.
- Implementation candidate: Claude Code (inner) + just + GitHub Actions + Docker/Rosetta (outer).

### LAYER 6 — MEMORY AND PROJECT STATE
- Responsibility: single source of truth; persistence across sessions/models/protocols (file 09).
- Inputs: artifacts, decisions, events; Outputs: consistent tree + ledgers + manifest.
- Interfaces: file paths in briefs; ledger merge procedure; MANIFEST regeneration.
- State: the dossier tree itself (versioned by git).
- Failure handling: replay from event log; append-only corrections (never silent rewrites).
- Security boundary: protected P01-P05 paths; single-writer.
- Dependencies: git; L1 merges.
- Implementation candidate: current tree + JSONL event log + (optional P2) FTS5 index.

### LAYER 7 — TASK GRAPH AND EVENT ORCHESTRATION
- Responsibility: WHAT/WHEN/WHO/DEPENDS/ACCEPT (file 11).
- Inputs: phase plan (file 17), E-xx queue; Outputs: scheduled tasks + events.
- Interfaces: task_graph.json; graph-check recipe; guards g0-g6.
- State: graph JSON + event log.
- Failure handling: blocked propagation; dynamic generation rules (depth-1 follow-ups).
- Security boundary: hooks enforce phase guards; just gates enforce transitions.
- Dependencies: L3 owners; L5 recipes; L6 persistence.
- Implementation candidate: task_graph.json + 30-line topological scheduler + justfile.

### LAYER 8 — EVALUATION AND OBSERVABILITY
- Responsibility: make every iteration measurable; catch regressions; classify failures (file 13).
- Inputs: events, runs, CI, OTel; Outputs: metrics rollups, reviews, red-team inputs.
- Interfaces: gates; review minutes; OTel; transcripts.
- State: ledger + minutes + run captures.
- Failure handling: failure classes -> playbook rule (evidence-gated).
- Security boundary: read-only over other layers' artifacts.
- Dependencies: L5 mechanics; L7 events.
- Implementation candidate: CI workflows + gate scripts + AG-4 + OTel (P2 collector).

### LAYER 9 — PRODUCT ENGINEERING AND INTEGRATION
- Responsibility: build the actual RWX submission per the Mode-7 wall (file 15).
- Inputs: maps, contract, experiment results; Outputs: selector + maps + packaged image + submissions.
- Interfaces: P02 I/O contract; kit scorer; official RUN_FLAGS; submission ladder.
- State: product repo + BENCHMARK_LEDGER.
- Failure handling: g3/g4/g5 gates; rollback g7; freeze policy.
- Security boundary: the wall itself + product whitelist (D-020) + audit derivation chains.
- Dependencies: L3 lanes (AG-5/6/7), L5 measurement, L8 gates.
- Implementation candidate: the P04 file 14 pipeline, unchanged by P06 except verified mechanics.

## 3. Recommended simplification (protocol Section 11 permission, exercised)

The nine layers are ROLES, not nine software systems. Implemented on a single MacBook by 1+7 agents
in ~25 h, they collapse to exactly FOUR moving parts, each already verified:

| Software part | Implements layers |
| --- | --- |
| Claude Code configured per files 03/04/12 (agents, hooks, settings, skills) | L3 + L4-runtime + L5-inner |
| justfile + task_graph.json + gate scripts + CI workflows | L5-outer + L7 + L8-machine |
| The dossier tree + ledgers + event log (+ manifest scripts) | L1-L2 records + L6 + L8-human |
| The product repo + pipeline (maps/selector/package/ladder) | L9 |

The council (L2) needs NO software of its own - isolated sessions + a brief template. Nothing else is
built: no agent platform, no workflow engine, no graph engine, no memory service. This is the
"architecture sophisticated internally, minimal operationally" stance the protocol demands, and every
omission is evidence-backed (files 01/02/10/11 rejection registers).
