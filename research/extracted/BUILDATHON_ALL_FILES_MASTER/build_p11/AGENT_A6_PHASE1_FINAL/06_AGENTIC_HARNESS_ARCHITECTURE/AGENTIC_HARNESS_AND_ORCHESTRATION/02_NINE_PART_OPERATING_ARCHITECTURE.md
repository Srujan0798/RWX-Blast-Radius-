# 02 — NINE-PART OPERATING ARCHITECTURE

P06 FILE 02 | AGENT A1 | 2026-11-21 | Protocol Section 2 executed: each of the nine parts gets a decision
(ADOPT / ADAPT / IDEAS-ONLY / REJECT), the operating pattern, its verification method, its budget, and
the failure mode it guards against. Extends P04 file 01 (which mapped resources); this file fixes the
OPERATING design. Evidence: S040-S046.

## CORE MODE 1 — COUNCIL OF KANGS  [DECISION: ADOPT, BOUNDED AND ADJUDICATED]

- Pattern: for total-loss-stake decisions ONLY (selection-policy thresholds, unseen-kind rule set,
  audit-boundary interpretation, final-entry choice), two INDEPENDENT premium drafts are produced in
  separated contexts (no shared reasoning, no revealed positions), then the orchestrator adjudicates
  with logged reasons. NO majority voting - it is forbidden by protocol AND it is the evidence-weakest
  mechanism: sampling-and-voting gains are task-dependent (arXiv 2402.05120) and multi-agent debate
  "fails to reliably outperform self-consistency at worse cost" (arXiv 2311.17371) with a 2025
  systematic re-eval reaching the same conclusion across 5 MAD methods x 9 benchmarks (arXiv
  2502.08788). Model heterogeneity is the one consistent improver (2502.08788; directional support:
  2510.20690, 2512.12536) - hence the participant rule below.
- Participants: preferred = different model families (GPT / Claude / Kimi / DeepSeek / Grok) via
  principal-supplied access - UNT until keys exist (R-028). Degenerate fallback (single family):
  same model run in two isolated contexts with deliberately divergent role framing (adversarial critic
  vs constructive architect) + a checklist of correlated-failure modes; value then UNMEASURED and
  logged as such (file 13 Section 6).
- When NOT to convene: any bounded implementation, debugging with a clear repro, documentation, CSV
  upkeep. Multi-agent overhead is evidence-backed: ~15x chat tokens for multi-agent vs 1x chat
  (Anthropic engineering blog), and multi-agent measured gains are on breadth-first parallelizable
  tasks, not interdependent coding (same source; corroborated by arXiv 2503.13657: minimal benchmark
  gains when tasks are not structured for it).
- Budget: 4-6 sessions across the sprint (P04 plan kept); each session <= 2 premium drafts + 1
  adjudication pass; every session produces a DECISIONS.md entry or a recorded pass.
- Verification: (a) every council decision carries a ledger entry with disagreement log; (b) the
  empirical backstop is mutant-suite miss=0 (a council approval never overrides a failed gate);
  (c) council value is measured per file 13 (delta between independent drafts, disagreement rate,
  downstream gate failures attributable to council-approved designs).

## CORE MODE 2 — HIERARCHICAL MULTI-AGENT ORCHESTRATION  [DECISION: ADOPT = AG-1..AG-7 IN FOUR TIERS]

- Pattern: the four protocol tiers map onto the standing seven agents (P04 file 04, unchanged IDs):
  Tier 1 chief architect = AG-1; Tier 2 senior specialists = AG-2 (planner/DAG), AG-3 (research
  authority), AG-4 (critical reviewer/red team, also the Tier-4 verification gate owner); Tier 3
  execution = AG-5 (maps specialist), AG-6 (algorithm engineer), AG-7 (benchmark/reliability operator);
  Tier 4 verification = AG-4 sign-off + scripted acceptance checks + CI required checks (machine
  verification, not agent opinion).
- Claude Code mechanics (verified, R2): each agent is a .claude/agents/*.md definition; frontmatter
  fixes model tier, permissionMode, tool allowlist, optional memory, isolation: worktree; subagents run
  with a fresh isolated context; concurrent cap 20 and nesting depth 3 are platform ceilings (we run
  <= 3 concurrent heavy lanes on the MacBook anyway - file 07 Section 5).
- Delegation contract (per task, fixed fields): objective; output artifact + format; tool/scope
  boundaries; input files (paths, not pasted contents); acceptance check; effort/turn budget. This
  mirrors the Anthropic context-handoff finding that vague briefs caused duplicated work (S042).
- Supervision without redoing work: the supervisor (orchestrator + AG-4) inspects ARTIFACTS and GATE
  RESULTS, never re-executes an execution agent's task; a failed acceptance check returns the task with
  the failure log attached (retry policy, file 10 Section 5), not a silent rewrite.
- Conflict resolution: single-writer file ownership (P04 rule) remains the first barrier; unresolved
  contract disagreements escalate to Mode 1; any contract change = new DECISIONS entry + downstream
  re-validation.
- Anti-pattern adopted from evidence (Cognition "Don't Build Multi-Agents"): no two agents ever edit
  the same working tree in parallel; subagents that answer/verify are safe, parallel writers are not.
  Our lanes are file-partitioned, not code-partitioned.

## CORE MODE 3 — RESEARCH-PAPER INTEGRATION  [DECISION: ADOPT AS FIRST-CLASS LOOP]

- Pattern: research is a bounded loop (file 08, loop L1) with the dossier as its memory: discover ->
  register (SOURCE_REGISTER) -> read the ORIGINAL source (V-rules) -> extract mechanism -> classify
  evidence -> either convert to an engineering hypothesis (H-xx) with derivation chain, or reject with
  a logged reason. Findings vs assumptions are separated by the standing evidence classes on every
  claim (R001-R044 bibliography + RULE_PROVENANCE.md at Phase 2).
- Operational additions from P06: (a) research subagents get read-only tool scopes and must return
  URL-anchored findings with UNVERIFIED/NOT FOUND labels (the R1-R7 discipline, now the standing
  procedure); (b) citation corrections are logged non-silently (D-023/D-026 precedent; C-P06-5 is the
  live example); (c) the P05 experiment queue E-00..E-10 is the standing interface between research
  and engineering - no implementation without an E-xx entry or a new hypothesis.
- Verification: every rule that enters the product carries citation -> decision -> experiment chain
  (audit requirement); AG-4 reviews derivation chains before freeze.

## CORE MODE 4 — SPECIALIZED SKILLS, PLUGINS AND TOOLS  [DECISION: ADOPT 6 OF 30, ACTIVATION-GATED]

- Pattern: activation architecture in file 05 (30-row matrix) + file 06 (registry). Only
  Superpowers, Matt Pocock Skills, Ponytail, anthropics/skills activate at T0; Graphify (re-audit
  first, C-P06-3) and Archify stay conditional; 24 rejections preserved with reasons (P04 CSV + this
  cycle's delta check).
- Mechanics (verified R6): skills load on match via description/when_to_use (metadata stage), body on
  invocation, supporting files on demand; per-agent scoping via agent frontmatter (tools list minus
  Skill tool = skill-less auditor; skills: preload for procedure-carrying agents); duplicate/overlap
  control via skillOverrides and directory-qualified names; version pinning at plugin level only
  (sha/sha256/ref in marketplace entries) since SKILL.md has no version field; trust step = the
  mandatory install inventory + `claude plugin validate` + smoke test.
- Budget: skill listing costs <= ~1% of context window (documented); 6 skills is far under budget;
  no skill ever touches product-time (Mode 7).
- Verification: per-skill acceptance smoke test before first real use; unused skills reviewed via
  /skill-doctor; OTel plugin_installed/plugin_loaded events as the audit trail.

## CORE MODE 5 — HARNESS AND LOOP ENGINEERING  [DECISION: ADOPT CLAUDE CODE + just + CI; HERMES CONDITIONAL]

- Pattern: two deterministic rings around one capable harness. INNER = Claude Code (hooks as
  deterministic control points - verified blocking behavior; subagents; skills; headless stream-json
  for the eval loop; sandboxing; worktrees per lane). OUTER = `just` taskfile (verified once-only
  dependency execution + shebang recipes) as the reproducible DAG; GitHub Actions as the tamper-resistant
  acceptance gate (required checks + concurrency cancel-in-progress + workflow_run chaining, verified
  R5/R7). The replay-eval harness is unchanged from P04 file 06 (selector image -> RUN_FLAGS ->
  kit score.py -> BENCHMARK_LEDGER row) and reproduces kit ground truth before being trusted.
- From other harnesses (ideas only, verified sources): Hermes self-improving skill loop -> playbook
  versioning after each mutant cycle; Codex layered config -> project-level gates inherited everywhere;
  Aider one-shot evals -> batch of one-shot invocations with git-tagged configs; OpenHands event
  streams -> JSONL ledger rows replayable.
- Verification: the 30-minute smoke checklist (P04 file 09) gates local trust; local numbers rank,
  CI/official scorer decides (R-004 unchanged).

## CORE MODE 6 — GRAPH ENGINEERING  [DECISION: ADOPT FOR DEV-TIME TASK GRAPH; NO GRAPH ENGINE]

- Pattern: the dev-time graph is a JSON task DAG (file 11) with 16-field task records, topological
  scheduling, cycle detection, incremental updates and ledger-state propagation. Product-time graphs
  remain the P04 G1-G5 precomputed tables (coverage inversion, import closure, fixture map, optional
  symbol refinement) + G6 packing policy - they are DATA FILES in the container, not engines.
- Verdict on graph engines: a simple task queue + JSON DAG + stdlib topological sort is sufficient
  (R5: every needed mechanism verified dependency-free); LangGraph/Temporal/Pregel are idea references
  only (checkpoint-per-task, interrupt-as-gate); Airflow/Dagster/Prefect stay rejected; dvc.yaml's
  deps/outs stage format is the one borrowed file-format idea if task I/O tracking ever needs it.
- Verification: cycle detector + orphan check run on every task-graph edit (just recipe, file 11).

## CORE MODE 7 — DUAL-LAYER INTEGRATION  [DECISION: ENFORCE THE WALL (file 15)]

- Pattern: unchanged in substance from P04 file 10. Development-time system = everything in files
  02-14; product-time system = selector.py (stdlib + unidiff) + precomputed maps <= 20 MB + deterministic
  packing, inside the official run envelope (2 CPU / 4 GB / 3 min, read-only, 64 MB tmpfs, 256 pids,
  stdout <= 2 MB JSON lines, no network, CPU-microseconds charged; final: 4.5 min, unseen kinds).
- New this cycle: the four-question crossing-the-wall test is formalized as a HOOK-enforced check
  (file 15 Section 5), and the C-1..C-12 compliance controls carry their P05 research deltas
  (adaptive-k schedule k* per commit, empty-plan gate, fail-safe full-suite fallback for unseen files).
- Verification: every product dependency justified as necessary AND permitted; pre-submission hook +
  CI enforce; P10 red-team before submission (scheduled).

## FOUNDATION 8 — MEMORY AND STATE ENGINEERING  [DECISION: DOSSIER-AS-MEMORY (file 09)]

- Pattern: the dossier IS the memory system - git-backed markdown/CSV with sha256 manifest, append-only
  ledgers, JSONL event log, MEMORY.md-style index conventions borrowed from documented auto-memory
  mechanics (200-line/25KB index caps), Claude Code CLAUDE.md hierarchy for always-on context, and
  compaction discipline (durable conclusions live in files, because compaction re-injects files and
  summarizes away conversation-only text - verified R4).
- Rejected on evidence: vector DBs, external memory services (mem0/Letta/Zep evaluated on
  dialogue corpora - wrong problem class), KG retrieval (HippoRAG-class), third-party memory plugins
  (claude-mem precedent). Optional: SQLite FTS5 index over the ledger IF retrieval pain is measured.
- Verification: MANIFEST regeneration each protocol; single-writer ownership; agents never hold
  decision state outside the tree (R-027 guard).

## FOUNDATION 9 — DETERMINISTIC ORCHESTRATION AND CONTROL PLANE  [DECISION: ADOPT (file 10)]

- Pattern: guarded finite-state machine over sprint phases (statecharts pattern: guards are pure
  checks); append-only JSONL event log (event-sourcing pattern: state is replayable from the log -
  crash recovery = resume from last completed event); enforcement points = Claude Code PreToolUse
  hooks (verified to block tool calls deterministically) for in-session violations + `just` gates for
  pipeline steps + GitHub Actions required checks for merge-time acceptance.
- Rejected on verified grounds: Temporal (durable execution needs server + workers; our checkpoint
  state is trivially recoverable from the JSONL log), Airflow/Dagster/Prefect, any workflow engine.
- Verification: every transition and gate result appends an event; EXECUTION_HISTORY remains the
  human-readable projection; failed gate = no advancement (protocol ladder precedent P01-P05).

## Cross-cutting operating rules (bind all nine parts)

1. One central authority: the orchestrator owns architecture, integration branch, final entry,
   ledger merges, and council adjudication (protocol Section 8/11 language, now operative).
2. Max verified engineering output per unit time: every mechanism above exists to protect the two
   unrecoverable resources - wall-clock (~25.5 h) and hourly submission slots.
3. Everything decision-relevant lives in the tree, not in conversation memory (dossier charter).
4. Escalation path: failed gate -> retry with log -> second failure -> AG-4 -> still blocked ->
   council/orchestrator. No uncontrolled recursion (file 08 caps).
