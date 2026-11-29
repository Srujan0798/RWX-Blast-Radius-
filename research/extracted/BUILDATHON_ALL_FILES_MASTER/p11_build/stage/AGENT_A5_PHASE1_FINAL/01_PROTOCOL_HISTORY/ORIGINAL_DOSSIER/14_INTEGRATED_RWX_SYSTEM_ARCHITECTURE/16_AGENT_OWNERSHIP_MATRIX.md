# 16 — AGENT OWNERSHIP MATRIX

P08 FILE 16 | AGENT A1 | 2026-11-21 | Protocol §9: development-time integration — how the agentic
environment (CORE 1–7, FOUNDATIONS 8–9) constructs and validates each product module; agent ownership;
model tiers; skills; handoffs; branch/worktree policy; review boundaries. Dev-time only (P06 Mode-7
wall): nothing here ships in the image.

## 1. Ownership: product module × owning agent × model tier × validation gate

| Product component | Owner | Support | Model tier (routing, P06 file 03) | Validation gate |
| --- | --- | --- | --- | --- |
| Architecture + contracts (this dossier) | AG-1 Strategic Architect | AG-4 challenge | Premium | AG-4 review + council adjudication |
| Task DAG, submission ladder, freeze policy | AG-2 Technical Planner | — | Standard | graph-check (acyclic, complete) |
| Rule provenance (every constant → source → experiment) | AG-3 Research Authority | AG-4 | Standard (premium consult) | every rule cites source + experiment |
| A1/A2/A5/A6/A7 builds (B3–B5, B7) | AG-5 Static-Analysis & Map Specialist | AG-3 rules | Standard | E-11/E-12 + legality ledger |
| A8 calibration + corpus (B6) | AG-3 | AG-5 compute | Standard (premium consult) | E-04/E-08 Wilson intervals |
| M2–M9 implementation | AG-6 Algorithm Engineer | AG-5 contract | Standard | g3: sample replay validity + miss=0 |
| M1 validator, M10 guard, replay harness, CI, packaging | AG-7 Benchmark & Reliability Operator | AG-6 | Standard | g0/g1/g4; E-16/E-19 |
| Audit-boundary + red-team on every advance | AG-4 Critical Reviewer | — | Premium | written objection or pass (gate) |

## 2. CORE 1–7 / FOUNDATION 8–9 → product-construction mapping (protocol §9)

| Dev-time capability | Used for | NOT used for |
| --- | --- | --- |
| CORE 1 Council of Kangs | threshold adjudication (gate θ0, W-policy, unseen-kind rules — calendar #1–4) | any runtime decision (product has no council) |
| CORE 2 Hierarchical agents | module construction per §1 | — |
| CORE 3 Research integration | RULE_PROVENANCE; algorithm adaptation records | shipping papers/code (zero vendoring, D-028) |
| CORE 4 Skills/plugins | Superpowers (TDD loops), Matt Pocock (impl review), anthropics/skills (doc), Ponytail (frontend n/a) | runtime imports |
| CORE 5 Harness/eval loops | `just replay` / `just mutants` / `just gate` (E-00..E-20) | — |
| CORE 6 Graph engineering | the six index structures' design (10_) + task graph | no graph framework in product |
| CORE 7 Dual-layer | Mode-7 wall: dev infra stays out of the image | — |
| F8 Memory & state | dossier tree = single source of truth; BENCHMARK_LEDGER; event log | runtime state (product is stateless per run) |
| F9 (FOUNDATION 9) Deterministic control | FSM phases T0–T6; gates g0–g7; CI required checks | — |

## 3. Research-to-code handoff (protocol §9 required)

AG-3 files RULE_PROVENANCE rows (rule → paper/official source → adapted algorithm → experiment) →
AG-1 approves contract impact → AG-6 implements against the frozen contract (07_) → AG-7 replays →
AG-4 signs the gate. No rule enters code without a provenance row; no code enters without a replay row.

## 4. Branch and worktree policy (P06 verified mechanics)

- One worktree per lane; merges via orchestrator only (single-writer rule, P04).
- Branch protection + required CI checks (amd64 replay + determinism + chaos tests) before merge.
- Protected paths (maps/, policy.py, contracts) changed ONLY via DECISIONS-entry proposals —
  enforced by PreToolUse deny hooks.
- `just` serializes the single heavy container; lanes never call docker directly (P06 file 07 §6).

## 5. Review and approval boundaries

- Gate g2 (map contract freeze) unblocks AG-6; gate g3 (replay validity + miss=0 + CPU) unblocks
  refinements; gate g4 (package freeze) unblocks submission; gate g5 requires AG-4 sign-off.
- Council sessions (max 4–6, D-030) decide: parser/packaging defaults (T1), policy thresholds (T3),
  unseen-kind rules (T4), final-entry choice (T5). No majority voting; independent drafts +
  adjudication logged.
- Model tiers: Premium (AG-1/AG-4 reasoning, architecture, audit judgment), Standard (AG-2/3/5/6/7
  implementation), Fast/cheap (mechanical formatting, ledger hygiene). External multi-family access
  remains UNTESTED (R-028) — degenerate-council rule applies if unmaterialized.
