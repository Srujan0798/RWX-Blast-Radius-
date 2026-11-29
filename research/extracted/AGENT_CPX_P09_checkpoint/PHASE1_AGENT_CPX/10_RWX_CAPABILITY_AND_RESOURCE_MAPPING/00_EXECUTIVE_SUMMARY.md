# 00 — P04 Executive Summary: RWX Capability, Resource & Skill-to-Engineering Mapping

Agent CPX · P04 v1.0 · 2026-11-21 ~10:50 UTC · Track: RWX — Blast Radius (final, not reopened).

## Bottom line
The final product stays small: a **stdlib-only selector + precomputed maps** (D-19). All the tooling is development-time only, and each tool earns its place through a measurable Phase 2 task. Of the 30 listed skills, **2 are activated, 5 adapted, 1 kept as reference, 5 ignored and 17 rejected**. **None ships.** The plan uses one primary harness (Claude Code), a reviewer from a different model family, and seven agents with path ownership and worktrees. Decisions are made by measurement on a blind held-out mutant corpus, not by voting.

## What is verified vs. not
| Class | Items |
| --- | --- |
| VERIFIED (sandbox, measured) | E-P4-0 environment (x86_64, 2 vCPU, 7.8 GB). E-P4-1 stdlib graph: 250 modules, 1,155 import edges, 2,201 symbols, 74.6 KB, ~1.3 s CPU, deterministic. E-P4-2 Graphify AST-only on sqlglot: 5,838 nodes, 21,658 edges (2,632 INFERRED), 6.9 MB, ~10 s, deterministic across 2 runs. |
| PUBLICLY AVAILABLE (repo/docs checked via GitHub API and docs, 10:35–10:42 UTC) | all 30 skill repos; Claude Code subagents (worktree isolation) and hooks (PreToolUse deny); Codex, Hermes, DeepSeek Harness, Grok Build; MCP spec; Docker Desktop VMM/Rosetta/multi-platform docs; GitHub x64 runners |
| UNTESTED | everything on the team MacBook; all model quality claims; any paid API access |
| HYPOTHESIS | symbol-level gains (E-P4-4); parallelism speed-up (E-P4-7); selector CPU target (E-P4-5) |

## Files
| # | File | Content |
| --- | --- | --- |
| 01 | NINE_PART_ARCHITECTURE_MAPPING | the 9 components → RWX responsibilities |
| 02 | THIRTY_SKILL_AUDIT.csv | 30 rows, verdict + reason + source |
| 03 | MODEL_ALLOCATION_MATRIX | routing by task class; E-P4-3 calibration |
| 04 | AGENT_RESPONSIBILITY_MATRIX | A1–A7 roles, path ownership, hand-offs |
| 05 | PLUGIN_AND_TOOL_INVENTORY | available vs unverified |
| 06 | HARNESS_CAPABILITY_MAP | Claude Code primary; DSH/Hermes/ECC rejected |
| 07 | GRAPH_ENGINEERING_MAP | G1–G10, which ship as data |
| 08 | RESEARCH_RESOURCE_MAP | 8 papers → experiments |
| 09 | HARDWARE_AND_COMPUTE_PLAN | Mac = correctness; native x86 = CPU |
| 10 | DEVELOPMENT_VS_PRODUCT | C-1..C-14; necessity test |
| 11 | CAPABILITY_REQUIREMENT_MATRIX.csv | requirements A–G × resource × agent × metric |
| 12 | INTEGRATION_COSTS | costs; 12 additional capabilities ranked |
| 13 | RESOURCE_RISK_REGISTER | R-22..R-31 |
| 14 | PHASE2_RESOURCE_BLUEPRINT | 30-min checks, DAG N1–N12, gates G1–G3 |

## Five most important findings
1. **Dev/product separation is the main compliance control.** Graphify's INFERRED edges, LLM output and the mutant corpus must never feed the shipped maps. Product maps come from our own deterministic stdlib builder (D-20, C-13).
2. **The cheap graph is enough for the product.** The stdlib import/symbol map costs ~1.3 s and 75 KB (E-P4-1). Graphify is ~90× larger (E-P4-2) and is useful only for agent exploration.
3. **Mutation-based held-out evaluation ranks #1** among the 12 additional capabilities, because misses (300 s each) dominate the score. Program slicing is rejected, because minimal slices are undecidable (Weiser 1984) and the window is short.
4. **The Mac cannot measure scorer CPU.** amd64 containers on Apple Silicon run under emulation (Docker docs). CPU is measured only on native x86 (GitHub-hosted x64 runners); the Mac is for correctness (D-23).
5. **Multi-model without confusion:** route models by task class, have a different model family review, and settle disagreements by experiment rather than majority vote (D-24).

## Decisions added
D-19…D-25 (`05_DECISION_LEDGER/DECISIONS.md`). Risks R-22…R-31. Sources S-040…S-096.

## Status
P04 complete. Waiting for the P05 instruction. No Phase 2 engineering was started.
