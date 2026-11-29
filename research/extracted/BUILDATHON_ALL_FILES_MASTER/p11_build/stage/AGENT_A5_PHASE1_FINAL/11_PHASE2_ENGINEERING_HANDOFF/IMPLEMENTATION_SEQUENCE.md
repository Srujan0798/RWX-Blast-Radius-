# IMPLEMENTATION SEQUENCE — CORRECTED INTEGRAL, SHIPPING-FIRST

P11 §10.D. Order chosen so every module is testable when it lands, with the validator/scorer
first (trust anchor) and the conservative SENTINEL+PIVOT submission early (banks a legal score
before precision work begins — last-green policy).

| Step | Module (component; original name) | Why this position | Depends on |
| --- | --- | --- | --- |
| 1 | **Scorer replica + contract battery (M; M1/M10)** | trust anchor; G0.2 vs shipped score.py | kit |
| 2 | **Patch parser (B; M2/unidiff) + directory enumeration (COR-05)** | cheapest signal; contract hardening | none |
| 3 | **Metadata generator core (A/F/G; A1/A3 maps)** — coverage L1, imports L2b, fixtures L1f, durations (ID-keyed, COR-06/07) | the legal knowledge substrate | kit data |
| 4 | **Safety wall selection (I; BULWARK union) + R-rules (COR-04)** | zero-miss conservative plan | steps 2–3 |
| 5 | **Scheduler (K/L; PIVOT, COR-02)** | converts plan to score | step 4 |
| 6 | **Integration + E0/E0b → submit SENTINEL+PIVOT (G2)** | shipping-first floor | steps 1–5 |
| 7 | **Calibration (E4; leave-one-kind-out) on wall+L1b** | earn precision safely | step 6 |
| 8 | **Precision gates: E-12/E-14 (function L2), LANCE two-key (XD-11)** | promote only on green | step 7 |
| 9 | **AEGIS gate recalibration (COR-03; θ0 band)** | empty-plan lever, ON only with margin | step 7 + E-08 lineage |
| 10 | **CPU discipline (N; THRIFT) + size gates (A)** | protect margin | any measured run |
| 11 | **Packaging/compliance (O; COR-08 drop-ladder, COR-12 attribution)** | continuous, checklist-gated | all |

Rule: no tuning before G0; no submission before G2; no precision promotion before G3+G5;
final freeze honors last-green (G7).
