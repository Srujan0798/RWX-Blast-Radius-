# 17 — IMPLEMENTATION TASK DAG

P08 FILE 17 | AGENT A1 | 2026-11-21 | Protocol §11: complete implementation task graph. Fields per
task: ID / Module / Owner / Depends / Model tier / Skill / Input / Output / Acceptance / Validation /
Integration. Extends the P06 seed (17_PHASE2 §3: T0.1–T6.2) — those nodes are subsumed; IDs align to
P05/P07 experiment queue (E-00..E-20) as validation hooks. Parallelizable / critical path / high-risk
marked at the end.

| ID | Module | Owner | Depends | Tier | Skill | Input | Output | Acceptance criteria | Validation | Integration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | Architecture freeze | AG-1 | — | Premium | — | this dossier | signed contracts (07_) | AG-4 sign-off recorded | council #0 optional | unblocks all coding (g-arch) |
| T-02 | Repo scaffold + CI | AG-7 | T-01 | Standard | anthropics/skills | 15_ tree | repo + CI amd64 | CI green on empty replay | CI required checks | g0 |
| T-03 | Replay harness (E-00) | AG-7 | T-02 | Standard | Superpowers | kit | `just replay` | reproduces starter numbers exactly | kit ground truth | g1; unblocks maps+selector |
| T-04 | Parser A/B (AD-06) | AG-6 | T-03 | Standard | Matt Pocock | sample patches | parser choice | 30/30 parse; malformed→SUITE | DECISIONS row | council #1 |
| T-05 | B3 static pass (A3/A5/A6/A7) | AG-5 | T-03 | Standard | — | pin | artifacts + build logs | E-12 build checks; zero changed-element false negatives vs known diffs | graph-check | g2 input |
| T-06 | B4 labeled run (A1/A2/AN[t]) — PARALLEL with T-05 | AG-5 | T-03 | Standard | — | pin+env | A1/A2 + AN/Visible | E-11: per-test sets non-empty; spot-check 20 tests | integrity replay | g2 input |
| T-07 | B5 fixture map (A4) — PARALLEL | AG-5 | T-03 | Standard | — | pin | A4 | conftest chains resolved; E-17 conftest class clean | replay | g2 input |
| T-08 | B7 serializer + format (AD-05) | AG-5/AG-6 | T-05,T-06,T-07 | Standard | — | raw maps | maps/*.bin | round-trip equality; header/checksum tests | unit tests | contract freeze artifact |
| T-09 | B6 calibration (A8; E-04/E-08) — PARALLEL | AG-3 | T-03 | Std(prem.) | Superpowers | corpus | A8 | n≥100; Wilson intervals; θ0 documented | ledger row | gate ON decision |
| T-10 | M1 validator + loader | AG-7 | T-08 | Standard | — | maps | Environment | chaos F1/F2 → defensive mode | unit tests | M-contract |
| T-11 | M2 patch parser module | AG-6 | T-04,T-10 | Standard | Matt Pocock | patches | ChangeSet | contract tests; determinism | unit tests | g3 path |
| T-12 | M3 change intelligence | AG-6 | T-11 | Standard | — | ChangeSet+A6 | ChangeIntel | structural flag matches E-17 structural corpus | unit+replay | g3 path |
| T-13 | M4 graph engine (runtime) | AG-6 | T-08,T-10 | Standard | — | artifacts | query API | round-trip + hub-budget tests | unit tests | g3 path |
| T-14 | M5 impact engine | AG-6 | T-12,T-13 | Standard | — | intel | Evidence | E-18 attribution matches ablation | replay | g3 path |
| T-15 | M6 selection engine | AG-6 | T-14 | Standard | — | evidence | Selection | determinism ×3; audit completeness | unit+replay | g3 path |
| T-16 | M7 risk/fallback | AG-6 | T-15,T-09 | Std(prem. policy) | — | selection | FinalPlan | E-17 stress: 0 misses (BULWARK) | replay+corpus | gate decision |
| T-17 | M8 scheduler (E-15/E-07) | AG-6 | T-15 | Standard | — | plan+durations | Workers | kit anchors reproduced; ≤ LPT bound | unit tests | — |
| T-18 | M9 serializer + M10 guard | AG-6/AG-7 | T-16,T-17 | Standard | — | workers | stdout | make check clean; chaos F9–F11 | unit+chaos | g3 |
| T-19 | SENTINEL+PIVOT backup build | AG-6 | T-03,T-10 | Standard | — | maps subset | backup image | replay valid; miss=0 samples | g3 | EARLY SUBMISSION (T6.1, D-016) |
| T-20 | INTEGRAL integration + E-18 ablation | AG-6 | T-11..T-18 | Standard | — | all | integrated image | monotone ablation; E-13 ≤1.5× file-oracle | BENCHMARK_LEDGER | primary candidate |
| T-21 | Mutant corpus (E-14) | AG-6/AG-7 | T-20 | Standard | — | mutations | ground truth + replay | misses=0 binding gate | g3 (mutants) | LANCE/gate decisions |
| T-22 | CPU/wall measurement (E-16/E-19) | AG-7 | T-20 | Standard | — | image | telemetry report | CPU ≤10 s target/20 cap; wall ≤3.6 min | g3 budget | downgrade ladder |
| T-23 | Unseen-kind stress (E-17) | AG-3/AG-6 | T-21 | Std(prem.) | — | stress corpus | per-kind report | 0 misses; ≤20% SUITE-rate | ledger | council #3 |
| T-24 | Package freeze + submission ladder (E-20) | AG-7/AG-2 | T-20..T-23 | Standard | — | image | frozen entry + slots plan | g4/g5; H-B1 check (E-20) | freeze checks | T6.2 final choice |

## Structure analysis (protocol §11 required outputs)

- **Parallelizable**: T-05 ∥ T-06 ∥ T-07 ∥ T-09 (after T-03); M-module chain T-11..T-18 partially
  parallel by contract (M4 can start at T-08; M8 has no map dependency).
- **Sequential / critical path**: T-01 → T-02 → T-03 → T-06 → T-08 → T-13 → T-14 → T-15 → T-16 →
  T-18 → T-20 → T-21 → T-22 → T-24. T-19 (backup submission) branches early off T-03/T-10 — it is
  deliberately OFF the critical path so the tie-band ladder (D-016) is never blocked by graph work.
- **High-risk tasks**: T-05/T-06 (AN[t] capture semantics — UQ-20), T-12 (structural-flag soundness —
  UQ-22), T-16 (gate calibration — R-032), T-21 (corpus build time).
- **Integration bottleneck**: T-08 contract freeze — nothing downstream merges before it (P04 rule 4;
  single-writer ownership).
- **Model-tier discipline**: Premium reserved for T-01 policy, T-16 thresholds, T-23 unseen-kind rules,
  AG-4 reviews (D-022). Skills: Superpowers = TDD loop; Matt Pocock = implementation review;
  anthropics/skills = docs (15_); no skill enters the product tree.
