# 16 — PHASE 2 VALIDATION RUNBOOK

PROTOCOL: P09 | OWNER: AG-7 (execution) + AG-2 (sequence) + AG-4 (gates)
STATUS: PLANNED. Step-by-step execution of the P09 methodology inside the Phase 2
timeboxes (T0–T6 of the P08 blueprint; task DAG T-01..T-24). Everything here is
specification; every result row is created only when the step actually runs.

---

## 1. Timebox map (validation work inside the P08 DAG)

| Timebox | DAG focus | P09 work | Exit condition |
| --- | --- | --- | --- |
| T0 | workspace + kit bring-up | steps R-1..R-3 (Stage A) | E-22 green |
| T1 | harness + validator M1 | steps R-4..R-6 (Stage B floor) | E-27..E-31 green (G2) |
| T2 | Layer A artifacts B1–B9 | steps R-7..R-8 | artifact validation green (E-45 gate) |
| T3 | selection layers M2–M7 | steps R-9..R-11 (Stage C/D) | E-39 league + E-49 matrix (G3/G4) |
| T4 | scheduler M8 + budgets | steps R-12..R-13 (Stage G/H) | E-70..E-80 green (G5) |
| T5 | generalization + red team | steps R-14..R-16 (Stage I/J/K) | E-86..E-94 green (G6) |
| T6 | submission ladder | steps R-17..R-19 | G1..G7 recorded; backup sealed; INTEGRAL decision |

## 2. Ledger row template (P09 §3 fields — the central record)

```
EXPERIMENT_ID:
ARCHITECTURE:
HYPOTHESIS:
INPUT:
CONFIGURATION:
PROCEDURE:
EXPECTED_OUTPUT:
METRICS:
RESULT:            # empty until executed; then measurements ONLY
INTERPRETATION:
DECISION:
SOURCE_OR_COMMIT:
REPRODUCTION_COMMAND:
STATUS:            # PLANNED | RUNNING | COMPLETED | BLOCKED | RETIRED
```

Plus the 20 benchmark fields of 14_BENCHMARK_LEDGER_SCHEMA.csv for every run-bearing
row. Status discipline: unexecuted = PLANNED, never COMPLETED.

## 3. The runbook steps

### R-1..R-3 — Stage A (T0)
- R-1 Unpack kit; sha256-verify vs S009; record in ledger.
- R-2 `make build`; record image digest.
- R-3 `make sample` + `make check`; EXPECTED: 30 lines, 0 misses, simulated
  1,210.47 s; run E-21 parity battery; run E-23 decomposition; 3× byte-identity
  (E-94 first pass). EXIT: E-26 baseline certificate.

### R-4..R-6 — Stage B floor (T1)
- R-4 Implement M1 validator + local_scorer; run E-30 negative corpus to 100% parity.
- R-5 Run E-27/E-28/E-29 batteries (synthetic data only).
- R-6 Run E-31 chaos injections (F1–F11) + E-32 batch-scale + E-33/E-34.
  EXIT: GATE 2 green. Any red here stops everything else.

### R-7..R-8 — Layer A artifacts (T2)
- R-7 Build A1–A8 at the pin per D-044 (coverage run with requirements.lock env +
  SKIP_INTEGRATION=0 semantics; import/fixture/name graphs; checksums; triggers;
  calibration). Record sizes; E-45 capture-semantics audit; E-82 storage audit.
- R-8 Generate the E-49/E-88 mutation+structural corpus (n ≥ 100) with full-suite
  labels at build time; provenance rows for every patch. EXIT: artifacts validated.

### R-9..R-11 — Stage C/D (T3)
- R-9 E-35 replay harness; run E-36..E-40 for the BACKUP stack first (SENTINEL+PIVOT
  per D-016 earliness) then INTEGRAL.
- R-10 Run E-41..E-48 technique batteries + E-49 dynamic-feature matrix.
- R-11 Gate check: misses = 0 required anywhere before Stage E comparisons.
  EXIT: GATE 3 + GATE 4 evidence complete.

### R-12..R-13 — Stage G/H (T4)
- R-12 Run E-70..E-78 scheduling benchmarks on frozen selections; set M8 policy
  (adaptive k* if confirmed; else measured fixed W).
- R-13 Run E-79..E-85 profiling in the official envelope on x86 CI; enforce budget
  targets (CPU ≤ 10 s / 20 s cap; RSS ≤ 200 MB; wall margins). EXIT: GATE 5.

### R-14..R-16 — Stage I/J/K (T5)
- R-14 Run E-86..E-92 generalization suites; retune nothing on failing folds
  (structural defenses only).
- R-15 Run E-94..E-99 determinism drills on the exact candidate commits.
- R-16 Run E-100..E-109 adversarial catalogue; every ADV case green or its fallback
  demotion applied. EXIT: GATE 6.

### R-17..R-19 — Submission ladder (T6)
- R-17 SEAL the backup configuration EARLY: push repo (Dockerfile at top, MIT,
  ≤ 20 MB), submit, record hash + E-94 digests (earliness ladder D-016).
- R-18 Run the full gate battery on the INTEGRAL candidate commit; if G1–G6 green
  AND practice-board score beats the backup, submit INTEGRAL as the FINAL entry
  (track page commit selection); else keep backup as final.
- R-19 Final-build calibration refresh (E-10 lineage) + E-97/E-99 rebuild
  reproducibility proof; GATE 7 recording; freeze.

## 4. Illustrative ledger row (EXPLICITLY ILLUSTRATIVE — not a measurement, not a claim)

```
EXPERIMENT_ID: E-21
ARCHITECTURE: evaluator-infrastructure
HYPOTHESIS: local scorer matches kit score.py on all golden cases
INPUT: synthetic golden battery (≥100 cases)
CONFIGURATION: n/a (harness row)
PROCEDURE: run both scorers per case; diff verdict+score
EXPECTED_OUTPUT: 100% agreement
METRICS: agreement rate
RESULT: (empty — PLANNED; to be filled only after execution)
INTERPRETATION: (empty)
DECISION: (empty)
SOURCE_OR_COMMIT: kit S009 + tools/local_scorer.py <hash>
REPRODUCTION_COMMAND: python3 tests/evaluator/parity_battery.py --kit <kitdir>
STATUS: PLANNED
```

## 5. Reporting cadence and audit trail

- Every timebox ends with: ledger diff review (AG-4), gate status update, DECISIONS
  entries for any promotion/demotion/rejection, RISKS status updates, and a checkpoint
  ZIP (per D-009/D-014 sealing policy).
- The benchmark ledger (CSV, schema 14_) is the single source of truth for numbers;
  prose files may reference rows but never carry competing numbers.

## 6. What Phase 2 must NOT do (final boundary restatement)

1. Populate RESULT fields from anything other than executed procedures.
2. Mine practice-board outcomes or hidden feedback beyond officially published data.
3. Tune on failing generalization folds.
4. Ship any configuration whose gate evidence is red or missing.
5. Substitute diagnostic metrics for the official score anywhere in a DECISION.

## 7. Runbook exit criteria

P09 methodology is fully executed when: E-26 certificate; G1–G7 recorded for the
final submission; 120-experiment ledger dispositioned (COMPLETED with evidence, or
BLOCKED/RETIRED with reasons); DECISIONS/RISKS updated; MANIFEST + ZIP sealed. The
dossier then carries a defensible chain: architecture → experiment → measurement →
decision.
