# TASK DAG (P11 §11) — Phase 2 dependency graph

Full 24-task record (12 fields per task): 08_INTEGRATED_SYSTEM_DESIGN/
17_IMPLEMENTATION_TASK_DAG.md. Condensed view with P11 priority classes:

| ID | Task | Owner | Depends | Priority |
| --- | --- | --- | --- | --- |
| T-01 | Architecture freeze | AG-1 | — | P0 |
| T-02 | Repo scaffold + CI amd64 | AG-7 | T-01 | P0 |
| T-03 | Replay harness (E-00) | AG-7 | T-02 | P0 |
| T-04 | Parser A/B | AG-6 | T-03 | P1 |
| T-05 | Static pass B3 (maps) | AG-5 | T-03 | P1 |
| T-06 | Labeled run B4 (AN[t]) | AG-5 | T-03 | P1 |
| T-07 | Fixture map B5 | AG-5 | T-03 | P1 |
| T-08 | Serializer + format freeze | AG-5/6 | T-05,06,07 | P0 |
| T-09 | Calibration B6 (E-04/E-08) | AG-3 | T-03 | P2 |
| T-10 | M1 validator + loader | AG-7 | T-08 | P0 |
| T-11 | M2 patch parser | AG-6 | T-04,T-10 | P0 |
| T-12 | M3 change intelligence | AG-6 | T-11 | P1 |
| T-13 | M4 graph engine | AG-6 | T-08,T-10 | P1 |
| T-14 | M5 impact engine | AG-6 | T-12,T-13 | P1 |
| T-15 | M6 selection engine | AG-6 | T-14 | P1 |
| T-16 | M7 risk/fallback | AG-6 | T-15,T-09 | P0 |
| T-17 | M8 scheduler | AG-6 | T-15 | P0 |
| T-18 | M9 serializer + M10 guard | AG-6/7 | T-16,T-17 | P0 |
| T-19 | SENTINEL+PIVOT backup build + EARLY SUBMISSION | AG-6 | T-03,T-10 | P0 |
| T-20 | INTEGRAL integration + ablation | AG-6 | T-11..T-18 | P1 |
| T-21 | Mutant corpus (E-14) | AG-6/7 | T-20 | P2 |
| T-22 | CPU/wall measurement | AG-7 | T-20 | P2 |
| T-23 | Unseen-kind stress (E-17) | AG-3/6 | T-21 | P2 |
| T-24 | Package freeze + submission ladder | AG-7/2 | T-20..T-23 | P0 |

Critical path: T-01 -> T-02 -> T-03 -> T-06 -> T-08 -> T-13 -> T-14 -> T-15 -> T-16 ->
T-18 -> T-20 -> T-21 -> T-22 -> T-24. Parallelizable: T-05 || T-06 || T-07 || T-09
(after T-03); M4 at T-08; M8 has no map dependency. T-19 is deliberately off the
critical path so the D-016 earliness ladder is never blocked by graph work.
Model tiers: premium only for T-01 policy, T-16 thresholds, T-23 unseen-kind rules,
AG-4 reviews; standard everywhere else. Skills: Superpowers (TDD loop), Matt Pocock
(review), anthropics/skills (docs) — dev-time only; NO skill enters the product tree.
