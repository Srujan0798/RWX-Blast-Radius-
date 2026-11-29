# 09 — REQUIREMENTS TRACEABILITY (P02 §3 facts → verification status)

Each of the official facts listed in P02 §3, with how it was verified and what
changed. "Verified by" distinguishes the organisers' own files from our own
derivation.

| # | P02 §3 fact | Verification | Status | Where |
|---|---|---|---|---|
| 1 | "Base project: sqlglot" | the pinned commit's tree, cloned and read | **CONFIRMED** | §01.2 |
| 2 | "Pinned commit: `eb11aec…`" | cloned and checked out; commit message and date read | **CONFIRMED** | §01.2 |
| 3 | "Each input is an independent unified patch" | 30 sample patches, each applying independently to the pinned base | **CONFIRMED** | §03.2 |
| 4 | "`/data/commits/<id>.patch` contains patches" | the starter's README and the sample directory | **CONFIRMED** | §03.2 |
| 5 | "`/data/tests.json` contains numbered tests, file paths, recorded durations" | 1620 entries; numbering from 0 with no gaps | **CONFIRMED** | §03.1 |
| 6 | "Every commit requires one output line" | SCORING.md rule 10 (`missing_commit`) | **CONFIRMED** | §04.2 |
| 7 | "Up to eight workers are supported" | SCORING.md rule 8 | **CONFIRMED** | §04.2 |
| 8 | "Empty workers are dropped" | SCORING.md | **CONFIRMED** | §02.2, §02.4 |
| 9 | "At most eight non-empty workers may remain" | SCORING.md rule 8 | **CONFIRMED** | §04.2 |
| 10 | "The maximum repository size is 20 MB" | track page; our tree is 5.1 MB | **CONFIRMED** | §07.1 |
| 11 | "Build: four CPUs, 8 GB RAM and ten minutes" | track page; the starter pins its base image by digest | **CONFIRMED** | §07.1 |
| 12 | "Runtime: two CPUs, 4 GB RAM and three minutes for the practice batch" | track page; the starter's Makefile uses exactly these flags | **CONFIRMED** | §07.2 |
| 13 | "Final runtime allowance: 4.5 minutes" | track page | **CONFIRMED** | §08.1 |
| 14 | "No runtime network access" | track page | **CONFIRMED** | §07.2 |
| 15 | "Runtime user: nobody" | track page; the starter's Makefile passes `--user 65534:65534` | **CONFIRMED** | §07.2 |
| 16 | "Read-only disk and 64 MB temporary filesystem" | track page | **CONFIRMED** | §07.2 |
| 17 | "Maximum 256 processes" | track page | **CONFIRMED** | §07.2 |
| 18 | "Baseline: 1,614.1 simulated seconds" | reproduced to 0.1 s — **but only with 40 commits**; the shipped 30-commit sample gives 1210.470 s | **CONFIRMED, WITH A CORRECTION** | §02.8 |
| 19 | *(not listed)* **CPU seconds are added to the score** | SCORING.md "A run's total" | **ADDED — score-sensitive** | §02.2, §07.3 |
| 20 | *(not listed)* **The final's 1-second tie band and submission-time tie-break** | track page Rules | **ADDED — score-sensitive** | §08.2 |
| 21 | *(not listed)* **The penalty is per commit, not per failing test** | SCORING.md | **ADDED — decides the whole design** | §02.2 |
| 22 | *(not listed)* **"A change that only adds a comment is not promised to be harmless."** | track page | **ADDED — a trap** | §05.3 |
| 23 | *(not listed)* **"Top entries are read."** | track page | **ADDED — compliance review is real** | §06.7 |
| 24 | *(not listed)* **1 submission per hour** | track page | **ADDED — a scheduling constraint** | §08.2 |
| 25 | *(not listed)* **Only the final counts; the practice board carries no prize** | track page | **ADDED** | §08.4 |
| 26 | *(not listed)* **The final has ≈1.5× the commits** | track page | **ADDED** | §08.1 |

**Contradictions or gaps found:** none between P02 §3 and the official
sources — every listed fact is confirmed. The four *additions* (19–23) are
score-sensitive and were absent from the briefing.
