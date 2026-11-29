# 10 — Determinism and Reproducibility (Stage J)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Why it matters:**
- The board takes "the middle of 3 runs" (SCORING.md).
- A selector whose output varies between runs can miss on one run and not on another. It also makes every A/B comparison noisy.
- **Required property:** for the same image and the same `/data`, stdout is byte-identical on every run.

## 1. Verified facts this design relies on
| Fact | Evidence | Class |
| --- | --- | --- |
| `-I` ignores `PYTHON*` variables, including `PYTHONHASHSEED` | [Python cmdline docs](https://docs.python.org/3.13/using/cmdline.html) (S-190); **E-P9-4**: with `PYTHONHASHSEED=0` + `-I`, `hash('abc')` gave 5 distinct values in 5 runs and `sys.flags.hash_randomization = 1`; without `-I`, 1 value | VERIFIED (sandbox Python 3.14.8; the image is 3.13 → re-run as DT-02) |
| **set/dict iteration order over `str` keys differs between runs under `-I`** | E-P9-4: 5 distinct orders of a 50-element str set in 5 runs | VERIFIED (sandbox) |
| int hashing is not randomized: set order of ints was identical in 5 runs | E-P9-4 | VERIFIED (sandbox). **We still do not rely on it.** |
| the image's Python, SQLite and wheels are fixed by the kit digest `python:3.13-slim@sha256:e48f59cd…` | kit Dockerfile | VERIFIED (read as data) |
| official durations come from `tests.json`; the scorer is deterministic for a given stdout | SCORING.md; E-P9-2 | VERIFIED |

## 2. Determinism rules in the product (P08 D-13 "sorted iteration", with the ordering details fixed here; P09 D-71)
1. Every collection that affects output is **sorted** before use. Test numbers are sorted ascending inside a worker; workers are ordered by (−load, first number); commits are in sorted id order.
2. No iteration over a `set` or a `dict` keyed by `str` decides the output order or a tie-break. Ties in LPT break on the test number.
3. **No wall-clock or CPU timing influences selection.** The single exception is the UE-09 safety valve (120 s → RUN_ALL for the remaining commits). DT-05 tests it separately, and it should never fire on a normal batch.
4. No randomness: no `random`, `uuid` or time-seeded code in `product/`. X-14 scans for it.
5. Maps are serialized with sorted keys and a fixed format. Their sha256 is recorded in `maps/MANIFEST.json`.
6. Decoding uses no locale-dependent behaviour: explicit `encoding='utf-8'`, and `errors=` is stated.

## 3. Experiments (PLANNED unless marked)
| ID | Hypothesis | Procedure | Metric | Acceptance | Failure → action |
| --- | --- | --- | --- | --- | --- |
| DT-01 (= X-15 part) | stdout is byte-identical across runs | the same image on S30, SYN-dev 60 and the 90-commit stress batch; 5 runs each under the Makefile flags | sha256 of stdout | 1 distinct hash per input | locate it with a per-commit diff; find the unsorted iteration |
| DT-02 | E-P9-4 holds on the image's Python 3.13 | run `tools/e_p9_4_hashseed_isolation.py` inside the image | the same three counts | str orders vary; int orders do not | if str orders do not vary, the design is unchanged (sorting is still required) |
| DT-03 | output is independent of hash seed even **without** `-I` | run `python -B main.py` with `PYTHONHASHSEED` = 0, 1, 2, 3, random | stdout hash | 1 distinct | there is a hidden str-set dependence → fix |
| DT-04 | output is independent of the `/data/commits` directory listing order | the harness feeds patches in reverse order via a copy with different inode creation order | stdout hash after sorting lines | identical | sort the listing (it should already be sorted) |
| DT-05 | the safety valve does not fire on normal batches | 90-commit batch, 5 runs; record the valve trigger flag on stderr | count | 0 | raise the valve threshold or speed up |
| DT-06 | builds are reproducible in content | `docker build --no-cache` twice on different days | sha256 of every map file + `maps/MANIFEST.json` | identical maps; the image digest may differ (layer timestamps) | find the nondeterministic build step (coverage order, dict order, timestamps in maps) |
| DT-07 | coverage maps are stable across suite runs | build the maps twice | the per-test line set diff | only the tests on the flaky / order-dependent list differ (X-07/X-11) | add the differing tests to `flags`; union the maps |
| DT-08 | CPU noise floor | 20 runs (PH-07) | CPU stdev | recorded | used as ε |
| E-P9-4 | `-I` ignores the seed; str-set order varies | sandbox, 5 runs × 3 configs | distinct counts | — | **COMPLETED** (sandbox) |

## 4. Reproducibility of experiments
Every ledger row (14) carries:
- `SOURCE_REVISION` (git commit of our repo);
- `IMAGE_DIGEST`;
- `CORPUS_SHA` (sha256 over the sorted (name, sha256) list of patch files + `tests.json` sha);
- `ENV` tag (08 §2);
- `RUN_INDEX`;
- the exact `REPRODUCTION_COMMAND`.

**Further controls:**
- Pinned inputs: the kit base image digest; `requirements.lock` for any in-image pytest labelling; sqlglot at eb11aec, hash-verified after clone (UE-08).
- Random generators in the harness (K15 mutants, E-P9-3 families) take an explicit seed, which is recorded in the corpus manifest.
- A result is **reproducible** when someone else can re-run it from the ledger row alone and obtain the same output hash. Timing results must fall within the recorded noise band on the same `ENV`.
- A result that cannot be re-run, because the input is lost or the environment is not recorded, is downgraded to `VALIDATION_STATUS = UNREPRODUCIBLE` and may not support a decision (15).

## 5. Do output differences change the official score?
The scorer ignores some differences by rule: "Lines may come in any order. Tests may come in any order inside a worker. Empty workers are dropped" (SCORING.md). Differences of that kind are score-neutral. Others are not: a different test set changes the misses and the cost, and a different partition changes the busiest worker.

**DT-09 (PLANNED):**
- When two runs differ in raw bytes, compare their **canonical forms**: lines sorted by commit; each worker sorted; empty workers dropped; workers sorted.
- If the canonical forms are equal, the difference is **score-neutral**. It is still an AG2 defect, because our target is byte identity.
- If they differ, compute the per-commit cost difference with ref_scorer on the same tests.json. That is a **score-affecting** nondeterminism and blocks AG3.
- Tool: `eval/canon.py` (K17), with ref_scorer for the costs.
