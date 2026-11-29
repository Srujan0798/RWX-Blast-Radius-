# AGENT_A1_PHASE1_FINAL — RWX Blast Radius

This is the cumulative Phase 1 intelligence and engineering handoff archive for Agent A1, Independent Competition Selector & Strategic Analyst. It preserves historical P01–P09 reports and adds A1's P10 analytical red-team work and P11 final consolidation.

## Start here

1. `EXECUTIVE_SUMMARY.md` — decision and current evidence boundary.
2. `13_DECISIONS_AND_RISKS/PROTOCOL_STATUS_AUDIT.md` — honest P01–P11 audit.
3. `02_OFFICIAL_COMPETITION_INTELLIGENCE/P11_CURRENT_SOURCE_RECHECK.md` — official rules and score summary.
4. `07_WINNING_TECHNICAL_ARCHITECTURE/FINAL_ARCHITECTURE_DECISION.md` — primary and backup design.
5. `10_ADVERSARIAL_AUDIT/16_FINAL_RED_TEAM_VERDICT.md` — red-team verdict and corrections.
6. `11_PHASE2_ENGINEERING_HANDOFF/` — environment, inspection, baseline, implementation sequence, seven-agent assignment, gates and task DAG.
7. `12_SOURCE_AND_EVIDENCE/` and `13_DECISIONS_AND_RISKS/` — provenance, classifications and unresolved issues.

## Architecture decision

Start Phase 2 with **A+E+F**: explicitly permitted baseline coverage/import/fixture evidence; conservative patch-based candidate union with uncertainty-driven widening and full-suite fallback; deterministic virtual-worker scheduling. Keep AST/symbol/NameRTS enrichment disabled until compliance is clarified and measured ablation improves the complete official score without misses or resource regressions.

## Evidence and execution status

This package is a documentary and research handoff. P09 benchmark procedures were designed but the starter, official scorer and baseline were not executed in Phase 1. P10 attacks are theoretical/planned; no attack is claimed reproduced, and A2–A7 peer reports were not available in this branch. No Phase 2 product or final competition submission is claimed.

## Preservation

Original numbered P01–P09 folders remain intact. Standardized P11 directories are mirrors for easier navigation. The `01_PROTOCOL_HISTORY/Pxx/` folders preserve uploaded protocol prompts where present, status notes and full report copies. `MANIFEST.json` and `SHA256SUMS.txt` provide file integrity information.


## DeepSeek source archive merged

The original A1 dossier is retained. DeepSeek's project-relevant Builders Buildathon P01–P11 session has been added under `17_DEEPSEEK_SOURCE_DATA/`, with exact protocol response copies under `01_PROTOCOL_HISTORY/Pxx/DEEPSEEK/`. The imported session contains 56 message records (28 user and 28 assistant), with final RESPONSE fragments, visible tool/source records and attachment metadata preserved. Internal THINK fragments are excluded. See `17_DEEPSEEK_SOURCE_DATA/00_README.md` for scope and provenance.
