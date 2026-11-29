# 09 — AGENTIC SYSTEM FAILURES (ADVERSARIAL ATTACK H)

P10 FILE 09 | RED-TEAM LANE RT-AG4 (second charter: product/development boundary) | 2026-11-21
Protocol P10 §11. Objective: attack the DEVELOPMENT-TIME agentic machinery (Council of Kangs,
hierarchical agents, research integration, skills, harness engineering, graph orchestration,
dual-layer integration, persistent memory, deterministic control) — NOT the runtime product,
which contains none of it (Mode-7 wall, 12_/15). Determine which systems genuinely earn their
cost before the ~23 h clock (R-002), define the minimum effective agentic system, and challenge
premium-model-for-everything.

---

## 1. Failure-mode catalogue (protocol §11 list, mapped to existing controls)

| ID | Failure mode | Concrete manifestation | Existing control | Residual risk / correction |
| --- | --- | --- | --- | --- |
| AF-01 | Excessive agent coordination | council sessions eat the clock; four scheduled sessions × setup + adjudication | D-030 cap 4–6 sessions; P06 council calendar | COR-10: pre-commit that council #1 (T1 defaults) may be adjudicated by the orchestrator directly if clock < reserve |
| AF-02 | Contradictory implementations | two agents implement M5 differently in two worktrees | single-writer rule (P04); merges via orchestrator only | LOW; keep |
| AF-03 | Context loss | long-session compaction drops the frozen contract | dossier-as-memory (F8); MANIFEST; ledger discipline | LOW; keep |
| AF-04 | Incorrect model routing | premium burned on ledger hygiene; standard model on gate adjudication | routing matrix (12_/03) tiers | COR-11: enforce tier checks in task records; premium reserved to AG-1/AG-4 judgment work |
| AF-05 | Stale memory | decisions in conversation, not ledger | "nothing decision-relevant lives only in conversation memory" | LOW; keep |
| AF-06 | Tool permission errors | hooks blocking protected paths mid-sprint | deny-first model verified (S046) | LOW; keep |
| AF-07 | Skill incompatibility | a skill's assumptions (e.g., doc generators) fight the product constraints | 30-skill audit verdicts (4 recommended / 2 conditional / 24 rejected) | LOW; keep audit frozen |
| AF-08 | Duplicate implementation | map builders duplicated by AG-5 and AG-6 | ownership matrix (14_/16) | LOW; keep |
| AF-09 | Uncontrolled recursive delegation | subagent spawns subagent spawns... | P06 bounded loops L1-L8; task records 16-field | LOW; keep |
| AF-10 | Agent code passing superficial review but failing tests | the classic agentic trap | replay harness as the ONLY judge (E-00/E-19); AG-4 written objections | COR-10 companion: no PR merges without replay evidence — already gate g3; make it unwaivable in writing |
| AF-11 | Integration conflicts | M-module contract drift during parallel work | frozen contracts (14_/07); CI required checks | LOW; keep |
| AF-12 | Overengineered infrastructure | six graph structures, council rituals, calibration machinery vs deadline | P09 cut order (D-053); ablation duties | this attack's main finding: see §2 |

## 2. Genuinely useful vs unnecessary complexity (protocol §11 required determination)

| System | Verdict | Reason |
| --- | --- | --- |
| Replay harness + local scorer parity (E-00/E-21) | ESSENTIAL | the only thing that separates real from imagined progress |
| Contract batteries E-27..E-34 | ESSENTIAL | one invalid run voids the submission |
| Frozen M1–M10 contracts + ownership matrix | ESSENTIAL | prevents AF-02/08/11 at near-zero cost |
| Deterministic control plane (FSM + CI gates) | ESSENTIAL | deadline governance |
| Dossier-as-memory + ledgers | ESSENTIAL | already proven across P01–P09 |
| Council of Kangs (4–6 sessions) | CONDITIONAL | useful for threshold/unseen-kind adjudication; cut to ≤2 sessions under clock; never for implementation |
| Research integration pipeline | CONDITIONAL | provenance discipline kept; no NEW paper integrations after T-03 freeze |
| Graph/task orchestration machinery | MINIMAL | the 16-field task record + DAG file is enough; no graph engine |
| Persistent vector memory | REJECTED (already) | dossier tree is the memory |
| Six graph structures in the PRODUCT | CONDITIONAL (ablation duty) | dev-time design freedom, product-time cost — each structure must survive E-58/E-69 removal rules |
| Multi-family external models | REJECTED for the deadline | untested (R-028); degenerate-council rule applies |

## 3. The premium-for-everything challenge (protocol required)

Verdict: FALSE economy. The routing matrix already assigns premium only to AG-1/AG-4
judgment work; this lane hardens it: premium consumption is justified ONLY for (a)
architecture disputes with conflicting evidence, (b) gate adjudications, (c) final-entry
decision. Everything else — map builders, module implementation, batteries, packaging — is
standard-tier work with replay evidence as the quality bar. The scarce resource is the clock,
not model quality.

## 4. Minimum effective agentic system for the deadline (protocol required)

AG-6 (one engineer, M2–M9) + AG-7 (harness/CI/replay/packaging) + AG-4 (gate reviews, ≤2
council sessions) + AG-1 (architecture decisions on dispute) + AG-3 (provenance, part-time).
AG-2's planning collapses into the existing DAG + ledger; AG-5's map builds are one-time
scripts owned by AG-6/AG-7. Everything beyond this set must re-justify itself per task.

## 5. Boundary enforcement (protocol §11 last requirement)

Development-time systems stay outside the image (Mode-7 wall, C-1..C-12): no agent runtime,
no council, no memory store, no skill loader in the product. The product is a single-process
stdlib Python program reading /data and printing lines. CI asserts the import whitelist of
the runtime package.

STATUS: RT-AG4 (second charter) independent review COMPLETE.
