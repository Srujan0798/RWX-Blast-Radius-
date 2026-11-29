# 16 — Phase 2 Validation Runbook
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**What this runbook is:**
- An executable order of work for Phase 2.
- The commands name files that the K tasks create (`eval/…`). **None of them exists yet.** Every step's output is a ledger row (14).
- Times are anchored to the freeze at **2026-11-22T10:00Z** and the emergency cut-off at **06:00Z** (P08 19). Durations are estimates (HYPOTHESIS).

## 0. Preconditions (before any step)
| Check | How | Who |
| --- | --- | --- |
| UE-16 lifted: Phase 2 may run the kit (`make sample`, `score.py`) | an explicit orchestrator / A1 statement recorded in DECISIONS | A1 |
| kit copy pinned | `sha256sum kit/*` = the S-186 / S-196 / S-197 hashes | A7 |
| MacBook: Docker Desktop with amd64 emulation; ≥ 20 GB free disk | `docker run --rm --platform linux/amd64 python:3.13-slim@sha256:e48f59cd… python -V` | A1 |
| native x86 runner available (GitHub Actions `ubuntu-latest` x64, or any x86 Linux box) | a hello-world workflow that runs `docker run` with the Makefile flags | A7 (R-67) |

## 1. Day plan
| Window (UTC) | Step | Commands (sketch) | Output → ledger | Gate |
| --- | --- | --- | --- | --- |
| T0 → T0+1 h | **V1 baseline**: A-1..A-3. Unpack the kit in an empty folder; `make sample`; re-score the same `output.jsonl` with ref_scorer | `make -C kit sample > runs/a1.txt`; `python eval/ref_score.py kit/sample kit/sample/answers.json kit/output.jsonl` | the starter's S30 simulated = 1,210.470 s (E-P9-1 prediction), misses 0; ref_scorer = score.py | AG3.3 |
| T0+1 → +2 h | **V2 scorer conformance**: run both scorers on `evidence/scorer_corpus/*.out` (41 cases); fix ref_scorer for the 4,301-digit case | `python eval/conformance.py --corpus 15_…/evidence/scorer_corpus` | 0 verdict differences | AG2.6 |
| parallel with K04–K14 | **V3 I/O suites** B1–B4 as unit tests | `python -m pytest eval/tests/io -q` (dev only, not shipped) | 100% pass | AG2 |
| after K15/K16 | **V4 labelling throughput (LB-01)** | `python eval/label.py --n 5 --procs 4 --env mac-arm64-emul` | s per mutant per ENV → decide n for SYN-held (13) | — |
| after K15/K16 | **V5 corpus build**: SYN-dev (seed A), SYN-held (seed B, different operator weights), AD fixtures | `python eval/gen_syn.py --seed A --n 150 --split dev`; `… --seed B --split held`; `eval/adversarial/` | corpus manifests + `CORPUS_SHA` | — |
| after K18 | **V6 end-to-end on S30**: build, run under `RUN_FLAGS`, score | `make -f eval/Makefile sample TAG=…` | valid, 0 misses, S30 total between the oracle and run-all | AG1, AG3 |
| after K18 | **V7 determinism**: DT-01..DT-05 | `eval/determinism.sh TAG 5` | 1 distinct hash | AG3.4 |
| after V6 | **V8 safety**: X-06, X-13, then X-02 / GN-01 on SYN-dev, fix, then **once** on SYN-held; AD fallback cases | `python eval/run_corpus.py --tag … --corpus syn-held-v1 --once` | M per stratum; regression tests for every miss | AG4 |
| after V8 | **V9 x86 profiling**: PH-01/02/03/05/07 on the native runner | CI workflow `profile.yml` → artefact JSON | CPU median, RSS, wall | AG5.1–5.3 |
| after V8 | **V10 comparison**: 05 matrix rows on the same snapshot; X-16 with a CI | `python eval/compare.py --rows CTRL-0,CTRL-1,F,G1 --corpus syn-held-v1` | Δtotal with a CI | AG5.4 |
| if time | **V11 ablations** AB-01..AB-06, then the rest | `python eval/ablate.py --ab AB-01 …` | D-70 verdicts | AG5.5 |
| ≤ 2026-11-22T06:00Z | **checkpoint**: AG1–AG4 for CPX-P? If not → CPX-B (ER switching) | — | decision row | — |
| 06:00Z → 09:00Z | **V12 generalization + compliance**: GN-03/04/05, X-14, D-34 boundary; LICENSE / README attribution | `python eval/x14_scan.py product maps`; `eval/boundary.sh` | 0 findings | AG6, AG7 |
| 09:00Z → 10:00Z | **V13 final**: tag; rebuild from a fresh clone on x86; S30 one more time; push the public repo; enter the commit on the track page (user action) | `git tag final-…`; fresh clone; `make sample` | AG7 rows for exactly that hash | AG7 |

## 2. Commands that must exist (K17 harness), in this order
1. `eval/ref_score.py`: a wrapper around `08_…/tools/ref_scorer.py`, with the 4,301-digit fix.
2. `eval/conformance.py`: diffs ref_scorer and `score.py` on a directory of outputs.
3. `eval/run_image.sh TAG CORPUS_DIR`: `docker run` with the exact Makefile `RUN_FLAGS`, with the volumes pointed at the corpus. It captures stdout, stderr, `cpu.stat` and wall.
4. `eval/run_corpus.py`: per-commit metrics (03 §2) and the ledger rows.
5. `eval/canon.py`: canonical output form (10 §5).
6. `eval/determinism.sh`, `eval/profile.sh`, `eval/compare.py`, `eval/ablate.py`, `eval/x14_scan.py`.
7. `eval/gen_syn.py` and `eval/label.py` (K15/K16): mutants and full-suite labels inside **our** image with `requirements.lock`, `SKIP_INTEGRATION=0` and sqlglot on `PYTHONPATH`. This matches how the README says the organisers labelled.

All of `eval/` is development infrastructure. **It never ships** (D-19, D-34).

## 3. Where each step runs
| Step | MacBook (amd64 emulated) | Native x86 runner |
| --- | --- | --- |
| V1–V8, V11, V12 | yes (correctness, hashes, misses, simulated) | optional |
| V9 (CPU, wall, RSS) | **no** (ER-3) | **yes** |
| V10 | simulated part yes; CPU part only from V9 | yes |
| V13 | yes, plus an x86 rebuild | yes |

Everything except V9 runs locally on the MacBook. V9 needs any native x86-64 Linux host. That satisfies "the entire methodology can be executed locally in Phase 2" for everything but authoritative CPU timing, and the limit is stated rather than hidden.

## 4. Stop rules
- Any reject from score.py → stop and fix it (AG2) before anything else.
- Any miss → ER-9.
- Running behind at 06:00Z → the P08 19 emergency path (CPX-B, then the floor).
- No P2/P3 step starts before AG1–AG4 pass for the shipping candidate (13).
