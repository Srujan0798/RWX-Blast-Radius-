# 13 — RESOURCE RISK REGISTER

P04 FILE 13 | AGENT A1 | 2026-11-21 | Resource-integration risks only (competition risks remain in 06_RISK_REGISTER/RISKS.md; cross-references given). Scale L/M/H.

| ID | Risk | L | I | Mitigation | Status |
| --- | --- | --- | --- | --- | --- |
| RES-01 | Supply-chain: SEO-spam clones/mirrors of popular skills (verified phenomenon: "graphify-alternatives", ECC + Agent-Reach both ship explicit warnings); typosquatted PyPI names (e.g., PyPI 'agent-reach' is NOT the real project) | M | H (malicious code in dev env) | Install ONLY via official marketplace paths / canonical URLs from 02 CSV; pin versions; no `curl | sh` from third-party mirrors; principal reviews installs | OPEN - standing rule |
| RES-02 | Agent-traffic proxies (Caveman/Headroom-class) intercepting prompts/code during a competition sprint | L | M | Rejected both; policy: no proxy sits between agents and models without explicit principal approval | CLOSED by verdict (D-018) |
| RES-03 | Monetization/telemetry drift in formerly-free tools (claude-mem sign-in push + paid observer trial; ECC freemium GitHub App) | M | L | Rejected/reduced reliance; if ever activated: telemetry opt-out flags documented (claude-mem: CLAUDE_MEM_ONLINE_OPTIN=false) | MONITORED |
| RES-04 | License contamination near the MIT-required competition repo (astroid LGPL-2.1; OpenMontage AGPLv3; hypothesis MPL-2.0) | L | H (DQ/legal) | Product whitelist = stdlib + unidiff (MIT) only; build-time-only tools never ship; license check in CI | OPEN - CI check to add at T1 |
| RES-05 | PyCG maintenance split-brain (PyPI stale 2023-11 vs revived checkout-only version needing py>=3.12) | M | L | Build-time-only; optional; if used, install from verified checkout with hash note in provenance | MONITORED |
| RES-06 | Catalogue identification gaps: #4 Karpathy (no official repo), #7 REA (description mismatch), #16 Headroom (paid app), #24 Diagram Design (refuted Anthropic hypothesis) | H (certain) | L | Verdicts made on verified facts only; orchestrator may re-issue the catalogue image; no capability assumed from names | LOGGED (D-023) |
| RES-07 | Catalogue duplicate: #6 and #25 are the same repo | H (certain) | L | Merged in audit + ledgers | LOGGED (D-023) |
| RES-08 | Local timing overconfidence on Apple Silicon (Rosetta translation overhead, no AVX-512, VM-scheduled vCPUs; docs claim NO timing fidelity) | M | M (mis-set expectations waste slots) | Policy: local numbers rank only; absolutes from official scorer/practice feedback; CI x64 for numeric checks | OPEN - standing rule (R-004 tie-in) |
| RES-09 | Deadline timestamp discrepancy: page prop 2026-11-22T17:00:00+00:00 vs displayed 11:00 -05:00 (=16:00 UTC) | M | H (missed cutoff = zero) | Margin policy (D-021): treat 16:00 UTC as authoritative; final submission targeted >=2 h earlier; monitor for official clarification | OPEN |
| RES-10 | Skill/framework version churn mid-sprint (BMAD v7 alpha breaking changes; plugin auto-updates) | M | L | Rejected the churny ones; for installed skills: pin/disable auto-update at T0 | MITIGATED by rejection + pinning |
| RES-11 | Subagent-hallucination leakage into dossier (research agents summarizing without anchors) | M | M | URL-anchored findings; spot-audit by orchestrator; V-rules apply; uncertain items marked UNCERTAIN (2 items so marked) | MITIGATED (process) |
| RES-12 | Claude Code subscription/API cost overrun on the Mac | L | L | Unattended allowlists + tier routing (03 file); frequency estimates capped (~25 standard tasks, 4-6 council sessions) | MONITORED |
| RES-13 | 24 GB memory contention (VM + 5 agents + browser) | M | M | Budgets in file 09 section 3; Resource Saver ON; serialize heavy container jobs via `just` | OPEN - verify at T0 |
| RES-14 | Coordination-environment sandbox recycling between sessions | M | M (processes die) | Everything lives under the dossier + scripts dirs; ledgers append-only; manifest re-verified each protocol (proven through P01-P04) | MITIGATED |

Standing cross-links: R-004 (hardware parity), R-005 (feedback opacity), R-008
(unseen kinds), R-012 (audit exposure), R-014 (frontier mobility), R-019 here =
new competition-clock item mirrored into 06_RISK_REGISTER/RISKS.md as R-019.
