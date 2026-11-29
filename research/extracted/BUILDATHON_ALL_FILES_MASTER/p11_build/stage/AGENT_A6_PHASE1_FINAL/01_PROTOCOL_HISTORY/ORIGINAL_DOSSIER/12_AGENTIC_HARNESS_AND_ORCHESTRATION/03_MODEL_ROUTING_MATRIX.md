# 03 — MODEL ROUTING MATRIX

P06 FILE 03 | AGENT A1 | 2026-11-21 | Extends P04 file 03 (task-class routing, unchanged in substance)
with the VERIFIED routing mechanics needed to implement it (R2/R1) and the Section 6 deliverable:
task classification, model selection, escalation rules, output contracts, review requirements,
reassignment policies, context budgets, and concrete RWX routing examples. No model benchmark numbers
are asserted (standing rule, D-022); tier assignments are functional and revisable at gates.

## 1. Verified routing mechanics (what the primary harness actually supports)

| Mechanism | Verified fact | Our use |
| --- | --- | --- |
| Model aliases | opus / sonnet / haiku / fable (+ opusplan split mode) selectable per session, per subagent (frontmatter `model:`), per skill (`model:`), via --model / ANTHROPIC_MODEL / settings `model` | Premium = opus-class alias; standard = sonnet-class; fast = haiku-class |
| Alias pinning | ANTHROPIC_DEFAULT_OPUS/SONNET/HAIKU_MODEL pin what the alias resolves to | Lets the principal substitute families without editing every agent file |
| Subagent model override | frontmatter `model: sonnet|opus|haiku|inherit`; resolution: invocation > definition > CLAUDE_CODE_SUBAGENT_MODEL > parent | AG-5/6/7 pinned to standard; AG-1/AG-4 premium; mechanical helpers inherit fast |
| External gateways | ANTHROPIC_BASE_URL + ANTHROPIC_AUTH_TOKEN verified; DeepSeek documents the Anthropic-compatible endpoint with model mapping (claude-opus* -> deepseek-v4-pro, claude* -> deepseek-flash; mcp_servers/cache_control IGNORED) | Designated cheap-tier fallback ONLY with a principal key (UNT; R-028). Mapping caveat: alias semantics may silently differ behind a gateway - CLAUDE_CODE_MAX_CONTEXT_TOKENS correction available |
| Budget guard | --max-budget-usd (client-side estimate; subagent spend counts) + OTel claude_code.cost.usage | Council and batch loops run with explicit caps |
| Effort control | per-subagent/skill `effort` field; --effort flag | Premium reasoning effort only on Tier-1/2 and councils |

Cross-model council routing (Hermes lane, CONDITIONAL): Hermes Agent is provider-agnostic across three
wire modes and documents DeepSeek/xAI/OpenRouter/Anthropic among supported providers (S040) - it is the
verified vehicle for a cross-vendor council IF keys exist. No cross-vendor access is assumed (R-028).

## 2. Task classification (four classes; P06 Section 6 vocabulary)

| Class | Definition | Decision owner | Default tier |
| --- | --- | --- | --- |
| HIGH-CAPABILITY | Architecture, research synthesis, hard debugging, algorithm decisions, adversarial analysis, final code review, audit-boundary judgment | Orchestrator (+ council where total-loss stakes) | premium |
| SPECIALIST | Python AST investigation, graph algorithm design, test impact analysis, performance analysis, security/legality auditing | AG-3/AG-5/AG-6/AG-7 with premium consult on demand | standard (+premium consult) |
| MEDIUM EXECUTION | Bounded code changes, test generation, documentation, reports, data preparation | AG-5/AG-6/AG-7 lanes | standard |
| MECHANICAL | Formatting, file validation, schema validation, simple transformations, repetition | Scripts and fast tier; arithmetic ALWAYS by script (V10) | fast / no model |

## 3. Routing procedure (deterministic; used by orchestrator and by AG-2 when scheduling)

1. CLASSIFY: does the task decide policy/architecture/audit posture (-> high), own a technical domain
   (-> specialist), execute a bounded brief (-> medium), or is it mechanical (-> script)?
2. SELECT TIER + MODEL per Section 4 table; set turn/effort budget.
3. LOAD CONTEXT per Section 6 budgets (pointers, not file dumps).
4. ATTACH OUTPUT CONTRACT: artifact path + format + acceptance check (never "summarize what you did").
5. REQUIRE REVIEW: mechanical -> automated scan; medium -> AG-4 spot-check or gate; specialist ->
   AG-4 gate; high -> AG-4 + council adjudication when total-loss stakes.
6. ESCALATE on: failed acceptance (retry with log, max 2), unresolved conflict, audit-boundary content,
   or any change to shared contracts (map schema, ledger conventions, submission policy).

## 4. The routing table (per class)

| Task class | Tier/model | Skills loaded | Context budget | Review requirement | Reassignment rule |
| --- | --- | --- | --- | --- | --- |
| Architecture & phase split | premium (AG-1) | none (dossier pointers) | full decision set via pointers; <= 2 sessions | council adjudication | n/a (owner) |
| Policy calibration (skip thresholds vs P(miss)*300) | premium x2 independent drafts | none | 08_/08 score economics + kit ground truth + P05 file 09 pointers | council; DECISIONS entry mandatory | new draft with adversarial framing if drafts converge on unverified premises |
| Unseen-change-kind rules | premium | none | mutant registry + 08_/05 kinds + P02 output contract | council | escalate to P10 red-team |
| Audit-boundary judgment | premium | none | rules verbatim + RULE_PROVENANCE | council + P10 red team | conservative reading wins (P02 G-rules) |
| Research investigation | standard (premium consult) | none | task-scoped question list + V-rules | AG-4 check: URL-anchored, UNVERIFIED labeled | split into R-a/R-b with tight budgets if context overrun (P05 precedent) |
| Map generation (G2/G1/G5) | standard (AG-5) | Superpowers (TDD procedure) | map contract + P04 file 07 specs | gate: map vs replay miss=0 on sample | block AG-6 start until contract frozen (P04 T2 rule) |
| Selector implementation | standard (AG-6) | Superpowers, Ponytail (minimal code), Matt Pocock (review pass) | map contract + experiment E-xx + whitelist | local scorer gate + AG-4 | contract change = DECISIONS entry + revalidation |
| Harness/CI/reliability | standard (AG-7) | Matt Pocock (diagnosing-bugs on failures) | P04 file 06 + 09 + 12 | smoke checklist + CI green | kit ground truth reproduction required before trust |
| Review / red team | premium (AG-4) | Matt Pocock (grill/tdd passes) | changed artifacts + relevant contract | written objection or pass | independent from author (never self-review) |
| Test generation | standard | Superpowers (red/green) | contract + kinds list | coverage + mutant pass | n/a |
| Documentation/ledgers | fast/standard | anthropics/skills (doc skills as needed) | ledger conventions file | placeholder scan + structure check | n/a |
| Formatting/CSV/manifest | scripts only | none | - | automated (V4/V10) | never a model call when a script exists |

## 5. Escalation and fallback rules

1. Two failed acceptance checks on one task -> escalate one tier + attach both failure logs; third
   failure -> AG-4 triage -> council if policy-level.
2. Unresolved disagreement between lanes -> Mode 1 (independent drafts + adjudication), never
   averaging (V4).
3. Premium unavailability/quota pressure -> opusplan-style downgrade to standard for NON-policy tasks
   only; policy tasks wait (a wrong cheap decision costs more than the wait; miss=300 s asymmetry).
4. DeepSeek gateway fallback (UNT, needs key): allowed for mechanical/medium classes behind
   ANTHROPIC_BASE_URL after an explicit A/B sanity check of output validity on a fixed prompt set;
   never for audit-boundary or policy content (gateway field-ignores documented, S040).
5. Any routing change that affects a shared contract is a DECISIONS entry (revisable at gates, D-022).

## 6. Context budgets (per invocation class)

- Premium policy/council: pointers + tail summaries (ledger tails, file sections), NOT whole files;
  target <= ~40k tokens input per draft. Independent drafts never see each other's output.
- Standard execution: task brief + contract + the 1-3 files under edit; target <= ~25k tokens.
- Fast/mechanical: single file or command scope.
- Council tokens are pre-authorized at ~15x chat-token multiplier per session (Anthropic measured
  multi-agent overhead, S042) - sessions are capped (4-6) and logged (R-024).
- Compaction discipline: durable conclusions are written to dossier files BEFORE compacting
  (compaction re-injects CLAUDE.md/auto memory/plan files and summarizes away conversation-only text -
  verified R4). Long agent sessions end with a memory checkpoint (file 09 Section 5).

## 7. Concrete routing examples (RWX-specific; Section 6 deliverable)

| # | Sprint task | Class | Routed to | Notes |
| --- | --- | --- | --- | --- |
| 1 | Decide selection-policy threshold vs P(miss)*300 on calibrated corpus | high | 2 independent premium drafts -> council | E-04 data; DECISIONS entry |
| 2 | Implement G2 coverage-map inversion script | medium | AG-5 (standard) + Superpowers TDD | gate: replay miss=0 |
| 3 | Design unseen-kind fallback rule (new-file/conftest/dynamic import) | high | council #3 | mutant registry input |
| 4 | A/B unidiff vs hand-rolled parser on 30 patches | specialist | AG-6 (standard), script-driven A/B | result table -> DECISIONS |
| 5 | Diagnose replay-vs-board parity drift (C-01) | high (debugging) | AG-7 + premium single pass | hypotheses logged, not averaged |
| 6 | Verify every baked constant has a derivation chain | specialist | AG-4 (premium) | RULE_PROVENANCE audit |
| 7 | Regenerate manifest + placeholder scan | mechanical | scripts (build_manifest_A1.py + gate) | no model call |
| 8 | Draft P10 red-team plan for banned-table gray zone | high | AG-4 + council #4 | conservative reading default |
| 9 | Write mutant patch generator (>=10 kinds) | medium | AG-6/AG-7 (standard) | E-xx acceptance: kinds covered |
| 10 | Convert S017 pointers into verified citations | specialist | research subagent (standard) | URL-anchored; corrections logged (D-023 precedent) |

## 8. Non-claims

No benchmark numbers for any model family are asserted anywhere above. Tier names are functional
(premium/standard/fast). External family availability (GPT/Claude/Kimi/Grok/DeepSeek) is
PUBLICLY AVAILABLE / UNTESTED until the principal supplies concrete access (R-028); the routing plan
degrades gracefully to single-family tiers with the degenerate-council rule (file 02 Mode 1) if no
second family materializes.
