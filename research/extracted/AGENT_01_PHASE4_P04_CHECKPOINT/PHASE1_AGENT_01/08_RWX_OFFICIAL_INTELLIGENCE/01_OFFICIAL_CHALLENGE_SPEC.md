# 01 — OFFICIAL RWX CHALLENGE SPECIFICATION

**Class: VERIFIED FACT** — every statement below is quoted from, or directly
derived from, an official artefact retrieved on 2026-11-21 (see
`12_SOURCE_REGISTER.csv`).

## 1.1 The problem, in the organisers' words

> "Given a code change, pick the tests that can catch it. Run less and you
> win; miss a failure and it costs you."
> — track page, `The problem`

> "You get a batch of code changes to sqlglot, a Python SQL parser. For each
> change, say which of its tests to run and how to split them across up to 8
> workers. Most changes break at least one test. Some break nothing at all,
> and the right answer for those is to run nothing."

## 1.2 The base project

| Property | Value | Class |
|---|---|---|
| Repository | `sqlglot` (github.com/tobymao/sqlglot) | VERIFIED FACT |
| Pinned commit | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` ("fix(sqlite): parse variadic IIF and IF calls [CODEX] (#9187)", 2026-11-18) | VERIFIED FACT |
| Input | one independent unified diff per commit, in `/data/commits/<id>.patch` | VERIFIED FACT |
| Test metadata | `/data/tests.json` — numbered tests with file path and recorded duration | VERIFIED FACT |

## 1.3 The metric

> "Simulated CI seconds, lower is better"
> Formula: `busiest worker test seconds + 2 s per worker + 300 s per missed
> commit + CPU seconds; middle of 3 runs"
> Baseline to beat: **1614.1 s** (Starter: run every test, split across 3 workers)
> Scorer version: `blast-radius-1`

## 1.4 The limits

| Boundary | Value | Source |
|---|---|---|
| Repository size | ≤ 20 MB | track page / README |
| Submodules & LFS | **not fetched** — clone sqlglot in the Dockerfile and commit maps as plain files | README |
| Build | network, 4 cores, 8 GB, **10 minutes** | track page |
| Build sources permitted | public package registries (PyPI, npm, Docker Hub), GitHub releases at a fixed tag, and **sqlglot at commit `eb11aec`** — nothing from an address the team controls | track page |
| Runtime | **no network**, 2 cores, 4 GB, **3 minutes** for the whole batch | track page |
| Final runtime | **4.5 minutes**, ≈1.5× as many commits | track page |
| Runtime user | `nobody` (65534), `HOME=/tmp` | track page |
| Filesystem | read-only disk, **empty 64 MB /tmp**, ≤ 256 processes | track page |
| stdout | ≤ 2 MB; logs to stderr; any other stdout output rejects the run | track page |
| Submissions | **1 per hour** ("We raise the limit if the queue stays short") | track page |
| Only the final counts | "The practice board carries no prize." | track page |
| Repository must stay public | "Keep your repository public, with every commit you submitted still in it, until results are published." | track page |
| Fairness | "A submission with the same repository, commit or archive as another team's is disqualified, the later one." | track page |

## 1.5 The submission

> "Submit a public GitHub repository with a Dockerfile at its top, and the
> commit to score. Any language, any libraries, and any amount of AI are
> allowed."

Each commit needs one output line: `{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}`.
`"workers": []` runs nothing.

## 1.6 What the starter kit contains (verified by unpacking)

| File | Content | Class |
|---|---|---|
| `sample/tests.json` | 1620 numbered tests + 1 skipped id; `number`, `id`, `file`, `seconds` | VERIFIED FACT |
| `sample/answers.json` | the failing set per sample commit, and a `kind` label (`code` 16, `fixture` 8, `multi` 3, `comment` 3) | VERIFIED FACT |
| `sample/commits/*.patch` | 30 patches | VERIFIED FACT |
| `score.py` | the organisers' scorer — *"the two are compared on thousands of outputs before the event"* | VERIFIED FACT |
| `selector.py` | the starter: every test on every commit, 3 workers | VERIFIED FACT |
| `Makefile` | `make sample` runs the image under the scorer's exact flags and scores it | VERIFIED FACT |

## 1.7 Facts we CORRECTED against the P02 briefing

P02 §3 lists "initial facts" and asks for independent verification. Two
corrections and one addition:

| P02 §3 says | Verified reality | Class |
|---|---|---|
| "Baseline: 1,614.1 simulated seconds" | **Correct** — and it is only reproducible with **40** commits, not the 30 shipped (§02). The 30-commit starter score is 1210.470 s. | CROSS-VERIFIED |
| "Runtime: two CPUs, 4 GB RAM and three minutes for the practice batch" | **Correct.** | VERIFIED FACT |
| *(not listed)* | **The final adds a tie rule with a 1-second band and a submission-time tie-break** — a score-sensitive fact that changes submission strategy. It appears on the track page, not in SCORING.md. | VERIFIED FACT |
| *(not listed)* | **CPU seconds are added to the score** (SCORING.md §"A run's total") — so our own container's efficiency is a scored quantity. | VERIFIED FACT |

## 1.8 The official facts P02 §3 did NOT list, which are score-sensitive

1. The **1-second final tie band** and the **submission-time tie-break** (§08).
2. **CPU seconds are added** to the total.
3. **The penalty is per commit, not per failing test** (SCORING.md: "A commit is
   a miss when at least one of its failing tests is in none of its workers.
   Each miss adds 300 seconds.").
4. **"A change that only adds a comment is not promised to be harmless."** —
   an explicit warning against the cheapest-looking optimisation.
5. **"Top entries are read."** — the compliance review is real (§06).
