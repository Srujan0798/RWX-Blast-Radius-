# 16 — FINAL RECOMMENDATION

P07 FILE 16 | AGENT A1 | 2026-11-21 | Protocol refined §19 ("a primary recommendation and backup
architecture are justified") + first list §14 A–H (strongest individual / hybrid / safest / fastest /
best balance / most promising novel improvement / strongest counterargument / conditions that would
change the recommendation). All configurations remain gated on E-11..E-20; nothing here is a claim of
validated performance.

---

## 1. The required A–H verdicts

- **A. Strongest individual (non-integrated) architecture**: BULWARK (union-of-evidence selection) —
  highest weighted score among selection-only designs (7.75).
- **B. Strongest hybrid**: INTEGRAL with BULWARK core + AEGIS gate + PIVOT + THRIFT (7.95) — the only
  design that attacks every score term simultaneously (01 §7 matrix).
- **C. Safest**: BULWARK with LANCE disabled and gate disabled (defensive floor instead of empty
  plans) — maximal superset selection; SENTINEL+PIVOT is the safest *simple* configuration and the
  audit-proof one.
- **D. Fastest plausible**: LANCE variant of INTEGRAL (highest reduction score, 9) — corpus-gated;
  "fastest plausible" ≠ "recommended default".
- **E. Best balance of safety and score**: INTEGRAL-BULWARK-core with gate ON (post-E-08) — this is
  the primary recommendation.
- **F. Most promising novel improvement**: the import-failure insurance rule (07 §4) — it converts the
  official "file cannot be imported = all its tests fail" semantics from a hidden miss channel into a
  cheap, sound whole-file rule, and it is what makes intra-file refinement legal at competition risk
  levels. Runner-up: string-literal registry edges (05 §4).
- **G. Strongest counterargument against our own preferred architecture**: INTEGRAL is the most
  complex artifact in the portfolio (~5–8 dev-days, eight artifacts, seven switches) built by a
  time-boxed team under a live-event clock; its dominant failure mode is not science but engineering —
  a subtle graph bug or CPU overrun that a SENTINEL-class competitor simply cannot have. The portfolio
  answers this structurally: every layer is ablation-revertible and SENTINEL+PIVOT ships first
  regardless (below).
- **H. Conditions that would change the recommendation** (each is a concrete experiment outcome):
  1. E-12 duration-weighted skipping < 15% at zero misses → demote L2 to module granularity or drop
     (keep checksum layer for the import-safety rule).
  2. E-14 corpus miss attributable to LANCE or any refinement → LANCE OFF for the submission; BULWARK
     core stands.
  3. E-16 CPU > 20 s or E-19 wall breach → artifact downgrade ladder (09 §7); if still breached →
     SENTINEL+PIVOT.
  4. E-20 contradicts H-B1 (n ≠ 40) → all batch-scaled estimates recalibrated (R-030).
  5. Audit posture on non-enumerated artifacts hardens (UQ-23) → A5/A6/A7 dropped to the three
     enumerated maps + arithmetic layers; score cost documented, compliance preserved.
  6. Wall-clock/energy budget collapse (R-002 clock) → ship SENTINEL+PIVOT immediately, continue
     INTEGRAL as a separate branch, submit only what is gated.

## 2. Primary recommendation (post-gate target configuration)

**INTEGRAL** = L1 coverage-hash ∪ L1b function refinement (inside selected files only) ∪ L2 name-graph
reachability ∪ L2b import backstop (whole-file on structural/import-risk) ∪ L1f fixtures ∪ L3 triggers
∪ R-rules → AEGIS empty-plan gate (θ0 = 6.15%, calibrated) → PIVOT exact scheduling → THRIFT emitter.
Defaults: BULWARK union core; LANCE OFF until E-14+E-17 are perfect; gate ON only after E-08.

## 3. Backup recommendation (ships FIRST regardless)

**SENTINEL + PIVOT**: three sanctioned maps, union selection, conservative expansion, full-suite
fallback triggers, exact scheduler. Deployable in ~1–2 dev-days, audit-trivial, miss-resistant by
construction on the sample set, estimated replay economics between file-oracle and full suite
(01 §6.2; E-13 measures). Per D-016 earliness ladder, a defensible early submission exists before any
graph code is trusted.

## 4. Seven-workstream self-challenge ledger (first list §9; honest framing)

The seven investigation lanes below are this agent's structured design workstreams (not seven
independent model instantiations — council sessions with independent model drafts remain a Phase 2
mechanism per D-030; none was convened for P07):

| Lane | Owned | Preferred | Strongest self-counterargument (recorded) |
| --- | --- | --- | --- |
| WS-1 | SENTINEL (03) | safe MVP | cannot win, only place — forfeits ~216 s/40 to intra-file rivals |
| WS-2 | SCRYER (04) | precision | unsafe standalone on dynamic Python; its value exists only behind a union |
| WS-3 | NAMER (05) | fine-grained reachability | headline paper numbers ride on evidence we cannot legally reproduce; sqlglot may collapse toward import-inflation |
| WS-4 | BULWARK/LANCE (06) | composition | union can be dragged by one junk layer; two-signal rule fails on correlated blind spots |
| WS-5 | AEGIS (07) | decision policy | tier boundaries are judgment calls; a misdrawn boundary is a silent T4 miss |
| WS-6 | PIVOT (08) | scheduling | LPT worst case binds on adversarial vectors; exact solver is CPU-infeasible |
| WS-7 | INTEGRAL/THRIFT (09/10) | integration | complexity itself is the risk; every layer must be ablation-revertible or it is a liability |

## 5. What would make this dossier wrong (scientific honesty)

- If E-11/E-12 show the labeled run cannot capture AN[t] cleanly (capture semantics), L2's test side
  has no evidence source → NAMER degrades to module-level static matching.
- If the board's 1614.1 baseline decomposition is NOT n×40.349 (H-B1 fails), absolute targets shift;
  the relative economics (300 s vs per-commit costs) — which drive every design decision — do not.
- If unseen final kinds concentrate on the residual channels (R4/R9), the correct posture is the
  safest configuration; the scorecard's feasibility column then dominates (SENTINEL rises).

## 6. Immediate Phase 2 sequence (compressed window, D-021)

1. E-00 harness → 2. E-01/E-11 (maps) + E-07/E-15 (scheduler) in parallel → 3. SENTINEL+PIVOT
   submission (early defensible score, D-016) → 4. E-12/E-14/E-16 gates → 5. INTEGRAL submission
   only past gates → 6. E-20 batch-size confirmation → 7. final-entry selection by worst-case
   robustness (16 §8 conditions), ≥ 2 h before cutoff, no new work inside the last 3 h.
