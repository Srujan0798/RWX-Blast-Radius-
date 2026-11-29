**Agent A1 — Research Lead & Track Intelligence**
**P09 — RWX Proof-of-Work, Benchmark Engineering & Experimental Validation**
**Date:** 2026-11-21 | **Status:** COMPLETE (all experiments **PLANNED** — zero experiments executed)

---

## EVIDENCE LEGEND

- **[PROTOCOL]** — from pasted P02/P05/P08/P09 text
- **[DERIVED]** — derived mathematically from [PROTOCOL]
- **[DESIGN]** — my engineering proposal
- **[UNKNOWN]** — not established
- **[PLANNED]** — experiment designed, not run

**Every experiment in this document has status PLANNED. No benchmark, scorer run, or Docker build has occurred in this chat. The 30-sample answer set, the live SCORING.md, and the starter archive are all unavailable to me.**

---

## A. EXECUTIVE SUMMARY

The validation strategy rests on one principle: **P0 experiments gate everything else, and the safety gate (zero misses on 30 samples + adversarial suite) gates submission.** If P0 fails, no amount of P1/P2 optimization matters.

**Six hard gates** decide whether we submit at all:

| Gate | Blocks | Pass criterion |
|---|---|---|
| **G1** Baseline reproduction | All measurement | Our local scorer reproduces 1,614.1 s ± 1% on the starter [PROTOCOL] |
| **G2** amd64 coverage build | Primary architecture | `pytest --cov-context=test` completes in < 600 s [UNKNOWN until measured] |
| **G3** Output contract | Any submission | 30/30 sample commits produce valid JSON lines; 0 parse rejections |
| **G4** Zero misses on 30 samples | Any submission | Miss count = 0 on official practice answers [PLANNED] |
| **G5** Zero misses on adversarial suite | Any submission | 6 synthetic categories pass [PLANNED] |
| **G6** amd64 runtime compliance | Any submission | Image runs in 2 CPU / 4 GB / 180 s with no network [PLANNED] |

**The single non-negotiable:** G4 + G5. If either fails, we do not submit the aggressive H2 architecture. We submit Backup A+E+F or nothing.

**What Phase 2 must actually measure (currently [UNKNOWN]):**
- Does sqlglot's coverage-instrumented test suite fit in 10 min?
- What are the real test durations in `tests.json`?
- What is the actual build-time CPU cost?
- Do the sample answers exist as a readable file, or only as a scorer input?

The runbook in §R is the execution order.

---

## B. EXPERIMENTAL GOVERNANCE

### B.1 Ledger schema (mandatory fields)

`benchmark_ledger.csv` — every experiment row has these columns:

```
experiment_id, commit_hash, architecture_version, source_revision,
dataset, config_name, worker_count, selected_test_count,
missed_test_count, false_positive_count,
simulated_test_seconds, worker_overhead_seconds,
cpu_seconds, wall_clock_seconds, peak_memory_mb,
official_score, validation_status, result_timestamp,
reproduction_command, notes
```

`validation_status` ∈ `{PLANNED, RUNNING, PASS, FAIL, INCONCLUSIVE, ENV_ERROR}`.
A row with status `PLANNED` never has measured values — only expectations.

### B.2 Experiment record format (per experiment)

```
EXPERIMENT_ID: E4
ARCHITECTURE: H2 (M1–M9)
HYPOTHESIS: H2 achieves zero misses on 30 sample commits
INPUT: sample patches + sample answers + graph_artifacts/
CONFIG: k ∈ 1..8, LPT scheduler, fallback on
PROCEDURE: run local scorer, count misses
EXPECTED: miss_count = 0
METRICS: miss_count, total_cost, per-commit cost
RESULT: (blank until Phase 2)
INTERPRETATION: (blank until Phase 2)
DECISION: pass → proceed to E5; fail → expand Tier 3/4
SOURCE_COMMIT: —
REPRODUCTION_COMMAND: (blank until Phase 2)
```

### B.3 Rules

1. **No measured value without a reproduction command.** If the command isn't logged, the value doesn't count.
2. **No scoring claim without a scorer artifact.** Hand-computed scores are labelled `MANUAL_ESTIMATE`, never `OFFICIAL`.
3. **No comparison without the same input.** A/B experiments hold dataset, scorer version, and CPU limits constant.
4. **Every experiment answers one question.** Multiple questions → split into multiple IDs.

---

## C. STAGE A — BASELINE REPRODUCTION

**Purpose:** establish a trusted local measurement environment before any new selector runs. If we cannot reproduce 1,614.1 s [PROTOCOL], no later comparison is meaningful.

### E1 — Baseline reproduction

| Field | Value |
|---|---|
| **ID** | E1 |
| **Status** | **PLANNED** |
| **Hypothesis** | Starter "run every test" selector reproduces the official 1,614.1 s ± 1% |
| **Input** | `blast-radius-sample.tar.gz` unpacked; `make sample` [PROTOCOL] |
| **Config** | Starter defaults (3 workers, 2 CPU, 4 GB per [PROTOCOL]) |
| **Procedure** | Unpack, build, run 30 commits, capture stdout, score with bundled local scorer |
| **Measured** | Total simulated seconds, miss count (must be 0), CPU seconds, wall-clock |
| **Pass** | Total ∈ [1,598, 1,630] ms; miss_count = 0 |
| **Fail** | Outside range → environment mismatch (different test durations, different python version, different coverage build) → investigate before proceeding |
| **Compliance** | Uses only official starter; no modification |
| **Reproduction** | `bash scripts/run_baseline.sh > baseline.log 2>&1; python score.py baseline.log` |

### E1b — Scorer semantics probe

| Field | Value |
|---|---|
| **ID** | E1b |
| **Status** | **PLANNED** |
| **Hypothesis** | We understand every field of `score.py`: worker cost, miss penalty, CPU charge, empty-worker drop |
| **Procedure** | Read `score.py`; hand-construct one synthetic output; verify score matches hand calculation |
| **Specifically answer** | (a) Is build-time CPU charged? (b) How does scorer handle skipped test IDs? (c) Does stdout size limit reject before or after parse? |
| **Pass** | Hand calculation matches scorer output exactly |
| **Fail** | Read again; our P02 math was from [PROTOCOL] and may be wrong |

**This is the first real experiment in Phase 2. Everything in P02 §C depends on it.**

---

## D. STAGE B — INPUT/OUTPUT CONTRACT CORRECTNESS

### E2 — Output contract fuzz

| Field | Value |
|---|---|
| **ID** | E2 |
| **Status** | **PLANNED** |
| **Hypothesis** | M9 serializer + M10 validator reject every invalid shape described in [PROTOCOL] |
| **Input** | 15 hand-crafted invalid JSON lines + 10 valid lines |
| **Procedure** | Feed each through M10; check accept/reject |
| **Coverage** | Missing `workers`; wrong key; duplicate commit; `3.5` test ID; unknown test ID; 9 workers; empty worker not dropped; BOM; non-UTF8 byte; >2MB stdout; `NaN`; trailing garbage; missing newline; duplicate test across workers; `true` as test ID |
| **Pass** | Every invalid case rejected with correct error class; every valid case accepted |
| **Fail** | M10 hole → fix before E4 |

### E3 — Input contract edge cases

| Field | Value |
|---|---|
| **ID** | E3 |
| **Status** | **PLANNED** |
| **Hypothesis** | M1/M2/M3 handle malformed patches without crashing the batch |
| **Input** | Empty patch; patch with only `---`/`+++`; patch touching non-Python file; patch with rename; patch with file deletion; patch that fails `git apply` |
| **Pass** | Each produces a valid JSON line (Tier 4 fallback), batch completes |
| **Fail** | Any uncaught exception → batch abort → fix M3 or entrypoint catch |

---

## E. STAGE C — SELECTION CORRECTNESS (SAFETY)

**These are the experiments that decide whether we submit.**

### E4 — Zero misses on 30 sample commits

| Field | Value |
|---|---|
| **ID** | E4 (a.k.a. the safety gate) |
| **Status** | **PLANNED** |
| **Hypothesis** | H2 selection includes every failing test on every sample commit |
| **Input** | 30 sample patches; sample answers (from starter kit) |
| **Procedure** | Run H2 end-to-end; diff selected tests vs. failing set per commit |
| **Measured** | `missed_commits` (target 0), `missed_tests`, `total_cost`, `per_commit_cost[]` |
| **Pass** | `missed_commits == 0` |
| **Fail** | Inspect missed commit → identify missing Tier 1/2/3 mapping → expand fallback → re-run E4 |
| **Note** | One miss = do not submit. There is no "mostly correct" for this gate. |
| **Reproduction** | `python entrypoint.py --data sample/ --artifacts graph_artifacts/ > out.json; python score.py out.json sample/answers.json` |

### E5 — Adversarial suite zero misses

| Field | Value |
|---|---|
| **ID** | E5 |
| **Status** | **PLANNED** |
| **Hypothesis** | H2 fallback handles all 6 synthetic change categories |
| **Input** | 6 synthetic patches (see E5.x below) against sqlglot |
| **Procedure** | Apply each patch; run full test suite under coverage to find actual failing tests; run H2; compare |
| **Pass** | 6/6 zero misses |
| **Fail** | Document which category missed; add a Tier 4 rule; re-run E4 to check no regression |

**E5 sub-experiments** (each its own ledger row):

| Sub-ID | Change kind | Trigger expected |
|---|---|---|
| E5.1 | Comment-only | Tier 1 (coverage picks it up) or Tier 3 |
| E5.2 | Import-only | Tier 2 or Tier 3 |
| E5.3 | Fixture change | Tier 4 |
| E5.4 | Multi-file coordinated | Tier 1 ∪ Tier 2 |
| E5.5 | Uncovered symbol | Tier 3 |
| E5.6 | Parse failure (syntactically broken post-patch file) | Tier 4 |

### E6 — Fallback trigger rate

| Field | Value |
|---|---|
| **ID** | E6 |
| **Status** | **PLANNED** |
| **Hypothesis** | Tier 3 + Tier 4 trigger on <30% of sample commits |
| **Rationale** | If >30%, precision gain over Backup A+E+F evaporates [DESIGN from P07 AD-01] |
| **Pass** | <30% |
| **Fail** | Investigate coverage granularity (line vs. symbol) or switch to Backup A+E+F |

---

## F. STAGE D — ARCHITECTURE COMPARISON (controlled)

### E7 — Head-to-head architecture matrix

| Field | Value |
|---|---|
| **ID** | E7 |
| **Status** | **PLANNED** |
| **Hypothesis** | H2 outperforms Backup A+E+F by ≥20% total cost with zero misses both |
| **Constant** | Same 30 sample patches; same scorer; same hardware; same LPT scheduler; 3 repetitions, take middle |
| **Independent variable** | Selection algorithm (A → A+E+F → H2 → H1 → C) |
| **Measured per row** | total_cost, missed_commits, selected_test_count, cpu_seconds, wall_clock |
| **Decision rule** | If H2 total < 0.80 × (A+E+F total) AND both miss=0 → ship H2. Else → ship A+E+F. |
| **Rationale** | P07 §L red-team: complexity must pay for itself |

**Architectures tested (each a ledger row):** Conservative file-level, Import-only, AST-only, NameRTS-adapted, D1 coverage+graph, A+E+F, H2.

### E8 — NameRTS cascade diagnostic

| Field | Value |
|---|---|
| **ID** | E8 |
| **Status** | **PLANNED** |
| **Hypothesis** | NameRTS skips ≥50% of test files on sqlglot samples |
| **Purpose** | If skipping <30%, cascade is occurring; NameRTS is not worth its build cost → AD-09 confirmed |
| **Not a submission gate** | Diagnostic only |

---

## G. STAGE E — ABLATION

### E9 — Component contribution matrix

| Field | Value |
|---|---|
| **ID** | E9 |
| **Status** | **PLANNED** |
| **Method** | For each component, disable it in H2 and measure cost + miss delta |

| Ablation | What's removed | Expected cost delta |
|---|---|---|
| E9.1 | Coverage map (graph only) | +15–30% cost [DESIGN] |
| E9.2 | AST symbol graph (coverage only) | Miss risk up (indirect deps) |
| E9.3 | Import graph (no importer expansion) | Miss risk up on cross-module changes |
| E9.4 | Fixture map (Tier 4 skips fixture trigger) | Miss risk on fixture changes |
| E9.5 | Tier 3 fallback | Miss risk on uncovered symbols |
| E9.6 | Tier 4 fallback | Miss risk on parse failures |
| E9.7 | LPT per-commit k (fixed 8) | +5–15% worker overhead |
| E9.8 | LPT per-commit k (fixed 1) | Misses cost; makespan blowup |

**Decision rule:** if removing a component produces **no cost increase and no miss**, remove it (simplification). Any component that costs CPU but does not reduce total score gets flagged.

---

## H. STAGE F — WORKER SCHEDULING (independent)

### E10 — Scheduling strategy comparison

| Field | Value |
|---|---|
| **ID** | E10 |
| **Status** | **PLANNED** |
| **Hypothesis** | LPT-enumerated k dominates all fixed-k options on total cost |
| **Constant** | Same selected test set per commit (from H2), same durations |
| **Variants** | k=1, k=2, k=4, k=8, greedy (no k choice), LPT k-enumerated |
| **Measured** | Sum of (makespan + 2000·k) across 30 commits; wall-clock of scheduler itself |
| **Pass** | LPT k-enumerated total ≤ min(all fixed-k totals) |
| **Fail** | Investigate tie-breaking or test duration rounding |

**Expected outcome [DERIVED]:** LPT-enumerated ≥ fixed-k is guaranteed by construction — this experiment confirms the implementation, not the theory.

---

## I. STAGE G — PERFORMANCE PROFILING

### E11 — Resource profile

| Field | Value |
|---|---|
| **ID** | E11 |
| **Status** | **PLANNED** |
| **Method** | Run H2 image under `docker run --cpus=2 --memory=4g` in `linux/amd64` with `/usr/bin/time -v` |
| **Measured** | peak RSS, user CPU, system CPU, wall-clock, startup time, per-phase breakdown |
| **Threshold** | Total CPU < 5% of total simulated makespan [DESIGN from P07 §B.3] |
| **Fail** | Precompute more at build time; simplify runtime |

### E12 — Build-time resource profile

| Field | Value |
|---|---|
| **ID** | E12 |
| **Status** | **PLANNED** |
| **Method** | `time docker buildx build --platform linux/amd64` with resource logging |
| **Measured** | Wall-clock, per-stage CPU, peak memory |
| **Threshold** | Total wall ≤ 600 s [PROTOCOL]; peak RAM ≤ 8 GB [PROTOCOL] |
| **Fail** | Drop coverage (switch to Backup A+E+F) or parallelize AST + coverage stages |

### E13 — Artifact size audit

| Field | Value |
|---|---|
| **ID** | E13 |
| **Status** | **PLANNED** |
| **Measured** | `du -sh graph_artifacts/*.json` |
| **Threshold** | Total ≤ 16 MB [DESIGN]; repo total ≤ 20 MB [PROTOCOL] |
| **Fail** | Compress with `zlib`, or reduce coverage to symbol-level-only |

---

## J. STAGE H — GENERALIZATION

### E14 — Leave-one-category-out

| Field | Value |
|---|---|
| **ID** | E14 |
| **Status** | **PLANNED** |
| **Method** | Train (calibrate) on 24 of 30 sample commits; evaluate on held-out 6 |
| **Purpose** | If miss count is 0 on held-out set, H2 generalizes; if >0, overfitting |
| **Note** | No model is "trained" in H2 — this is calibration of Tier 3/4 thresholds and fallback rules |
| **Pass** | Held-out miss = 0 |
| **Fail** | Expand Tier 4; do not submit until E4 and E5 both pass again |

### E15 — Cross-category stress

| Field | Value |
|---|---|
| **ID** | E15 |
| **Status** | **PLANNED** |
| **Method** | Construct 10 synthetic patches spanning categories not in E5 (e.g., refactoring across 3 modules; class hierarchy change; global variable init change) |
| **Pass** | 10/10 zero misses |
| **Fail** | Document category; extend Tier 4; must re-pass E4 and E5 |

---

## K. STAGE I — DETERMINISM

### E16 — Output reproducibility

| Field | Value |
|---|---|
| **ID** | E16 |
| **Status** | **PLANNED** |
| **Method** | Run H2 5 times on same input; compare JSON lines byte-for-byte |
| **Pass** | All 5 runs identical |
| **Fail** | Set iteration order, dict iteration, or float formatting is nondeterministic → fix with sorted lists |

**Critical because:** the scorer takes the **middle of 3 runs** [PROTOCOL]. If runs vary, the middle is meaningless. Our LPT tie-break already sorts by `(duration desc, test_id asc)` [P08 §F] — this experiment verifies that.

---

## L. STAGE J — ADVERSARIAL FAILURE INJECTION

### E17 — Failure catalogue

| Field | Value |
|---|---|
| **ID** | E17 |
| **Status** | **PLANNED** |
| **Method** | Enumerate and test 18 failure injection cases |

| # | Case | Expected behaviour | Gate |
|---|---|---|---|
| 1 | Malformed patch | Tier 4 fallback for that commit | Batch continues |
| 2 | Empty patch | `"workers": []` | Valid JSON |
| 3 | Rename across modules | Tier 2 or 3 | Zero miss |
| 4 | Deleted function | Tier 2 | Zero miss |
| 5 | Shared variable modified | Tier 2 | Zero miss |
| 6 | Import changed | Tier 2 | Zero miss |
| 7 | Cyclic imports | Tier 2 BFS completes (visited set) | No hang |
| 8 | Unknown symbol | Tier 3 | Zero miss |
| 9 | Missing coverage entry | Tier 2 fallthrough | Zero miss |
| 10 | Dynamic attribute | Tier 2 or 4 | Zero miss |
| 11 | Very long test (>100s) | LPT handles | Makespan correct |
| 12 | All tests selected | k=8 used if optimal | Cost computed |
| 13 | No tests selected | `"workers": []` | Cost 0 |
| 14 | 9-worker attempt in output | M10 rejects, fallback k=8 | Valid JSON |
| 15 | Serializer failure | entrypoint catch → full-suite | Valid JSON |
| 16 | Missing artifact | M1 raises → full-suite | Batch continues |
| 17 | Memory pressure | Python GC handles (4 GB ceiling) | No OOM |
| 18 | Timeout approaching | Monitor; 180 s hard limit | Complete in time |

---

## M. STAGE K — ACCEPTANCE GATES

### Seven formal gates

| Gate | Test | Pass criterion | Blocker for |
|---|---|---|---|
| **G1 Environment** | E12 | Docker builds; user `nobody`; 20 MB; 2 CPU / 4 GB / 180 s | All else |
| **G2 Contract** | E2, E3 | All 15 invalid rejected; all valid accepted; batch never crashes | E4 |
| **G3 Fixtures** | E2 | 30 sample commits produce valid lines | E4 |
| **G4 Safety (samples)** | E4 | **Zero misses on 30 samples** | E5, submission |
| **G5 Safety (adversarial)** | E5 | **Zero misses on 6 categories** | Submission |
| **G6 Performance** | E11, E13 | CPU < 5% of makespan; runtime < 180 s | Submission |
| **G7 Generalization** | E14, E15 | Held-out miss = 0; 10 stress patches pass | Submission |

**Submission rule:** all 7 gates PASS. Any FAIL → do not submit. Any INCONCLUSIVE → treat as FAIL.

---

## N. EXPERIMENT PRIORITISATION

| Priority | Experiments | Rationale |
|---|---|---|
| **P0 (blocking)** | E1, E1b, E2, E3, E4, E5, E12, E13 | Baseline, contract, safety, build, size — no submission without these |
| **P1 (high value)** | E7, E10, E11, E14, E16 | Architecture choice, scheduling, CPU, generalization, determinism |
| **P2 (optimization)** | E6, E8, E9 | Fallback tuning, NameRTS diagnostic, ablation |
| **P3 (optional)** | E15, E17.x extended | Stress beyond minimum |

**Rule:** P2 and P3 cannot delay P0. If E4 or E5 is red, stop and fix; do not run P2 experiments to "gather more data."

---

## O. DECISION RULES

### Rule 1 — Safety precedes cost
If E4 or E5 fails, ignore all cost numbers. The architecture is not competitive regardless of how fast it is.

### Rule 2 — Complexity pays for itself
H2 ships only if E7 shows H2 total_cost < 0.80 × Backup A+E+F total_cost, **with both at zero misses**. Otherwise ship Backup.

### Rule 3 — No submission without E16
If output is nondeterministic across 5 runs, the middle-of-3 scoring gives us a random result. Non-negotiable.

### Rule 4 — Build budget is sacred
If E12 (build) > 600 s, switch to Backup A+E+F the same day. Do not spend 3 days optimizing a build that will never complete.

### Rule 5 — Adversarial gates are blind
E5 misses are non-negotiable, regardless of how many sample commits we already pass. One unseen change kind we don't handle = one lost final.

---

## P. PHASE 2 VALIDATION RUNBOOK (execution order)

| Day | Experiments | Gate passed if |
|---|---|---|
| **Day 1** | E1 (baseline), E1b (scorer read), E12 (build) | G1: baseline reproduces; build < 600 s |
| **Day 2** | E2, E3 (contract); E13 (size) | G2: contract clean; artifacts < 16 MB |
| **Day 3** | E4 (zero misses on samples) | G4: miss = 0 |
| **Day 4** | E5 (adversarial suite) | G5: miss = 0 on 6 categories |
| **Day 5** | E7 (architecture comparison), E10 (scheduling) | H2 chosen vs. Backup |
| **Day 6** | E11 (runtime profile), E16 (determinism) | G6: CPU < 5%; runs identical |
| **Day 7** | E14, E15 (generalization) | G7: held-out pass |
| **Day 8** | E6, E8, E9 (optimization, if time) | — |
| **Day 9** | Final E4 + E5 re-confirm on frozen commit | All gates green |
| **Day 10** | Submit early | — |

**If any day fails, extend. Do not skip ahead.** A missed gate today is a lost submission tomorrow.

---

## Q. BUILD SCRIPT — P09 ADDITIONS

Save as `build_p09.py`, run `python3 build_p09.py`. Adds `15_RWX_EXPERIMENTAL_VALIDATION/`; overwrites shared files; preserves P01–P08.

```python
import os, json, zipfile

files = {
"15_RWX_EXPERIMENTAL_VALIDATION/00_EXECUTIVE_SUMMARY.md": """# P09 EXECUTIVE SUMMARY
All experiments PLANNED. None executed. No fake results.
6 hard gates: G1 baseline, G2 contract, G3 fixtures, G4 zero-miss samples, G5 zero-miss adversarial, G6 runtime, G7 generalization.
Submission rule: all gates PASS. Any INCONCLUSIVE = FAIL.
Non-negotiable: E4 (miss=0 on 30 samples) and E5 (miss=0 on 6 adversarial categories).
Build budget is sacred: E12 > 600s -> switch to Backup A+E+F same day.
Complexity pays for itself: H2 ships only if E7 shows H2 cost < 0.80 * Backup cost with both miss=0.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/01_BASELINE_REPRODUCTION_PLAN.md": """# BASELINE REPRODUCTION
E1: Reproduce 1614.1s +/- 1% on starter. Pass: total in [1598, 1630], miss=0.
E1b: Read score.py. Answer: (a) build-time CPU charged? (b) skipped test handling? (c) stdout size enforcement order?
E1 is the first real Phase 2 experiment; everything depends on it.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/02_INPUT_OUTPUT_TEST_PLAN.md": """# INPUT/OUTPUT CONTRACT TEST PLAN
E2: 15 invalid + 10 valid JSON lines through M10. Coverage: missing workers, wrong key, dup commit, 3.5 test ID, unknown test, 9 workers, empty worker not dropped, BOM, non-UTF8, >2MB, NaN, trailing garbage, missing newline, dup test, true as ID.
E3: 6 malformed patch classes -> Tier 4 fallback; batch continues.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/03_SELECTION_CORRECTNESS_PLAN.md": """# SELECTION CORRECTNESS (SAFETY GATE)
E4: H2 zero misses on 30 sample commits. This is THE gate. miss=0 or do not submit.
E5: 6 adversarial categories. E5.1 comment-only, E5.2 import-only, E5.3 fixture, E5.4 multi-file, E5.5 uncovered symbol, E5.6 parse failure. All must be zero misses.
E6: fallback trigger rate <30% or precision gain evaporates.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/04_SAFETY_VALIDATION.md": """# SAFETY VALIDATION
E4 and E5 are the safety gates. One miss = no submission.
E7 architecture comparison: constant input, constant scorer, constant hardware, 3 repetitions middle.
H2 ships only if cost < 0.80 * Backup A+E+F with both miss=0.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/05_ARCHITECTURE_COMPARISON_MATRIX.csv": """experiment_id,architecture,dataset,scorer,hardware,repetitions,pass_condition
E7a,Conservative file-level,30 samples,local scorer,amd64 2cpu4g,3,middle reported
E7b,A+E+F,30 samples,local scorer,amd64 2cpu4g,3,middle reported
E7c,H2,30 samples,local scorer,amd64 2cpu4g,3,middle reported
E7d,H1 (NameRTS+coverage),30 samples,local scorer,amd64 2cpu4g,3,middle reported
E7e,C AST-only,30 samples,local scorer,amd64 2cpu4g,3,middle reported
decision,H2 ships only if,E7c_cost < 0.80*E7b_cost AND E7c_miss==E7b_miss==0,,,,
""",
"15_RWX_EXPERIMENTAL_VALIDATION/06_ABLATION_EXPERIMENTS.md": """# ABLATION
E9.1 remove coverage (graph only): expect +15-30% cost
E9.2 remove AST graph (coverage only): miss risk up
E9.3 remove import graph: miss risk on cross-module changes
E9.4 remove fixture map: miss risk on fixture changes
E9.5 remove Tier 3: miss risk on uncovered symbols
E9.6 remove Tier 4: miss risk on parse failures
E9.7 fixed k=8 (no LPT k-enum): +5-15% worker overhead
E9.8 fixed k=1: makespan blowup
Rule: component with no cost reduction and no miss reduction = remove
""",
"15_RWX_EXPERIMENTAL_VALIDATION/07_WORKER_SCHEDULING_BENCHMARKS.md": """# WORKER SCHEDULING
E10: compare k=1, k=2, k=4, k=8, greedy, LPT-enumerated k
Constant: same selected test set, same durations
Pass: LPT k-enum total <= min(all fixed-k totals)
Expected: LPT-enum dominates by construction; experiment verifies implementation
""",
"15_RWX_EXPERIMENTAL_VALIDATION/08_CPU_MEMORY_AND_RUNTIME_PROFILING.md": """# RESOURCE PROFILING
E11 runtime: docker run --cpus=2 --memory=4g in amd64, /usr/bin/time -v
  measured: peak RSS, user CPU, system CPU, wall-clock, startup, per-phase
  threshold: total CPU < 5% of makespan
E12 build: time docker buildx build --platform linux/amd64
  threshold: wall <= 600s, RAM <= 8GB
E13 size: du -sh graph_artifacts/*.json
  threshold: total <= 16MB; repo <= 20MB
""",
"15_RWX_EXPERIMENTAL_VALIDATION/09_GENERALIZATION_TEST_PLAN.md": """# GENERALIZATION
E14: leave-one-category-out (24 train, 6 holdout). Pass: holdout miss=0.
E15: 10 cross-category stress patches (refactor across modules, class hierarchy, global var). Pass: 10/10 zero miss.
No prohibited patch->test lookup tables. No overfit to 30 samples.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/10_DETERMINISM_AND_REPRODUCIBILITY.md": """# DETERMINISM
E16: run H2 5 times on same input; JSON lines byte-identical.
Critical: scorer uses middle of 3; if runs vary, middle is meaningless.
Fix if fail: sorted iteration, integer-only float output, no set ordering in serialization.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/11_ADVERSARIAL_TEST_CATALOGUE.md": """# ADVERSARIAL CATALOGUE (18 cases)
1 malformed patch -> Tier 4
2 empty patch -> "workers": []
3 rename cross-module -> Tier 2/3
4 deleted function -> Tier 2
5 shared var modified -> Tier 2
6 import changed -> Tier 2
7 cyclic imports -> BFS visited-set no hang
8 unknown symbol -> Tier 3
9 missing coverage -> Tier 2 fallthrough
10 dynamic attribute -> Tier 2/4
11 long test (>100s) -> LPT handles
12 all selected -> k=8 if optimal
13 none selected -> cost 0
14 9-worker attempt -> M10 rejects -> fallback
15 serializer failure -> catch -> full-suite
16 missing artifact -> M1 raises -> full-suite
17 memory pressure -> Python handles 4GB
18 timeout approaching -> complete in 180s
""",
"15_RWX_EXPERIMENTAL_VALIDATION/12_ACCEPTANCE_GATES.md": """# ACCEPTANCE GATES
G1 Environment: build OK, user nobody, 20MB, 2cpu4g180s (E12)
G2 Contract: 15 invalid rejected, valid accepted, batch never crashes (E2, E3)
G3 Fixtures: 30 sample commits produce valid lines (E2)
G4 SAFETY: zero misses on 30 samples (E4) -- GATE
G5 SAFETY: zero misses on 6 categories (E5) -- GATE
G6 Performance: CPU<5% makespan, runtime<180s (E11, E13)
G7 Generalization: holdout miss=0, 10 stress patches pass (E14, E15)
SUBMISSION RULE: all 7 PASS. Any FAIL -> no submit. Any INCONCLUSIVE = FAIL.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/13_EXPERIMENT_PRIORITY_QUEUE.md": """# EXPERIMENT PRIORITY
P0 (blocking): E1, E1b, E2, E3, E4, E5, E12, E13
P1 (high value): E7, E10, E11, E14, E16
P2 (optimization): E6, E8, E9
P3 (optional): E15, E17.x extended
Rule: P2/P3 never delay P0. E4/E5 red -> fix, do not gather more data.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/14_BENCHMARK_LEDGER_SCHEMA.csv": """experiment_id,commit_hash,architecture_version,source_revision,dataset,config_name,worker_count,selected_test_count,missed_test_count,false_positive_count,simulated_test_seconds,worker_overhead_seconds,cpu_seconds,wall_clock_seconds,peak_memory_mb,official_score,validation_status,result_timestamp,reproduction_command,notes
status_values: PLANNED,RUNNING,PASS,FAIL,INCONCLUSIVE,ENV_ERROR
""",
"15_RWX_EXPERIMENTAL_VALIDATION/15_EXPERIMENTAL_DECISION_RULES.md": """# DECISION RULES
1 Safety before cost: E4/E5 fail -> ignore cost numbers.
2 Complexity pays: H2 ships only if E7 H2 cost < 0.80*Backup cost, both miss=0.
3 No submission without E16: nondeterministic output -> middle-of-3 meaningless.
4 Build budget sacred: E12 >600s -> Backup A+E+F same day.
5 Adversarial blind spot: E5 miss is non-negotiable regardless of sample pass count.
""",
"15_RWX_EXPERIMENTAL_VALIDATION/16_PHASE2_VALIDATION_RUNBOOK.md": """# PHASE 2 VALIDATION RUNBOOK
Day 1: E1, E1b, E12 -> G1
Day 2: E2, E3, E13 -> G2
Day 3: E4 -> G4
Day 4: E5 -> G5
Day 5: E7, E10 -> architecture choice
Day 6: E11, E16 -> G6
Day 7: E14, E15 -> G7
Day 8: E6, E8, E9 (optimization if time)
Day 9: final E4+E5 re-confirm on frozen commit
Day 10: submit early
Any day fails -> extend. Do not skip gates.
""",
"05_DECISION_LEDGER/DECISIONS.md": """# DECISIONS
D01 Research Lead.
D02 Track locked RWX.
D03 P03 fabrication corrected.
D04 Zero-miss criterion.
D05 Coverage + fallback amd64 validated.
D06 7 skills activated.
D07 Selector = coverage + graph + fallback + LPT.
D08 Primary harness = Claude Code.
D09 Primary arch = H2. Backup = A+E+F.
D10 P08 modules M1-M10.
D11 Fallback never-remove.
D12 LPT per-commit k.
D13 Backup on build >600s.
D14 (P09) All experiments PLANNED until executed. No fabricated results.
D15 (P09) Submission requires G1-G7 all PASS. Any INCONCLUSIVE = FAIL.
D16 (P09) H2 ships only if E7 shows H2 cost < 0.80*Backup cost with both miss=0.
""",
"06_RISK_REGISTER/RISKS.md": """# RISKS (P08 + P09)
R1-R19 (unchanged from P08)
R20 (P09) Cannot execute experiments in Phase 1 chat. All results deferred to Phase 2.
R21 (P09) Scorer semantics for CPU/build-time may differ from [PROTOCOL] summary.
R22 (P09) Sample answer set format unknown until starter kit unpacked.
R23 (P09) amd64 coverage build may fail; only known once E1/E12 run.
""",
"07_PROTOCOL_LOG/EXECUTION_HISTORY.md": """# LOG
P01-P08 COMPLETE 2026-11-21
P09 COMPLETE 2026-11-21 (all experiments PLANNED; no results fabricated)
Next: P10 (red-team) or P11 (final handoff)
""",
}

manifest = {"agent_id": "A1", "protocols": ["P01","P02","P03 (withdrawn)","P04","P05","P06","P07","P08","P09"], "zip_created": True, "files": list(files.keys()) + ["MANIFEST.json"], "note": "All P09 experiments have status PLANNED. Zero experiments executed."}
files["MANIFEST.json"] = json.dumps(manifest, indent=2)

root = "PHASE1_AGENT_A1"
for path, content in files.items():
    full = os.path.join(root, path)
    parent = os.path.dirname(full)
    if parent: os.makedirs(parent, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(content)

zipname = "AGENT_A1_PHASE1_P09.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            z.write(fp, os.path.relpath(fp, "."))
print("Created " + zipname)
```

---

## R. COMPLETION REPORT

| # | Acceptance criterion (§20) | Status |
|---|---|---|
| 1 | Baseline reproduction is specified | **PASS** — E1, E1b |
| 2 | Official scoring represented accurately | **PASS** — E1b explicitly verifies [PROTOCOL] math against `score.py` |
| 3 | Input/output correctness covered | **PASS** — E2, E3 |
| 4 | Test-selection safety covered | **PASS** — E4, E5, E6 |
| 5 | Worker scheduling evaluated independently | **PASS** — E10 |
| 6 | CPU and memory profiling planned | **PASS** — E11, E12, E13 |
| 7 | Architectures can be compared fairly | **PASS** — E7 with constant controls |
| 8 | Ablation studies defined | **PASS** — E9.1–E9.8 |
| 9 | Generalization testing defined | **PASS** — E14, E15 |
| 10 | Adversarial cases documented | **PASS** — E17 (18 cases) |
| 11 | Final acceptance gates measurable | **PASS** — G1–G7 |
| 12 | Methodology executable in Phase 2 | **PASS** — §P runbook, day-by-day |

**Limitations (unchanged + new):**
- **Zero experiments executed.** Every result cell is empty by design. This is a plan, not a report.
- The 30-sample answer set and `score.py` were **never inspected** in this chat. E1 and E1b are hypotheses about what we will find.
- The 1,614.1 s baseline is [PROTOCOL]. It may not reproduce.
- The build budget (600 s) and runtime (180 s) are [PROTOCOL]. The real values will come from the starter kit.
- No physical ZIP exists in this chat. Use the build script.

**Status: P09 COMPLETE. AWAITING P10 (Adversarial Council & Red-Team) OR P11 (Final Handoff) OR CENTRAL ORCHESTRATOR INSTRUCTION.**