# 17 — PHASE2 OPERATING BLUEPRINT

P06 FILE 17 | AGENT A1 | 2026-11-21 | Protocol Section 16 deliverable 17: the concrete Phase 2
operating plan that turns this dossier into the running system. It updates P04 file 14 (T0-T6
timeboxes unchanged in intent) with the P06 operating mechanics: which loops are active, which gates
fire, where memory checkpoints and council sessions land, and the command surface. Clock basis: ~25.5 h
remaining at P06 close (R-002 update); final submission target >= 2 h before the earlier deadline
reading (D-021).

## 1. Phase plan with P06 mechanics overlaid

| Phase | Hours | Engineering content (P04 file 14) | P06 additions |
| --- | --- | --- | --- |
| T0 Bootstrap | 0-1 | env checks; repo scaffold (MIT, uv lock, digest-pinned Dockerfile); smoke checklist; sandbox lane intel refresh | install 4 skills via registry procedure (P1-1); event log live (P1-6); lane worktrees created; hooks skeleton armed; branch protection + required checks ON |
| T1 Measurement | 1-3 | port kit scorer into `just replay`; reproduce starter baseline; parser A/B (unidiff vs hand-rolled) | council #1 (parser + packaging) if flagged; run captures dir convention; first memory checkpoint |
| T2 Maps | 2-6 | G2/G1/G5 build; RULE_PROVENANCE started; MAP CONTRACT freeze -> g2 | AG-6 unblocked only at g2; graph-check recipe live |
| T3 Selector v1 | 4-9 | decision path v1; CPU profile first pass; g3 gate on sample | loops L2/L3/L5 active; council #2 (policy thresholds) at T3 end using E-04 calibration data |
| T4 Refinements | 9-15 | one change per replay cycle: heavy-test floor, fixture rules, import-time attribution, optional G4 | playbook first version bump ONLY on ledger evidence; council #3 (unseen-kind rules) |
| T5 Adversarial + freeze | 15-21 | mutant harness complete; worst-case robustness selection; package freeze | council #4 (final-entry + audit red-team); L8 full pass; NO new capabilities after this phase |
| T6 Submission ladder | 21-29 | defensible entry EARLY (<= hour 23); optimize in separate entry; deliberate final choice; last hours final-entry only (margin) | every slot = SUBMISSION event + feedback triplet; miss != 0 on any submission -> immediate rollback to last miss-free config (g7) |

## 2. Command surface (what a lane may run; everything else is a proposal)

```
just bootstrap   # g0: smoke checklist + scaffold checks
just replay      # selector image -> RUN_FLAGS -> kit score.py -> ledger row
just mutants     # replay vs mutant set -> per-kind miss breakdown
just gate        # g3: validity + miss=0 (sample+mutants) + CPU budget
just graph-check # task graph acyclicity + completeness
just package     # g4: freeze checks (digest, no cache mounts, size, stdout, provenance)
just submit      # g5: requires gate green + AG-4 sign-off recorded; burns a slot
```

Lanes never call docker directly (file 07 Section 6); `just` serializes the single heavy container.

## 3. Task-graph seed (initial nodes; AG-2 grows it dynamically under file 11 rules)

| ID | Task | Owner | Depends | Gate |
| --- | --- | --- | --- | --- |
| T0.1 | env + smoke | AG-7 | - | g0 |
| T0.2 | repo scaffold + CI | AG-7 | T0.1 | CI green |
| T0.3 | skills install + registry rows | AG-2 | T0.1 | smoke tests |
| T1.1 | replay harness + baseline reproduction | AG-7 | T0.2 | g1 |
| T1.2 | parser A/B | AG-6 | T1.1 | DECISIONS row |
| T2.1 | maps G2/G1/G5 + contract | AG-5 | T1.1 | g2 |
| T2.2 | RULE_PROVENANCE start | AG-3 | T1.1 | AG-4 |
| T3.1 | selector v1 | AG-6 | T2.1 | g3 |
| T3.2 | CPU thrift pass | AG-6 | T3.1 | g3 (budget) |
| T4.x | refinement cycle (one per evidence) | AG-6 | g3 | g3 after each |
| T5.1 | mutant harness complete | AG-6/AG-7 | T3.1 | g3 (mutants) |
| T5.2 | package freeze | AG-7 | T5.1 | g4 |
| T6.1 | defensible submission | orchestrator | g4+g5 | SUBMISSION event |
| T6.2 | final entry choice + submit | orchestrator | T5 robustness ranking | g6 |

## 4. Council calendar (Mode 1; independent drafts + adjudication; no voting)

| # | Window | Decision class | Inputs | Output |
| --- | --- | --- | --- | --- |
| 1 | T1 | parser + packaging defaults | kit evidence, A/B table | DECISIONS entry |
| 2 | T3 end | selection-policy thresholds | E-04 calibration + score economics | DECISIONS entry + constant changes |
| 3 | T4 | unseen-change-kind rule set | mutant registry + kinds | fail-safe rule set |
| 4 | T5 | final-entry choice + audit boundary red-team | robustness ranking + P10 plan | final-entry record |

Value measurement per session recorded in EXECUTION_HISTORY (file 13 Section 6). Sessions stop by T5
end (freeze discipline).

## 5. Memory checkpoints and ledger cadence

- End of every lane session: artifact + event + proposed ledger entries (file 09 Section 5).
- Phase boundaries T1-T6: orchestrator merges proposals, metrics rollup, EXECUTION_HISTORY entry,
  manifest regen at protocol boundaries only (not per phase).
- RISKS review at T3 and T5 (R-002 clock, R-008 kinds, R-019 deadline, R-024/R-028 from P06).

## 6. Handoff contracts (what P06 hands forward)

- To P07 (strategy/feasibility continuation): file 03 routing + file 16 priorities + council calendar;
  the degenerate-council rule if no second model family materializes.
- To P09 (POW/engineering execution): files 07/08/10/11/17 as the operating system; the P04 file 14
  timeboxes remain the schedule of record.
- To P10 (adversarial): file 12 + file 15 C-1..C-12 + red-team checklist hooks (L8 loop).
- To P11 (final packaging): file 15 boundary + g4 freeze checks + file 06 registry as the
  installed-tool declaration.

## 7. Stop rules (freeze policy, restated)

1. No new capability after T5 begins (P04 rule, reaffirmed).
2. No new work enters the final entry inside the last 3 h (D-021).
3. A failed gate blocks advancement - no gate is ever waived to hit a deadline; the ladder falls back
   to the last green config instead.
4. All loops respect caps (file 08); the orchestrator interrupts any loop past its cap during T5/T6.
