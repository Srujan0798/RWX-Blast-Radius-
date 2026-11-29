# 00 — EXECUTIVE RED-TEAM SUMMARY

P10 FILE 00 | PROTOCOL P10 — RWX ADVERSARIAL COUNCIL, RED-TEAM CHALLENGE & ARCHITECTURE
STRESS TESTING | AGENT A1 | 2026-11-21 | DOSSIER: cumulative v1.9
Phase boundary: ADVERSARIAL ANALYSIS ONLY. Nothing in this dossier is an executed
experiment; the product does not exist yet (Phase 1 planning). Every failure here is a
mechanism analysis with a mandatory validation experiment; every number is either
VERIFIED ARITHMETIC on officially shipped kit data (script:
/home/z/my-project/scripts/p10_desk_arithmetic.py) or an ALLOCATION pending measurement.

---

## 1. Mission and method

P01–P09 produced the official-contract intelligence, competitive intelligence, capability
mapping, research dossier, harness architecture, seven competing architectures, one
integrated blueprint (primary INTEGRAL / backup SENTINEL+PIVOT) and a 120-experiment
validation plan. P10 exists to break all of it BEFORE the evaluator does: two stages —
STAGE A, seven independent red-team lanes (charter-scoped reviews of compliance, missed
tests, static analysis, graphs, coverage, scoring math, generalization, runtime, agentic
boundary, licensing); STAGE B, council challenge (12 disagreements registered, no majority
voting, official-rule/verified-arithmetic arguments outrank consensus).

## 2. Headline findings (the ten that matter)

1. **Two mathematical specification errors found and corrected.** "LPT solves the assignment
   exactly" is false (counterexample; kit-data cost gaps up to 2,000 ms/commit; 18.4 s per
   40-commit batch upper bound) → COR-02. The empty-plan gate θ0 = 6.15% was derived from
   the full-suite cost constant; the actual defensive plan costs 2–10 s, tightening θ0 to
   0.33–1.67% → COR-03. Both by VERIFIED ARITHMETIC (p10_desk_arithmetic.py).
2. **Two contract hazards that VOID RUNS**: fail-safe plans keyed on parsed commits rather
   than the /data/commits directory (missing_commit) and number-keyed artifacts vs a
   possibly renumbered final tests.json (unknown_test) → COR-05/COR-06. These are the
   highest-severity engineering findings: one invalid run voids all 3.
3. **The safety wall is identified precisely**: union + import reverse closure + fixture
   closure + import-failure insurance + config→SUITE + fail-safe emitter. The name graph is
   precision, not safety. Any simplification keeping the wall is safe by construction.
4. **Zero-miss supremacy quantified once more**: one miss (+300 s) = 8.15 full-suite
   commits; a single missed test outweighs ~18 s of accumulated scheduler/precision gains.
5. **The generalization posture is narrowed to what is provable**: structural superset laws
   (LG-1/LG-2/LG-3), never outcome prediction; permanent residuals (computed names,
   interaction effects, added-test files, unreachable code) documented, not hidden.
6. **The empty-plan gate is the only component that can miss without an exception** → it
   inherits the entire 300 s asymmetry: default-OFF, re-derived threshold, never
   unconditional empties.
7. **Compliance is clean but not bulletproof**: no spec violation found; UQ-23 (audit
   reading of non-enumerated artifacts A5/A6/A7) remains the top residual unknown with a
   pre-committed drop-ladder (COR-08); one genuinely UNKNOWN official behavior (patches
   adding test files) documented.
8. **Scheduler W-choice is mandatory, never constant**: W=8 provably worse than W=4 on the
   full suite (44.817 vs 36.817 s); tiny plans prefer W=1; exact per-commit fee-aware sweep
   confirmed as the only correct policy.
9. **The agentic minimum for the deadline**: AG-6 + AG-7 + AG-4 + AG-1 + part-time AG-3;
   ≤2 council sessions; replay harness as the only judge; premium models reserved for
   judgment work; nothing agentic in the image (Mode-7 wall).
10. **Verdict on the portfolio**: MODIFY PRIMARY (12 corrections), backup SENTINEL+PIVOT
    ships first and stays the final-submission default under any gate failure. A simpler
    competitor CAN outperform an elaborate one — one miss or one invalid run erases every
    sophistication dividend.

## 3. Dossier map

| File | Content |
| --- | --- |
| 01_OFFICIAL_COMPLIANCE_ATTACK.md | 19-rule contract reconstruction; component × rule matrix; violation hunt; gray-zone adjudications |
| 02_MISSED_TEST_FAILURE_CATALOGUE.md | 24 miss mechanisms (FN-01..24) with triggers, fallbacks, experiments; honesty class ledger |
| 03_PYTHON_STATIC_ANALYSIS_FAILURES.md | parsing/binding/runtime limits; safe/approximate/limited classification; NameRTS transfer challenge |
| 04_GRAPH_ENGINEERING_FAILURES.md | 13 graph failures; per-graph conceptual tests; merge/propagation verdicts; simpler representations |
| 05_COVERAGE_AND_DEPENDENCY_FAILURES.md | proves/does-not-prove matrix; 9 coverage failure modes; complement-vs-redundancy verdict |
| 06_SCORING_AND_OPTIMIZATION_ATTACK.md | independent scoring reconstruction; selection/scheduling/CPU attacks; score-increasing scenarios; corrected assumptions |
| 07_UNSEEN_CHANGE_GENERALIZATION.md | 16 structural scenarios; 3 falsifiable generalization laws; overfit-exposed constants |
| 08_CPU_MEMORY_AND_RUNTIME_FAILURES.md | 15 underperformance mechanisms; budgets/thresholds/ladders; WC-1..5 rehearsal scenarios; measurement obligations |
| 09_AGENTIC_SYSTEM_FAILURES.md | 12 dev-ops failure modes; useful-vs-complex verdict; minimum effective system; boundary enforcement |
| 10_LICENSE_AND_SOURCE_AUDIT.md | per-source license audit; MIT release conformance; paper-vs-repo reuse line |
| 11_FMEA_REGISTER.csv | 48 failures × 14 formal columns; qualitative probabilities; experiment wiring |
| 12_ADVERSARIAL_EXPERIMENTS.md | 36 new planned experiments E-120..E-155 across 12 attack categories; inherited-ID mapping |
| 13_PRIMARY_VS_BACKUP_CHALLENGE.md | ten questions answered; MODIFY PRIMARY verdict with evidence |
| 14_COUNCIL_DISAGREEMENT_REGISTER.md | Stage A lane summaries; 12 disagreements; cross-challenge compliance matrix |
| 15_ARCHITECTURE_CORRECTIONS.md | COR-01..COR-12 with triggers, experiments, priorities, costs; reaffirmed simplifications; rejected proposals |
| 16_FINAL_RED_TEAM_VERDICT.md | surviving architecture; required corrections; prohibited elements; falsifiability; gate self-check |

## 4. Evidence-class ledger for the whole dossier

| Class | Instances |
| --- | --- |
| VERIFIED FAILURE (reproduced) | 0 — nothing has been executed in Phase 1; stated explicitly rather than implied |
| SPECIFICATION VIOLATION (design conflicts with official rules) | 0 found in the architecture as specified |
| Specification ERRORS in our own mathematical claims (corrected) | 2 (LPT exactness; θ0 derivation) — VERIFIED ARITHMETIC |
| HIGH-CONFIDENCE RISK | contract hazards ×2; insurance/closure/config-rule mitigations ×4; scheduler gap ×1 |
| THEORETICAL FAILURE (mechanism + mandatory experiment) | ~35 across 02_/03_/04_/05_/08_ |
| UNKNOWN (insufficient evidence, documented) | UQ-23 reading; added-test-file behavior; interaction effects; unreachable-code reachability |
| RESOLVED (corrected by this dossier) | COR-01..COR-12 items with validating experiments |

## 5. Ledger integration (this protocol)

- DECISIONS: D-055 (P10 adjudications + MODIFY PRIMARY), D-056 (COR-02/03 mathematical
  corrections adopted), D-057 (contract hardening COR-05/06/07 adopted), D-058 (P10
  experiment ID space E-120..E-155 allocated to the central ledger).
- RISKS: R-040 (contract-void hazards), R-041 (gate miscalibration), R-042 (scheduler
  suboptimality), R-043 (unresolved audit reading UQ-23 posture) + R-002 clock update.
- SOURCE_REGISTER: S051 (P10 consolidated-input register; desk-arithmetic script
  registered).
- MANIFEST regenerated; checkpoint ZIP sealed per D-009/D-014.

## 6. P10 acceptance gate self-check

ALL 15 §20 criteria pass — evidence mapping in 16_ §E. No criterion is satisfied by
assertion alone: each maps to a file section, a register row, or a planned experiment.

STATUS: P10 COMPLETE. The red team's summary sentence: the architecture survives because
its safety is structural and its precision is optional — keep the wall, make precision earn
its way in, harden the contract, fix the two mathematical errors, and ship the backup first.
