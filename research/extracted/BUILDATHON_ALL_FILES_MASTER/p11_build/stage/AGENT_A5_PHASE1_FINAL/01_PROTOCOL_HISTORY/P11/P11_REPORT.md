# P11 REPORT — FINAL CONSOLIDATION (Scheduler Engineer, AGENT A5)

Date: 2026-11-21. Scope: P11 §1–§18 executed by agent A5 under its own ID.

## 1. What was executed

1. P01–P10 audit (four-state classification) — table in `00_AGENT_PROFILE/COMPLETION_STATUS.md`.
2. Source/evidence reconciliation — live re-verification of official pages and ten retained
   papers on 2026-11-21 (`12_SOURCE_AND_EVIDENCE/`); contradictions retained (prize amount;
   time limits/network notes), nothing silently corrected.
3. Architecture consolidation — PRIMARY (15 components A–O, nine fields each) and BACKUP with
   switch triggers (`07_WINNING_TECHNICAL_ARCHITECTURE/`); no experimental claims made.
4. P10 corrections integrated (`10_ADVERSARIAL_AUDIT/CORRECTIONS_REGISTER.md`); FMEA and
   disagreements registers rebuilt with reconstruction flags.
5. Nine-part operating architecture documented; dev/product separation enforced
   (`06_AGENTIC_HARNESS_ARCHITECTURE/`).
6. Skill catalogue status honestly recorded (catalogue text missing; T00) with interim
   capability-based activation list (`04_CAPABILITY_AND_RESOURCE_MAPPING/`).
7. Phase 2 handoff completed (`11_PHASE2_ENGINEERING_HANDOFF/`, 8 files, including the
   25-task DAG with critical path and the eight validation gates).
8. Packaging: MANIFEST.json + SHA256SUMS.txt generated from actual contents; ZIP verified
   (see `01_PROTOCOL_HISTORY/P11/PACKAGING_LOG.md`).

## 2. Final verdict of agent A5 (P11 §15)

Approves PRIMARY. A5's emphasis: scheduling alone (select-all across 8 workers) already beats the published baseline in every plausible scenario - bank that floor first, then spend selection risk budget carefully.

- Strongest technical finding: Under the verified formula cost = max load + 2000 ms x k, the optimal policy is searching all k in {1..8} with LPT partitions (never trusting the closed form), and spending the slack below the maximum load on miss-risk hedging - free insurance that the scoring rules pay for.
- Strongest rejected approach: Runtime ILP/bin-packing solvers: their marginal makespan gain over LPT+search is noise at this scale, and their CPU cost is charged to the score.
- Highest-priority remaining uncertainty: Exact CPU-accounting magnitude: starter CPU (Q2) and measurement noise determine how much CPU budget every other component really has.
- Most important Phase 2 experiment: E6: scheduling sweep across k=1..8 on real durations, verifying the hedge invariant and replica-best k selection.
- Recommended architecture: PRIMARY (scheduling components identical in both architectures).
- Backup approach: BACKUP shares K/L/N fully - scheduling is architecture-independent.
- Critical risks: R05 CPU over budget - charged directly to the score.; R12 nondeterminism across the 3 official runs.; F-09 rounding/empty-worker edge cases.
- Confidence assessment: 0.85: scheduling math is verified-formula arithmetic with a published worst-case bound; residual uncertainty is CPU measurement noise, not the algorithm.

## 3. Central council handoff acknowledgment (P11 §16)

This archive is submitted to the Chief Protocol Orchestrator, who will verify completeness,
cross-reference evidence, resolve conflicts and produce the consolidated Phase 2 blueprint.
Agent A5 does not assume its recommendation becomes the final design. Role-specific
council note: A5 notes for the council: the select-all-8 floor (~217-619 s + CPU depending on T) is the yardstick every agent should quote against; disagreements about expected scores should first recompute T from tests.json (Q1).

## 4. Declared residuals carried forward

- No experiments or benchmarks executed during Phase 1 (desk arithmetic on kit data only - VERIFIED ARITHMETIC, not benchmarking); all performance figures are hypotheses
- Two retained-paper DOIs are metadata-verified only (S059/S065) - record canonical DOIs at Phase 2 Day 1
- UQ-23: audit reading of non-enumerated artifacts remains the top residual compliance unknown (COR-08 drop-ladder pre-committed)
- Final tests.json renumbering behavior unverified until first final-cycle data (COR-06 ID-keying adopted; OQ-1)
- Server-side CPU accounting (OQ-3) calibrates only after the first practice submission
- Prize-amount contradiction retained (track page $5,000 vs directive $20,000) - no engineering impact
- Practice-board leaderboard numbers are as-of-capture (2026-11-21T09:41-09:52Z) and will drift
