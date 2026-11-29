# 18 — UNRESOLVED QUESTIONS

P06 FILE 18 | AGENT A1 | 2026-11-21 | Open items after P06, each with verification method, owner and
decision impact. Cross-references: P05 UQ-01..17 (research questions, unchanged), RISKS R-019/R-024/
R-025/R-026/R-027/R-028, DECISIONS D-030..D-034. Items are ordered by decision impact.

| ID | Question / unknown | Verification method | Owner | Impact if unresolved |
| --- | --- | --- | --- | --- |
| OQ-01 | Which external model accesses exist? (GPT / Claude / Kimi / Grok / DeepSeek keys/accounts; subscription vs API) | principal lists inventory at Phase 2 bootstrap (P04 file 03 convention) | PRINCIPAL | Council degrades to degenerate mode (file 02 Mode 1); cross-vendor diversity remains UNTESTED; routing stays single-family tiers (R-028) |
| OQ-02 | Does DeepSeek's Anthropic-compatible endpoint behave identically for tool-calling + streaming through Claude Code (ANTHROPIC_BASE_URL)? | with a key: 10-prompt sanity batch incl. tool calls; compare validity vs native | AG-7 | Cheap-tier fallback stays UNTESTED (P2 only); no impact on critical path |
| OQ-03 | DeepSeek DSH preview stability + exact repo slug (deepseek-harness.github.io live; GitHub slug 404 on main/master probes) | locate official repo via docs links; assess release cadence | A1 (P3 window) | None this sprint; P3 evaluation only |
| OQ-04 | Grok Build "SpaceXSI Docs" branding: corporate relationship, pricing, terms | account-gated docs; press/release check | PRINCIPAL/A1 | None this sprint (not adopted); recorded as ecosystem anomaly (C-P06-2) |
| OQ-05 | Whether Hermes Agent's self-improving skill loop is SAFE to emulate in our playbook procedure (agent-modifiable skills) | review our design: we human-gate bumps (file 07 Section 5) - confirm no lane ever auto-bumps the playbook | AG-2 | Design already avoids exposure; residual = none if gate holds |
| OQ-06 | Local concurrency truth: how many simultaneous Claude Code lanes + one container fit in 24 GB | T0 measurement: run 3/4/5 lanes + smoke container; record page-outs | AG-7 | Allocator currently rule-of-thumb (UNVERIFIED); wrong guess wastes lane time or thrashes VM |
| OQ-07 | Council value baseline: does the degenerate (single-family) council produce substantive draft deltas? | file 13 Section 6 measurement at sessions #1-#2 | AG-4/orchestrator | Token budget defense (R-024); possible session reduction |
| OQ-08 | R-019 deadline discrepancy (displayed 16:00 UTC vs page prop 17:00 UTC) | watch official pages/announcements; D-021 margin policy governs meanwhile | A1 | Margin policy already conservative; no action unless clarified |
| OQ-09 | anthropics/skills root LICENSE file absence (README states Apache-2.0) | inspect per-skill LICENSE files at activation (P1-1 smoke) | AG-2 | Registry license field stays "stated, file-level UNVERIFIED" until then (C-P06-6) |
| OQ-10 | Graphify license + post-reactivation audit (C-P06-3) | re-audit repo + LICENSE before any P2 activation | AG-3 | Blocks P2-1 only |
| OQ-11 | Claude Code version drift before Phase 2 (docs v2.1.3xx-era; hook/permission details move fast) | re-run the R2 checklist against installed version at T0 (30 min) | AG-7 | Any drift adjusts file 03/12 mechanics; gates are version-agnostic |
| OQ-12 | GenAI OTel semantic conventions instability (relocated, status "Development") | track upstream repo; never cite as stable | A1 | Observability uses our own event schema; zero dependency on semconv |
| OQ-13 | Cost ceiling for the sprint (premium sessions x council x headless batches) | principal states budget; OTel/usage tracking per file 13 | PRINCIPAL | Routing downshifts mechanical/medium classes first (file 03 Section 5) |
| OQ-14 | Whether 1M-context models are available under our access (affects compaction thresholds) | check /model listing at T0 | AG-7 | Compaction discipline already assumes 200K-class windows - safe default either way |
| OQ-15 | Parity root cause C-01 (board 1614.1 vs local reproduction 1210.5) | one practice submission once ladder opens (P02 v2.0 plan, unchanged) | AG-7 | Recorded as CONFLICT, not averaged; strategy unaffected |

Carried research questions: P05 UQ-01..17 remain OPEN and are not duplicated here (11_/17). Legal
flags from P05 (4 items incl. NameRTS copyright line) remain open under D-028 posture.

Escalation note: any OQ that turns decision-critical before Phase 2 bootstrap is escalated to the
orchestrator via RISKS (append-only), per D-007 precedent.
