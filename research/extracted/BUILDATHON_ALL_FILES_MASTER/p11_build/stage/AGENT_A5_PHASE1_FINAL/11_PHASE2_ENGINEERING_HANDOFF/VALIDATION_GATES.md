# INITIAL ACCEPTANCE GATES — FROM BASELINE TO COMPETITIVE SUBMISSION

P11 §10.F. Gates are pass/fail with evidence; failure blocks promotion; two consecutive G3
failures ⇒ stay on SENTINEL+PIVOT (last-green policy). Targets marked [H] are proposed until
measured; kit-verified anchors are quoted where available.

| Gate | Definition | Acceptance | Evidence |
| --- | --- | --- | --- |
| **G0 Baseline trusted** | E0 executed: starter run via kit Makefile; replica bit-matches score.py | simulated ≈ 40.349×N [KIT]; misses 0; CPU measured; board delta explained | ledger E0 + diff artifacts |
| **G1 Substrate built** | metadata maps regenerated; parser/AST audited | E3 100% coverage + completeness assertion (COR-07) + size gate; E1 30/30 patches + fuzz; E2 no silent gaps | audit outputs |
| **G2 Safety floor shipped** | **SENTINEL+PIVOT submitted** (three enumerated maps, union, PIVOT scheduler) | valid ×3; zero misses; score ≪ 1,614.1 s and ≈ file-oracle-class (~342 s/40 [KIT] + union overhead) + CPU | official score |
| **G3 Zero-miss calibrated selection** | wall + earn-in precision tuned under leave-one-kind-out | 0 misses on all 30 samples AND every held-out fold; savings vs G2 documented per rung | E4 ledger + per-fold report |
| **G4 Scheduling + hedging verified** | fee-aware W sweep + exact W≤2 + bounded search + hedging | chosen k = replica-best per commit; hedge invariant holds; CPU < 5 ms/commit | E-142/E-143 outputs |
| **G5 Robustness proven** | mutation fuzz (unseen kinds, GS-01..16 lineage) + renumbering join test | 0 misses on corpus; no unknown_test; comment-kind handled safely | E7/E-149 report |
| **G6 CPU + packaging compliant** | CPU audit + submission checklist + license audit | CPU ≤ budget [H ≤ ~2 s until calibrated]; wall ≤ 3 min with margin; checklist 100% | E8 + checklist |
| **G7 Final freeze** | last submission before cutoff (Sun 4:00 PM UTC) | best green variant entered (last-green if any gate red); all commits retained; reproducible after final rebuild | final ledger + repo state |

## Milestone ladder

1. Working baseline (G0) — understanding proven on real hardware.
2. First competitive submission (G2) — SENTINEL+PIVOT banks a safe legal score (shipping-first).
3. Calibrated intelligence (G3+G4) — wall + earn-in precision with zero misses.
4. Final-proofed entry (G5+G6+G7) — survives unseen kinds, CPU discipline, compliance.

## Target anchoring [KIT + board]

- Floor (select-all, best W): 36.817 s/commit ≈ 1,473 s/40 — safe, not competitive.
- File-oracle class: ~342 s/40 — SENTINEL+PIVOT lands in this class (union overhead above).
- Practice frontier: 131.5 s (best), 225.4 s (median) — the promoted INTEGRAL targets the
  frontier band; intra-file precision is the ~216 s/40 differentiator [KIT].
- Proposed promotion target: practice total ≤ ~250 s with zero misses before considering
  INTEGRAL as the entered submission [H; recalibrate against live board].
