# 04 — AGENT RESPONSIBILITY MATRIX (SEVEN-AGENT BUILD ARCHITECTURE)

P04 FILE 04 | AGENT A1 | 2026-11-21 | The P04 protocol's "seven independent parallel investigations" (R1-R7) were the INTELLIGENCE sweep (executed this cycle, see EXECUTION_HISTORY). This file defines the seven ENGINEERING agents for Phase 2. IDs are stable for the rest of the protocol.

## The seven agents

| ID | Role | Tier | Mission | Key outputs | Depends on | Parallel with | Validation gate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AG-1 | Strategic Architect | Premium | Own the selector architecture and the build/run phase split; final say on design within the official contract | Architecture doc; phase-split decision record | Dossier (P02-P04) | AG-4 | AG-4 review + council adjudication |
| AG-2 | Technical Planner | Standard | Own the task DAG, integration gates, submission schedule, tie-aware ladder (D-016) | TASK_GRAPH.md; submission calendar; freeze policy | AG-1 architecture | AG-3, AG-5, AG-7 | Gate checklist complete |
| AG-3 | Research Authority | Standard (premium consult) | Convert verified literature into implementable rules with derivation chains | RULE_PROVENANCE.md (rule -> citation -> experiment) | 08 file | AG-5, AG-7 | Every rule cites a source + experiment |
| AG-4 | Critical Reviewer / Red Team | Premium | Challenge omission rules, audit boundary, unseen-kind risk; gates every submission | Review minutes; red-team report (P10 input) | All | (gate) | Written objection or pass |
| AG-5 | Static-Analysis & Map Specialist | Standard | Generate G1/G2/G5 maps from the pinned commit; prove legality of every artifact | coverage map, import graph, fixture map; legality ledger | Contract (03 file of P02) | AG-3, AG-7 | Map vs replay: miss=0 on sample |
| AG-6 | Algorithm Engineer | Standard | Implement decision program: patch parse -> changed files -> closure -> LPT pack -> emit | selector.py + packing code; CPU profile | AG-5 map contract | AG-7 (after T2) | Local scorer: validity + score target |
| AG-7 | Benchmark & Reliability Operator | Standard | Own replay harness, CI amd64 verification, regression tracking, submission record-keeping | BENCHMARK_LEDGER rows; CI runs; submission log | Nothing (starts T0) | Everyone | Harness reproduces kit ground truth first |

## Coordination rules

1. **Single-writer ownership:** each artifact has exactly one owning AG; others read.
   Append-only ledgers (DECISIONS, BENCHMARK, EXECUTION_HISTORY) accept entries from
   any AG but only via the orchestrator's merge.
2. **Parallel-safe set (T0-T2):** AG-3 || AG-5 || AG-7 with AG-1/AG-2 converging.
   AG-6 joins when the map CONTRACT (formats, keys, fallback semantics) is frozen -
   expected at T2. AG-4 is a gate on every advance.
3. **Shared state:** the dossier tree + git on the MacBook is the only source of truth;
   no agent keeps private state that affects decisions (F8 rule). Scratch work lives in
   worktrees; merges go through the orchestrator.
4. **Conflict prevention:** interfaces defined before implementation (map schema first);
   any contract change = new DECISIONS entry + downstream re-validation.
5. **Output validation:** every AG task ends in a checkable artifact; the orchestrator
   runs the acceptance check before marking complete (V-rules apply to agents too).
6. **Escalation:** unresolved disagreement -> council (Mode 1): independent premium
   drafts + adjudication; the result and reasons logged (no majority voting).

## Mapping to P04 Section 2's role vocabulary

- Senior-level: AG-1 (strategic architect), AG-2 (technical planner), AG-3 (research
  authority), AG-4 (critical reviewer).
- Specialist: AG-5 (static-analysis specialist), AG-6 (algorithm engineer), AG-7
  (performance/benchmark specialist - the "performance specialist" slot).
- Execution: coding/testing/documentation/benchmark operations are distributed inside
  AG-5/AG-6/AG-7 briefs rather than separate headcount, because the sprint is small
  and file-ownership is the safer conflict barrier.

## Dev-time only

AG-1..AG-7 exist at development time. Nothing about this architecture runs inside the
competition container: the product is maps + a deterministic selector (Mode 7 wall,
file 10).
