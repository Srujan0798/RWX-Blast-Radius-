# Decision ledger

| Decision ID | Date | Decision | Classification | Reason / evidence | Revisit condition |
|---|---|---|---|---|---|
| DEC-001 | 2026-11-21 | Use AGENT_01 — Independent Competition Selector & Strategic Analyst | ASSUMPTION / working assignment | Matches previously defined seven-agent allocation; P01 template left placeholders. | Replace if central orchestrator assigns a different ID/specialization. |
| DEC-002 | 2026-11-21 | In-scope candidates are RWX, Databricks Shopping Sessions and Mech Royale; Machina is excluded | VERIFIED from user-supplied charter | Scope explicitly stated by user. | Only if user changes scope. |
| DEC-003 | 2026-11-21 | No track selection during P01 | Protocol constraint | P01 is initialization, not selection. | P11 or explicit later authorization. |
| DEC-004 | 2026-11-21 | Submission cutoff is Nov 22, 2026 11:00 AM ET / 11:00 AM EST (16:00 UTC, 21:30 IST); 12:00 PM ET is ceremony | VERIFIED FACT + timezone conversion | Official homepage and track pages show matching 11:00 AM submission cutoff; homepage separately shows 12:00 PM ceremony. | Recheck if organizer updates official schedule. |
| DEC-005 | 2026-11-21 | Treat 30 repositories as a supplied audit inventory, not confirmed installations | VERIFIED as limitation of supplied image | Image names/captions are visible; installation/version/license/functionality are not established by image. | P04/P06 direct repository inspection. |
| DEC-006 | 2026-11-21 | Keep build-time agent capabilities separate from product-time runtime | Operating principle | Challenge pages impose offline and resource-bounded product runtimes. | Track-specific rule changes only. |


## P02 additions

| Decision ID | Date | Decision | Classification | Reason / evidence | Revisit condition |
|---|---|---|---|---|---|
| DEC-007 | 2026-11-21 | Use readable official text specs as P02 authority; mark binary starter archives uninspected | Evidence governance | Official linked documents accessible; binary archives rejected by retrieval. | Inspect archive contents locally in Phase 2. |
| DEC-008 | 2026-11-21 | Do not compare absolute scores across tracks | Verified metric incompatibility | RWX seconds with miss penalty, Shopping wall-clock seconds with exact correctness gate, Mech placement points. | No change unless scorer metrics change. |
| DEC-009 | 2026-11-21 | P02 makes no track selection | Protocol constraint | P02 is official specification extraction; P03/P07/P09/P11 handle later competitive decision. | Later authorized selection protocol. |
| DEC-010 | 2026-11-21 | Treat status page and binary packages as unresolved, not empty/nonexistent | Retrieval limitation | Status page open failed; binary downloads unsupported. | Reattempt through accessible site/session or local download. |
| DEC-011 | 2026-11-21 | Deadline is 2026-11-22 11 AM ET/EST = 16:00 UTC = 21:30 IST; 12 PM ET is ceremony | Verified timezone conversion | Homepage and all candidate track pages distinguish submission close from ceremony. | Recheck only if official page changes. |


## P03 additions

| Decision ID | Date | Decision | Classification | Reason / evidence | Revisit condition |
|---|---|---|---|---|---|
| DEC-012 | 2026-11-21 | Treat RWX — Blast Radius as the exclusive competition scope | VERIFIED user/protocol directive | User-supplied P02 v2 and P03 explicitly fix RWX; no track selection to reopen. | Only if user changes scope. |
| DEC-013 | 2026-11-21 | Scope leaderboard statistics to the 50 score-bearing entries exposed in the accessible rendered content; do not claim full 218-team coverage | VERIFIED retrieval limitation | Official page says 218 teams, but accessible detail excerpt returns 50 score rows. | Revisit if full official ranking export becomes accessible. |
| DEC-014 | 2026-11-21 | Independently sort visible entries by numeric score; preserve displayed identifier and source row order separately | Evidence-method decision | The overview and detail page rendering are not safe to treat as numeric rank order. | No change; recompute on every snapshot. |
| DEC-015 | 2026-11-21 | Treat public chat's model/tool statements as unverified self-reports, not verified team architectures | Evidence governance | Public chat is user-generated and not mapped to authenticated leaderboard identities or repositories. | Upgrade only with direct public attributable evidence. |
| DEC-016 | 2026-11-21 | Practice leaderboard is only a proxy; final unseen-commit score decides prize | VERIFIED rule | Official track page specifies unseen commits and top-entry re-evaluation; practice board carries no prize. | No change unless official rules update. |


## P04 decisions — capability/resource mapping

| ID | Decision | Rationale | Status |
|---|---|---|---|
| DEC-P04-01 | Do not install all 30 catalogue repositories | Most have no RWX responsibility; overlapping instructions and integration costs can exceed benefits | Adopted |
| DEC-P04-02 | Keep the team's existing primary IDE/CLI as the main harness | Avoid migration cost during a short competition build; use native subagents/tools first | Recommended |
| DEC-P04-03 | Selectively use TDD/debug/review workflows from Superpowers/Matt Pocock/Addy skills | Directly supports correctness and regression safety | Recommended, local compatibility unverified |
| DEC-P04-04 | Test Graphify first and treat Understand Anything as an alternative | Both provide codebase relationship mapping; compare precision/false edges before stacking | Recommended |
| DEC-P04-05 | Git-backed project state is authoritative; memory plugin optional | Auditable and portable across all models | Adopted |
| DEC-P04-06 | Keep all model councils, skill runtimes, MCP/plugins and memory services development-time only | RWX product is offline and resource-bounded | Adopted |
| DEC-P04-07 | Use native Linux/amd64 or official scorer for authoritative performance | ARM/QEMU results are not performance-equivalent | Adopted |
| DEC-P04-08 | Every resource must map to an RWX responsibility and a measurable Phase 2 acceptance criterion | Prevent tool accumulation without score benefit | Adopted |


## P05 decisions — research and algorithm intelligence

| ID | Decision | Rationale | Status / revisit condition |
|---|---|---|---|
| DEC-P05-01 | Treat NameRTS as the closest research analogue, not the final selector | Python-specific name graph is relevant, but its reported 99.6% affected-test safety still includes misses and does not equal RWX failing-test safety | Adopt as Phase 2 candidate; reject if local scorer results do not support it |
| DEC-P05-02 | Evaluate a conservative hybrid of allowed baseline coverage/import/fixture maps and lightweight structural/name dependencies | Combines positive execution evidence with static relationships and fallback | Hypothesis pending official starter experiments |
| DEC-P05-03 | Do not assume richer per-test name traces or invocation probes are permitted | RWX rules explicitly name coverage/import/fixture maps; NameRTS uses additional runtime-derived metadata | Seek organizer clarification before use |
| DEC-P05-04 | Treat PyCG call graph as supplementary evidence, not a sole safety basis | Paper-reported recall around 69.9% is incomplete for a 300-second miss penalty | Revisit only with sqlglot-specific validation and broad fallback |
| DEC-P05-05 | Use coverage as positive-impact evidence, not proof of non-impact | Uncovered code may still affect tests through dynamic/shared dependencies | Validate granularity and fallback in Phase 2 |
| DEC-P05-06 | Separate test selection from worker assignment and test ordering | RWX score uses selected set, worker makespan, worker fee and CPU; TCP's time-to-first-failure objective is different | Drop prioritization unless scorer experiment proves effect |
| DEC-P05-07 | Compare LPT at worker counts 1–8 using actual score and CPU | LPT handles makespan only; RWX includes worker startup/CPU terms | Phase 2 scheduling experiment |
| DEC-P05-08 | No research paper or public implementation is claimed as reproduced | P05 inspected sources; no code/dataset was run | Keep this limitation in future reports |


## P06 decisions — 2026-11-21

- DEC-P06-01: Use one primary coding harness, not four competing orchestrators.
- DEC-P06-02: Keep a thin repository-local control plane (Git + task contracts/DAG + SQLite/JSONL) rather than building a universal agent platform.
- DEC-P06-03: Treat Claude Code as preferred host only if already operational; otherwise keep the currently configured host that satisfies isolation, scoped permissions, hooks and verification.
- DEC-P06-04: Grok Build is a strong alternative where access exists, but permissions and sandbox must be configured separately; do not rely on sandbox default.
- DEC-P06-05: Hermes is an optional research/automation runtime; never share one writable Hermes home between concurrent agent processes.
- DEC-P06-06: DeepSeek Harness/Cordis is an architectural reference, not a critical dependency while public-preview APIs are evolving.
- DEC-P06-07: Git is canonical memory; agent memory is a cache only.
- DEC-P06-08: All loops bounded; no agent may self-expand budgets/permissions or merge its own work.
- DEC-P06-09: Development agents, MCP, remote LLMs, skills and harnesses remain outside the offline RWX product.


## P07 — Architecture hypotheses (2026-11-21)
- Advanced seven distinct candidates A–G.
- Preferred Phase 2 hypothesis: G-Lite = D hybrid evidence union + E uncertainty fallback + F separate worker scheduler, with C-style static name graph gated by legality and ablation.
- No final product algorithm selected until the official scorer determines which layers improve measured score.
- Explicitly prohibit treating coverage absence or incomplete static call-graph absence as evidence to skip a test.
- NameRTS runtime accessed-name / invocation metadata remains unapproved until organizer clarification.
- Preserve the 300-second per-missed-commit penalty and optimize the exact official objective.

## P07 v2 — 2026-11-21

- **Primary architecture hypothesis:** G-Lite staged conservative hybrid.
- **Backup:** A + E + F (conservative permitted-map selector, uncertainty fallback, virtual worker schedule).
- **D2 selective corroboration:** experimental only; no removal of direct evidence without validated rule.
- **NameRTS metadata:** static graph is promising; per-test accessed-name/dynamic traces remain compliance-unresolved.
- **No implementation claim:** all candidate designs await Phase 2 scorer experiments.

## P08 decisions (2026-11-21)
- ADR-001: adopt staged G-Lite; first valid implementation remains A+E+F.
- ADR-002: optional AST/name layers gated on organizer permission and held-out total-score ablation.
- ADR-003: union positive evidence; never prune authoritative map hits in primary.
- ADR-004: categorical monotone fallback; parser/metadata failure widens.
- ADR-005: virtual worker assignment only; deterministic LPT sweep over k=1..8.
- ADR-006: output validator is independent from serializer.
- ADR-007: one coding harness, Git source of truth, separate worktrees and reviewers.

## P09 experimental governance decisions (2026-11-21)

- **EXP-DEC-01:** No architecture is accepted on design merit alone; baseline reproduction and controlled experiments are prerequisites.
- **EXP-DEC-02:** Sample `answers` labels are evaluation-only and must remain outside product build context and runtime.
- **EXP-DEC-03:** Report failing-test recall and official miss-commit penalty separately from selected-nonfailing count; the latter is not a semantic affected-test oracle.
- **EXP-DEC-04:** Selection and virtual scheduling experiments must be isolated before integrated comparisons.
- **EXP-DEC-05:** Zero missed failing tests on the labelled practice set is a promotion gate, not a proof of final unseen safety.
- **EXP-DEC-06:** Every candidate comparison includes selector CPU in official total-score analysis; build CPU is not charged.
