# 00 — EXECUTIVE SUMMARY

PROTOCOL: P09 — RWX Proof-of-Work, Benchmark Engineering & Experimental Validation (Phase 1: experimental planning and validation architecture)
AGENT: A1 | DATE: 2026-11-21 | DOSSIER VERSION: cumulative v1.8
PHASE BOUNDARY: PLANNING ONLY. Every experiment in this dossier has status PLANNED.
No experiment has been executed. No RESULT field anywhere in this dossier contains a
measurement. The only numbers below that are not plans are VERIFIED ARITHMETIC:
deterministic recomputations from officially shipped kit files (S005/S009), script
recorded at /home/z/my-project/scripts/p09_kit_arithmetic.py.

---

## 1. Mission

P01–P08 produced: official contract intelligence, competitive intelligence, capability
mapping, research intelligence, agentic harness architecture, seven competing technical
architectures, and one integrated engineering blueprint (primary INTEGRAL / backup
SENTINEL+PIVOT). None of it is worth anything unless the official evaluation system —
not architectural judgment — demonstrates it works. P09 therefore designs the complete
experimental methodology that Phase 2 will execute: what must be tested, how, with
which metrics, in which order, and under which conditions an architecture is rejected.

## 2. The ten questions P09 must answer — and where each is answered

| # | Question | Answer location |
| --- | --- | --- |
| 1 | What must be tested | 12 validation stages A–L (files 01–12), mapped from P09 §4–§15 |
| 2 | How it must be tested | per-stage experiment ledgers E-21..E-119 with procedure fields |
| 3 | What metrics are collected | 14_BENCHMARK_LEDGER_SCHEMA.csv (20-field official ledger) + stage metric tables |
| 4 | Which experiments run first | 13_EXPERIMENT_PRIORITY_QUEUE.md (P0/P1/P2/P3) |
| 5 | What constitutes success | 15_EXPERIMENTAL_DECISION_RULES.md §2 (per-experiment + per-architecture) |
| 6 | What constitutes failure | 15_EXPERIMENTAL_DECISION_RULES.md §3 (failure conditions, demotion ladder) |
| 7 | How competing implementations are compared | 05_ARCHITECTURE_COMPARISON_MATRIX.csv + fairness protocol E-50 |
| 8 | How overfitting is prevented | 09_GENERALIZATION_TEST_PLAN.md + anti-overfit rules E-86/E-91 |
| 9 | How compliance is validated | compliance column in every ledger + 12_ACCEPTANCE_GATES.md G1/G6/G7 |
| 10 | When an architecture is rejected | 15_EXPERIMENTAL_DECISION_RULES.md §5 (hard reject rules) |

## 3. Validation stage map (P09 §4–§15 → dossier files → experiment IDs)

| Stage | P09 § | File | Experiments | Governing question |
| --- | --- | --- | --- | --- |
| A — Baseline reproduction | 4 | 01_BASELINE_REPRODUCTION_PLAN.md | E-21..E-26 | Is our measurement environment identical in meaning to the official scorer? |
| B — Output/contract correctness | 5 | 02_INPUT_OUTPUT_TEST_PLAN.md | E-27..E-34 | Does the program honor the exact input/output contract under stress? |
| C — Test-selection correctness | 6 | 03_SELECTION_CORRECTNESS_PLAN.md | E-35..E-40 | Does the selected set contain the tests that actually fail? |
| D — Safety | 7 | 04_SAFETY_VALIDATION.md | E-41..E-49 | Is every selection technique safe against dynamic Python behavior? |
| E — Architecture comparison | 8 | 05_ARCHITECTURE_COMPARISON_MATRIX.csv | E-50..E-57 | Which architecture wins under the official score, fairly? |
| F — Ablation | 9 | 06_ABLATION_EXPERIMENTS.md | E-58..E-69 | Which components actually earn their cost? |
| G — Worker scheduling | 10 | 07_WORKER_SCHEDULING_BENCHMARKS.md | E-70..E-78 | What worker policy minimizes cost independently of selection? |
| H — Performance/resource profiling | 11 | 08_CPU_MEMORY_AND_RUNTIME_PROFILING.md | E-79..E-85 | Does the system fit CPU, memory, wall, and storage budgets? |
| I — Generalization | 12 | 09_GENERALIZATION_TEST_PLAN.md | E-86..E-93 | Does it survive change kinds the 30 samples do not contain? |
| J — Determinism/reproducibility | 13 | 10_DETERMINISM_AND_REPRODUCIBILITY.md | E-94..E-99 | Are results byte-stable and environment-reproducible? |
| K — Adversarial failure injection | 14 | 11_ADVERSARIAL_TEST_CATALOGUE.md | E-100..E-119 | Does every known failure mode fall back legally? |
| L — Acceptance gates | 15 | 12_ACCEPTANCE_GATES.md | G1..G7 | Is the submission formally releasable? |

Inherited experiment queue: E-00..E-10 (P05) and E-11..E-20 (P07) are absorbed into the
central ledger with their original IDs (cross-reference in 13_ §4); P09 allocates
E-21..E-119. One central ledger, one ID space, one status discipline.

## 4. Experiment governance (P09 §3) — binding rules

1. Every experiment carries: ID, architecture, hypothesis, input, configuration,
   procedure, expected output, metrics, acceptance threshold, failure condition,
   compliance check, reproducibility record (ledger template in 16_ §2).
2. Every experiment answers one concrete engineering question. No benchmark without a
   hypothesis; no hypothesis without a decision rule that can change the system.
3. Status discipline: PLANNED / RUNNING / COMPLETED / BLOCKED / RETIRED. A row without
   an executed procedure is PLANNED and its RESULT field stays empty. This dossier
   contains zero COMPLETED rows.
4. Illustrative numbers are permitted only in rows or blocks explicitly marked
   ILLUSTRATIVE and never inside RESULT fields (14_ notes column; 16_ §6).
5. The ledger is append-only. A corrected experiment is a new row referencing the old
   ID (P02 update-protocol rule 5).

## 5. The official scoring function — the only judge

All acceptance thresholds below derive from SCORING.md (S005, re-verified S047) and the
kit README (S009): per-commit cost = busiest worker load (ms arithmetic,
round(seconds*1000)) + 2,000 ms per non-empty worker; empty workers dropped; ≤ 8
workers; one miss = +300 s per affected commit; total = Σ commit costs + misses penalty
+ container CPU (user+sys, every process, build not charged); submission score = median
of 3 valid runs, floor((µs+50000)/100000)/10; rejection codes in fixed order (not_json,
wrong_shape, unknown_commit, repeated_commit, unknown_test, repeated_test,
too_many_workers, missing_commit, not_utf8). Generic precision/recall are reported
but never substitute for this score (03_ §4).

## 6. VERIFIED ARITHMETIC anchors (desk-computed from kit data, not experiments)

| Fact | Value | Consequence for P09 design |
| --- | --- | --- |
| Suite size | 1,620 tests, 1 skipped, 103.047 s total (ms-exact) | Selection space and scheduling anchors |
| Duration skew | p50 = 3 ms; 3 tests > 5 s hold 55.3% of suite; 14 tests > 1 s hold 76.2% | Makespan dominated by un-splittable long tests; worker-count decision must be duration-aware |
| Starter LPT-3 balance | max load 34.349 s = ideal to the ms; per-commit 40.349 s | Baseline decomposition anchor |
| Baseline identity | 40 × 40.349 = 1,614.0 vs board 1,614.1 (residual +0.1 s CPU, plausible); N=30 residual +403.6 s implausible; N=60 impossible | H-B1 (practice batch ≈ 40 commits) upgraded to arithmetic-supported; final confirmation stays with E-26 replay + one instrumented practice submission (E-20) |
| Worker optimality (full suite) | W=1: 105.047, W=2: 55.524, W=3: 40.349, W=4: 36.817, W=8: 44.817 s per commit | W=8 is provably worse than W=4 on the full suite — "more workers = better" is false by construction; E-70..E-78 quantify the general rule |
| Sample ground truth | 30 commits: 16 code / 8 fixture / 3 multi / 3 comment; 12 zero-fail; 73 failing-test slots; max 37 failing tests in one commit | Stage C replay denominators; zero-fail handling matters (12/30 commits) |

## 7. Anti-fabrication charter (P09 §2, binding)

DO NOT (and nothing in this dossier does): claim the official starter was executed;
claim a benchmark was reproduced without running it; invent test failure labels;
invent evaluator output; fabricate runtime measurements; modify the competition
submission; create patch→failing-test lookup tables; or present arithmetic derivations
as experiments. MAY (and this dossier does): study official evaluation documentation;
design benchmark methodology; define inputs/outputs; specify tools; design scoring
verification; construct test plans; research metrics; develop experimental pseudocode;
specify how Phase 2 executes and records results. Every "expected" value in this
dossier is a prediction to be checked, not a claimed observation.

## 8. What Phase 2 receives from P09

1. A trusted measurement environment specification (Stage A → GATE 1/GATE 3 evidence).
2. A 20-field benchmark ledger schema and reproduction-command discipline (14_).
3. 99 new specified experiments (E-21..E-119) + 21 inherited (E-00..E-20), prioritized
   P0/P1/P2/P3 with sequencing that protects correctness work from optimization work.
4. Seven measurable acceptance gates with owners, evidence mappings, and fallback
   behavior on failure (12_) — wired to the P08 task DAG (T-01..T-24).
5. Decision rules that can reject any architecture — including the P08 primary — on
   evidence (15_ §5), keeping P07/P08 recommendations falsifiable rather than
   ceremonial.

## 9. P09 acceptance gate self-check (protocol §20)

| Criterion | Where satisfied |
| --- | --- |
| Baseline reproduction specified | 01_ (E-21..E-26) |
| Official scoring represented accurately | 00_ §5 + 01_ §2 + 02_ §3 (rule-order parity E-30) |
| Input/output correctness covered | 02_ (E-27..E-34) |
| Test-selection safety covered | 03_ + 04_ (E-35..E-49) |
| Worker scheduling evaluated independently | 07_ (E-70..E-78, selection held fixed) |
| CPU and memory profiling planned | 08_ (E-79..E-85) |
| Competing architectures compared fairly | 05_ (fairness protocol E-50, controlled constants) |
| Ablation studies defined | 06_ (E-58..E-69, removal criterion explicit) |
| Generalization testing defined | 09_ (E-86..E-93, 12 change categories) |
| Adversarial failure cases documented | 11_ (ADV-01..ADV-20 → E-100..E-119) |
| Final acceptance gates measurable | 12_ (G1..G7 with numeric thresholds) |
| Methodology locally executable in Phase 2 | 16_ runbook (T0–T6, commands, ledger workflow) |

RESULT: P09 planning complete. All experiments PLANNED. STATUS: P09 DOSSIER READY.
