# 01 — Baseline Reproduction Plan (Stage A)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:**
- **Specification:** complete.
- **Phase 1 probes E-P9-1 and E-P9-2:** COMPLETED. They use our own code on the sample data, read as data.
- **Stage A runs against the kit's `score.py` and a built image:** PLANNED for Phase 2. The kit archive was **not** executed (P02 boundary).

## 1. What the baseline is (VERIFIED from official text and code read as data)
| Question | Answer | Source |
| --- | --- | --- |
| How is it generated? | `selector.py` reads `/data/tests.json`. It sorts tests by `seconds` descending and assigns each to the worker with the smallest float load (first index on ties) over **3 workers**. It prints the **same** worker lists for every commit, in sorted patch-file order, then logs `selected N tests on every commit` to stderr. | kit `selector.py` (S-188) |
| Exact input | `/data/commits/<id>.patch` (one unified diff each) + `/data/tests.json` `{tests:[{number,id,file,seconds}], skipped:[…]}`, mounted read-only | SCORING.md (S-003/S-173), Makefile (S-189) |
| Exact output | one line per commit, `{"commit": "<id>", "workers": [[…],[…],[…]]}`. `json.dumps` default separators give 8,648 B per line on the sample. | E-P9-1 |
| Which tests? | all 1,620 numbered tests; the 1 `skipped` entry has no number | E-P9-1 |
| Worker assignment | LPT over 3 workers. Loads come out 34,349 / 34,349 / 34,349 ms. | E-P9-1 |
| CPU | the board adds the user + system CPU of every container process, start to exit, in µs. `make sample` does **not** measure it. | SCORING.md |
| Misses | a commit is a miss if any `failing` number is in no worker; +300,000 ms each; the commit's own cost still counts | SCORING.md, score.py |
| Aggregate | simulated = Σ commit costs + 300 s × misses; total = simulated + CPU. The image runs 3×, all 3 must be valid, and the score is the middle total rounded with `floor((µs + 50000)/100000)/10`. | SCORING.md |
| Repeated scoring | 3 runs → median. CPU varies between runs; simulated time does not if the output is deterministic. | SCORING.md |

## 2. Reproduced numbers (E-P9-1, VERIFIED with our code; not the official runner)
| Quantity | Value |
| --- | --- |
| starter per-commit cost | **40,349 ms** = 34,349 max load + 3 × 2,000 |
| integer-ms balancing instead of float | 40,349 ms (no difference) |
| 30 sample commits, starter | **1,210.470 s simulated, 0 misses** |
| run-all with the optimal k (k = 4) | 36,817 ms per commit (agrees with E-P8-3) |
| oracle (exact failing set, k-sweep) | 94.351 s for 30 commits (3,145 ms per commit); 12/30 commits have no failing test |
| official practice baseline 1,614.1 s ÷ 40,349 ms | 40.003 → consistent with a **40-commit practice batch** (P02 IR-004). 40 × 40.349 = 1,613.960 s, so the implied starter CPU on the server is 0.09–0.19 s. **HYPOTHESIS**, because the batch size and tests.json identity are inferred. |

**Correction to the P09 brief:** "1,614.1" is the practice-board baseline (≈ 40 hidden commits). It is **not** reproducible on the 30 samples, where the starter gives 1,210.47 s plus CPU. Stage A therefore verifies the **per-commit** cost (40,349 ms) and the scoring arithmetic, not the 1,614.1 total.

## 3. Phase 2 reproduction procedure (PLANNED)
| Step | Action | Pass criterion |
| --- | --- | --- |
| A-1 | Unpack the kit into an empty dir (dev repo `vendor_kit/`, read-only); record the sha256 of every file. Compare with S-186…S-189. | hashes equal, or a documented diff |
| A-2 | **Requires A1 to lift the P02 boundary (UE-16).** On a linux/amd64 host, `make sample` with the unmodified starter → `output.jsonl` | `Simulated: 1210.470 s`, `Misses: 0` |
| A-3 | `python3 score.py sample sample/answers.json output.jsonl` vs `eval/ref_scorer.py` on the same file | identical simulated ms and miss list |
| A-4 | Differential conformance: run the E-P9-2 corpus (41 cases) and ≥ 10,000 random mutations of valid outputs through **both** scorers (`score.py --batch` vs ref_scorer) | 0 verdict differences except the documented huge-integer case, which is fixed in ref_scorer before G1 |
| A-5 | CPU measurement harness: `docker run` under the Makefile flags, wrapped with `/usr/bin/time -v` **and** cgroup `cpu.stat` (`usage_usec`) of the container. Five runs. | starter CPU recorded; spread across runs recorded |
| A-6 | Repeat A-2 three times; compute the total and median as the board does | total within [simulated, simulated + 1 s] |
| A-7 | Record wall, CPU (user/sys), peak RSS and simulated as **separate columns** in the ledger (14) | all four present |

## 4. Environmental differences and how they are controlled
| Factor | Effect | Control |
| --- | --- | --- |
| MacBook M4 Pro (arm64) vs grader amd64 | wheels, timings and CPU all differ; emulated amd64 inflates CPU | MacBook is used for **correctness only** (`--platform linux/amd64`). CPU numbers come only from a native x86-64 host (e.g. a GitHub-hosted runner), tagged `env=x86-native`. |
| this sandbox (Python 3.14.8) vs image (3.13-slim) | bytecode and performance differ | every Phase 1 number is tagged `env=sandbox-py3.14`. Phase 2 re-measures in the image. |
| CPU noise | run-to-run variance | ≥ 5 runs; report the median and max; never compare single runs |
| page cache / first run | the first run is slower | discard nothing; record the run index. The board's 3 runs presumably start cold, so the cold run counts. |

## 5. Trusted measurement environment, definition of done
Stage A passes when:
- A-1…A-7 pass;
- ref_scorer = score.py on all corpus cases;
- the starter reproduces 1,210.470 s / 0 misses;
- the CPU harness reports user + sys for the starter.

Only after that may any architecture result be recorded as `VALIDATION_STATUS=MEASURED` (14).
