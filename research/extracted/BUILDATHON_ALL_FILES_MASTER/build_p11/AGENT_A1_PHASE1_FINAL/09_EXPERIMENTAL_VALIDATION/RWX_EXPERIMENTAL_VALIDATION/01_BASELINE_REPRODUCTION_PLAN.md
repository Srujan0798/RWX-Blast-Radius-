# 01 — BASELINE REPRODUCTION PLAN (VALIDATION STAGE A)

PROTOCOL: P09 | STAGE: A — Official baseline reproduction | OWNER: AG-7 (harness) with AG-3 (provenance)
STATUS: PLANNED — nothing in this file has been executed.
PURPOSE: establish a trusted measurement environment BEFORE any architecture is judged.
We do not assume our local execution time matches the competition environment; we
separate wall-clock, simulated, CPU, and memory planes and prove the simulated plane
is exact.

---

## 1. What the baseline is — the ten investigation questions (P09 §4) answered from archived official evidence

Evidence: kit_SCORING.md + kit_README.md + kit_Makefile.txt + kit_Dockerfile.txt +
kit_selector.py + kit_sample_tests.json + kit_sample_answers.json (S009), SCORING.md
re-verified S047. No claim below goes beyond those files plus VERIFIED ARITHMETIC.

| # | Question | Answer (evidence class) |
| --- | --- | --- |
| 1 | How the baseline is generated | Starter selector runs EVERY test on EVERY commit, spread over 3 workers via LPT (longest test first onto the lightest worker). VERIFIED FACT (kit_selector.py source). |
| 2 | Exact input it processes | /data/tests.json ({"tests": [...]} entries {number, id, file, seconds}, numbers 0-based contiguous, seconds 3-decimals; "skipped" key names tests that cannot fail and have no number) + /data/commits/<id>.patch (unified diffs vs pin eb11aec). VERIFIED FACT. |
| 3 | Exact output it returns | One JSON line per commit: {"commit": "<id>", "workers": [[numbers...], ...]}; kit selector sorts commits by patch filename; diagnostics go to stderr. VERIFIED FACT. |
| 4 | Which tests it selects | All 1,620 numbered tests (the 1 skipped test has no number and cannot be referenced). VERIFIED FACT + ARITHMETIC. |
| 5 | How worker assignments are constructed | LPT over float seconds onto 3 workers. VERIFIED FACT. ARITHMETIC: this balances the kit suite exactly (max load 34.349 s = ideal 103.047/3 to the ms). |
| 6 | How CPU overhead is measured | Server-side only: all processes in the container, user+system, microseconds, start to exit; build not charged; `make sample` does NOT measure it; board total = simulated + CPU, median of 3 runs. VERIFIED FACT (SCORING.md lines 3, 53). |
| 7 | How missed failures are evaluated | A commit is a miss when ≥1 of its failing tests is in none of its workers; +300 s per affected commit; commit cost still counts. Failing sets come from answers.json — shipped with the SAMPLE set only; practice/final failing sets are hidden. VERIFIED FACT. |
| 8 | How the aggregate score is produced | simulated = Σ commit costs + 300 × misses; total = simulated + CPU; submission = median of 3 valid runs (all 3 must be valid — one invalid run voids the submission); rounded floor((µs+50000)/100000)/10. VERIFIED FACT. |
| 9 | How repeated scoring works | The image runs 3 times; the middle total counts; equal scores rank by earlier submission. VERIFIED FACT. |
| 10 | How environmental differences affect reproducibility | Scorer is linux/amd64; Makefile pins --platform linux/amd64 --cpus 2 --memory 4096m --memory-swap 4096m --pids-limit 256 --read-only --tmpfs /tmp:64m --cap-drop ALL --user 65534:65534 --env HOME=/tmp --network none; labeling env = python:3.13-slim@sha256:e48f59... with requirements.lock and SKIP_INTEGRATION=0. Local CPU/wall numbers are NOT transferable (R-004, S031). VERIFIED FACT. |

## 2. Baseline decomposition — VERIFIED ARITHMETIC (E-23 evidence basis, pre-computed)

Script: /home/z/my-project/scripts/p09_kit_arithmetic.py (run 2026-11-21; deterministic,
no selector evaluated). Findings:

1. Suite total = 103,047 ms exactly (sum of round(seconds*1000)); float sum identical
   to 3 decimals: 103.047 s.
2. Starter LPT-3 max load = 34,349 ms = ideal (103,047/3) with 0 ms imbalance — the
   kit suite divides perfectly across 3 workers under LPT.
3. Per-commit cost (starter, W=3) = 34,349 + 3×2,000 = 40,349 ms = 40.349 s.
4. Board baseline 1,614.1 s decomposition: 40 × 40.349 = 1,614.0 s simulated, leaving
   +0.1 s as container CPU — plausible for the trivial starter. N=30 would require
   +403.6 s CPU (implausible for a program that reads one JSON and prints 30 lines);
   N=60 exceeds the board number outright (impossible). Conclusion: practice batch
   n = 40 is arithmetic-supported (sharpens R-030/H-B1 from hypothesis to
   arithmetic-backed); final confirmation remains experimental via E-26 + E-20.
5. Full-suite worker sweep (per-commit cost incl. 2 s fees): W=1 105.047 / W=2 55.524 /
   W=3 40.349 / W=4 36.817 / W=8 44.817 s. W=8 worse than W=4 because the 28.817 s
   test is un-splittable and 8 fees exceed the balancing gain. This is the hard
   arithmetic refutation of "always 8 workers" (agrees with P05 k*=4 finding).

EXPECTED make sample result (prediction to verify, not a claim): starter replay on the
30 sample commits prints 30 lines, 0 misses, simulated = 30 × 40.349 = 1,210.47 s.

## 3. Reproduction procedure (Phase 2 execution spec)

Step-by-step, each step with an acceptance check; any failure blocks ALL further
evaluation until resolved (P0 discipline):

| Step | Action | Command (Phase 2) | Acceptance |
| --- | --- | --- | --- |
| A1 | Unpack kit into empty dir; verify file set matches S009 inventory | `sha256sum` vs 01_OFFICIAL_SOURCES/starter_kits manifest | byte-identical archive |
| A2 | Build image exactly as scorer does | `make build` (Dockerfile digest python:3.13-slim@sha256:e48f59...) | build succeeds; image digest logged |
| A3 | Run starter under scorer flags | `make sample` (RUN_FLAGS block, verbatim) | run completes; output.jsonl has 30 lines |
| A4 | Score with kit scorer | `python3 score.py sample sample/answers.json output.jsonl` | simulated = 1,210.47 s ± 0; misses = 0; format ok |
| A5 | Contract-only check | `make check` | "format ok" |
| A6 | Byte-stability ×3 | repeat A3 3×; `sha256sum output.jsonl` | 3 identical digests (feeds E-94) |
| A7 | Independent scorer reimplementation parity | run tests/evaluator/parity_battery.py (E-21) vs kit score.py on golden cases | 100% agreement incl. rejection codes |
| A8 | Decomposition audit | run p09_kit_arithmetic.py + compare A4 simulated vs 40.349×30 | identity holds to the ms |
| A9 | Baseline freeze | record all of the above in ledger rows E-21..E-26; tag baseline-certified | gates G1/G3 evidence recorded |

## 4. Local scorer reimplementation specification (evaluated by E-21/E-30)

Phase 2 builds `tools/local_scorer.py` implementing SCORING.md verbatim:

1. stdout decode UTF-8 (failure = not_utf8), split on \n, trailing empty piece ignored,
   empty stdout = zero lines, BOM NOT stripped.
2. Per-line rejection checks IN OFFICIAL ORDER with OFFICIAL codes: (1) strict JSON,
   NaN/Infinity rejected → not_json; (2) object with exactly keys {commit, workers},
   commit str, workers list → wrong_shape; (3) commit id exists in /data/commits →
   unknown_commit; (4) no earlier duplicate commit → repeated_commit; (5) workers =
   list of lists of integral numbers (3.0 counts, true/"3"/3.5 do not) → wrong_shape;
   (6) numbers exist in tests.json → unknown_test; (7) no repeated number in a line →
   repeated_test; (8) after dropping empty workers, ≤ 8 workers → too_many_workers.
   First broken rule rejects the run; message names rule + line number, never content.
3. After all lines: every commit in /data/commits covered → else missing_commit.
4. Cost: ms arithmetic, duration = round(seconds*1000); worker load = Σ durations;
   empty worker set → cost 0; else cost = max load + 2,000 × worker count.
5. Misses: commit is a miss iff ≥1 failing test number absent from all its workers;
   +300,000 ms each; commit cost still counts.
6. Aggregate: simulated = Σ costs + 300,000 × misses; total = simulated + CPU µs;
   median of 3; final display floor((µs+50000)/100000)/10.
7. Parity battery (E-21): ≥ 100 golden cases — valid outputs, every rejection code,
   boundary cases (exactly 8 workers, 9th non-empty, duplicate across workers,
   3.0 vs 3.5 vs true vs "3", BOM, trailing-newline variants, 0-test worker rows,
   unknown/missing commit) — run against kit score.py; acceptance = identical verdict
   and identical score on every case. Divergence = P0 BLOCKER.

## 5. Measurement-plane separation (P09 §4 mandate)

| Plane | Definition | Measured by | Charged by official score? |
| --- | --- | --- | --- |
| Wall-clock | real elapsed time of the whole batch locally | time.perf_counter around container run | NO (but bounded by 3/4.5-min deadline) |
| Simulated | Σ per-commit costs + miss penalties from output + tests.json | local_scorer / kit score.py | YES (the score's main term) |
| CPU | user+system µs of every process in container, start to exit | server accounting; locally approximated via cgroup/`docker stats` + /proc — APPROXIMATION, labeled as such | YES (added to simulated) |
| Memory | peak RSS of the selector process | resource.getrusage / cgroup memory.peak | NO (but 4 GB limit; breach = kill) |

Local MacBook numbers are smoke signals only (R-004/S031): all COMPARATIVE decisions
that involve CPU or wall time use x86 CI container runs (E-85); simulated seconds are
exact everywhere by construction (ms arithmetic on shipped durations).

## 6. Stage A experiment ledger (all PLANNED)

| ID | Hypothesis | Input / configuration | Procedure (condensed) | Metrics | Acceptance | Failure condition | Compliance check |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-21 | Our scorer reimplementation is behaviorally identical to kit score.py | golden case battery ≥ 100 cases + kit scorer | run both on every case; diff verdicts and scores | agreement rate | 100% identical verdict+score | any divergence → fix before ANY evaluation | battery contains no real failure labels (synthetic cases only) |
| E-22 | `make sample` on the kit selector reproduces the documented behavior | kit archive S009; Makefile flags | steps A1–A5 | simulated, misses, line count | simulated = 1,210.47 s; misses = 0; 30 lines | any mismatch → environment audit | uses ONLY shipped kit artifacts |
| E-23 | Baseline decomposition identity holds (40.349 × 30 replay; 40.349 × 40 ≈ board) | kit tests.json + board value 1,614.1 | steps A8; residual analysis | per-commit cost, residuals | identity to the ms; residual story consistent | identity fails → scoring interpretation wrong → stop | arithmetic only; no invention |
| E-24 | The four measurement planes are separable and correctly attributed | instrumented harness | instrument wall/simulated/CPU/memory; verify make-sample-does-not-measure-CPU | plane values + attribution table | planes never conflated in any ledger row | any conflated row → ledger audit | documented in 14_ schema (separate fields) |
| E-25 | Container environment parity is achievable on dev and CI | Makefile RUN_FLAGS; Apple Silicon host; x86 CI runner | build+run on both; compare behavior (not timing) | platform, digest, behavior parity | identical stdout bytes; timing compared ONLY within same platform | behavioral divergence → environment bug | no network at run; official flags verbatim |
| E-26 | The measurement environment is certified trusted | E-21..E-25 all green | freeze baseline certificate; record reference numbers for later deltas | certificate row | all Stage A rows COMPLETED with PASS | any open Stage A row → no architecture comparisons permitted | certificate references reproduction commands |

## 7. Outputs feeding later stages

- Certified baseline (40.349 s/commit × N; W-sweep anchors) → Stage E comparisons and
  Stage G scheduling baselines.
- local_scorer + parity battery → every later experiment's scoring backend.
- Measurement-plane discipline → 14_ ledger schema fields (SIMULATED_TEST_SECONDS,
  CPU_SECONDS, WALL_CLOCK_SECONDS, PEAK_MEMORY are separate, non-mergeable fields).

STATUS: Stage A PLANNED. No baseline has been reproduced yet; all expected values above
are predictions with acceptance checks, not observations.
