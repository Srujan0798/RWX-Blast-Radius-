# 04 — HIERARCHICAL AGENT ARCHITECTURE (SEVEN AGENTS IN FOUR TIERS)

P06 FILE 04 | AGENT A1 | 2026-11-21 | Protocol Section 2 Mode 2 + Section 16 deliverable 4 executed:
the hierarchy is organized, delegation contracts fixed, and the "senior models supervise medium-tier
workers without redoing their work" pattern is specified with verified mechanics. Agent IDs AG-1..AG-7
are stable from P04; nothing here reopens their missions.

## 1. Four tiers -> seven agents

| Tier | Protocol responsibilities | Agents | Model tier (file 03) | Claude Code realization (verified mechanics) |
| --- | --- | --- | --- | --- |
| 1 — Chief architect | Overall strategy, architecture, task decomposition, critical decisions, integration approval | AG-1 Strategic Architect | premium | interactive session + .claude/agents/ag-1 consultations; owns architecture doc + phase-split record |
| 2 — Senior specialists | Research, algorithm architecture, code review, performance analysis, adversarial testing | AG-2 Technical Planner; AG-3 Research Authority; AG-4 Critical Reviewer / Red Team | standard (AG-2/AG-3), premium (AG-4) | .claude/agents/*.md with frontmatter: model, permissionMode, tools allowlist, memory: project, isolation: worktree |
| 3 — Execution agents | Bounded implementation, test creation, code modifications, documentation, benchmark prep | AG-5 Map Specialist; AG-6 Algorithm Engineer; AG-7 Benchmark & Reliability Operator | standard | same mechanism; lanes run in dedicated worktrees; single heavy container serialized via `just` |
| 4 — Verification agents | Independent validation, regression detection, acceptance checks, security & compliance review | AG-4 (gate owner) + MACHINE LAYER: just gate, CI required checks, manifest/placeholder scans, local scorer | premium (judgment) + scripts (arithmetic) | verification is never agent-only: gates run scripts; AG-4 signs artifacts, CI enforces merges |

Design note: Tier 4 is deliberately not a seventh fresh agent — independent validation is split between
AG-4 (semantic, premium) and deterministic machinery (arithmetic, structure, regression). Evidence
basis: verification failures are the dominant multi-agent failure cluster (MAST taxonomy, arXiv
2503.13657), and machine gates are the cheapest reliable verifier (V-rules, P01).

## 2. Delegation contract (every task, all tiers)

Fixed fields — inherited from the Anthropic multi-agent context-handoff lesson (vague briefs caused
duplicated work; S042) and the P06 Section 10 task schema (full record in file 11):

1. TASK_ID + OWNER + DEADLINE (wall-clock, not estimates).
2. OBJECTIVE — one sentence, outcome-phrased ("map CSV passes replay gate", not "look at coverage").
3. INPUT — explicit paths (never pasted dumps): dossier files, contracts, E-xx entries.
4. OUTPUT — artifact path + exact format + one worked example.
5. BOUNDARIES — files the agent may write (single-writer rule) + tools allowed + permissionMode.
6. ACCEPTANCE — the checkable predicate (script command or AG-4 criterion) that closes the task.
7. BUDGET — turns/effort/token cap; retry policy reference.
8. ESCALATION — where failures go (file 03 Section 5 ladder).

## 3. Supervision without redoing (the Mode 2 core question)

- Supervisors inspect ARTIFACTS + GATE OUTPUTS; they never re-execute a lane's task from scratch.
- AG-4 review is a GATE: written objection or pass, attached to the artifact; a pass carries the
  checked criteria list, not a paraphrase of the work.
- Failed acceptance -> task returns to its owner WITH the failure log and the contract unchanged
  (max 2 retries) -> then escalate per file 03 Section 5. The supervisor may rewrite the CONTRACT,
  never silently the artifact.
- Spot-check pattern for continuous supervision: ledger tails + manifest diffs + OTel token/cost
  counters reviewed at each protocol boundary (proven through P01-P05 cadence).
- No shadow execution: senior agents do not keep parallel copies of lane state; the tree is the only
  state (F8).

## 4. Ownership matrix (single-writer; others read)

| Artifact | Owner | Writers | Notable readers |
| --- | --- | --- | --- |
| Architecture doc + phase-split decision | AG-1 | AG-1 | AG-2..AG-7, orchestrator |
| TASK_GRAPH.md + gates + submission calendar | AG-2 | AG-2 | all |
| RULE_PROVENANCE.md + hypothesis register | AG-3 | AG-3 | AG-4, AG-6 |
| Review minutes / red-team reports | AG-4 | AG-4 | orchestrator |
| Maps + legality ledger | AG-5 | AG-5 | AG-6, AG-4 |
| selector.py + packing + parser | AG-6 | AG-6 | AG-4, AG-7 |
| BENCHMARK_LEDGER + CI workflows + submission log | AG-7 | AG-7 | all |
| Ledgers (DECISIONS/RISKS/EXECUTION_HISTORY/SOURCE_REGISTER) | orchestrator (merge) | any may PROPOSE entries | all |
| 12_ dossier (this directory) | orchestrator/A1 | A1 | all |

Append-only ledgers accept proposals from any agent but are merged only by the central authority
(protocol Section 8: agents must not silently overwrite each other's work).

## 5. Task dependencies and parallel execution (verified mechanics)

- Parallel-safe set from T0: AG-3 || AG-5 || AG-7 (P04 rule, unchanged). AG-6 joins when the MAP
  CONTRACT is frozen (expected T2). AG-4 gates every advance.
- Implementation: each lane = one git worktree (claude --worktree <lane>, verified first-class support;
  .worktreeinclude carries env files; WorktreeCreate/Remove hooks available). Hook caveat carried into
  file 12: ${CLAUDE_PROJECT_DIR} stays on the main checkout — lane scripts must read cwd from hook
  input JSON.
- Platform ceilings (verified): concurrent subagents 20, nesting depth 3 — far above our planned
  concurrency; the BINDING constraint is the MacBook (Docker VM 8 GB, one heavy container at a time,
  <= 4-5 concurrent CLI agents UNMEASURED until T0; file 07 Section 5).
- Conflict prevention: interfaces before implementation (map schema first); contract change = new
  DECISIONS entry + downstream re-validation (P04 rule).

## 6. Output verification, retry and recovery (per agent)

| Agent | Acceptance gate (owner of check) | Retry policy | Recovery artifact |
| --- | --- | --- | --- |
| AG-1 | council adjudication + AG-4 objection check | n/a (owner) | decision record |
| AG-2 | gate checklist complete (file 10 FSM) | 2 attempts then orchestrator | FSM event log |
| AG-3 | citation check (URL-anchored, UNVERIFIED labeled) + AG-4 | split briefs (P05 precedent) | corrected register rows |
| AG-4 | written objection or pass on every gated artifact | n/a | review minutes |
| AG-5 | map vs replay miss=0 on sample (script) | 2 attempts; contract frozen before AG-6 | map build log |
| AG-6 | just gate: validity + miss=0 + CPU budget (script) | 2 attempts; then AG-4 triage | ledger row + failure cause |
| AG-7 | harness reproduces kit ground truth first; CI green | smoke checklist re-run | BENCHMARK_LEDGER row |

## 7. Integration boundaries

- Worktrees merge to the integration branch ONLY through the orchestrator (branch protection +
  required checks make this mechanical, verified R7).
- Shared contracts (map schema, ledger conventions, task schema, submission policy) change only via
  DECISIONS entries; downstream lanes re-validate on change.
- Nothing in this hierarchy crosses into the product container (Mode 7 wall, file 15); AG roles exist
  at development time only.
