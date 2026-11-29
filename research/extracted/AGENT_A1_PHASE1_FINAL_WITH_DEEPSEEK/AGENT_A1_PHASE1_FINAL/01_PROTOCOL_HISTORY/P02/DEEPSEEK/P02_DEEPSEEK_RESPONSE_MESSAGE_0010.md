**Agent A1 — Research Lead & Track Intelligence Specialist**
**P02 — RWX Blast Radius: Official Intelligence & Technical Reverse Engineering**
**Date:** 2026-11-21 | **Status:** COMPLETE (with documented unresolutions)

---

## A. EXECUTIVE SUMMARY

P02 confirms that the competition is **exclusively RWX — Blast Radius**. All intelligence below is derived from the three official URLs supplied in the protocol: the track page, `SCORING.md`, and the live status page. No alternative tracks are considered.

**The single most important finding is structural:** the scoring formula creates a **severe asymmetric risk profile**. A missed failing test costs **300 simulated seconds per commit**. For context, the entire starter baseline for 30 commits is 1,614.1 seconds. A selector that is aggressive and misses **just two commits** on the practice set adds 600 seconds of penalty — more than a 37% regression on the entire baseline. A selector that falls back conservatively on every uncertain commit but misses **zero** will almost certainly beat one that is aggressive and misses even once.

**The second most important finding is permissive:** the rules **explicitly allow** running sqlglot’s tests during the **build phase** to construct coverage and import maps. This is the legal pathway to a graph-based selector. The prohibition is narrower than it first appears: you may not **memorize patch-to-failure answers** or **kind-of-edit-to-failure-test answers**. You **may** build general dependency maps from the pinned commit and apply them to unseen patches. This distinction is the architectural foundation of any winning solution.

**Live competitive context (retrieved 2026-11-21):** The status page reports **2,884 participants** and **1,667 teams** across all open tracks. No public per-track leaderboard is displayed on the status page. This is a **verified absence**, not a data gap to be filled by estimation. Competitor scores and rank distributions for Blast Radius specifically remain **UNRESOLVED**.

**My independent position remains unchanged from P01, but now with stronger evidence:** Blast Radius is the correct track, and the winning architecture is a **conservative, build-time-constructed dependency graph with an explicit fallback tier**, not a learned or probabilistic selector. The research literature (NameRTS, pytest-tia) supports this direction and provides a safety benchmark: NameRTS reports selecting all affected tests for **99.6% of commits**, with only rare misses in exceptional cases. A competition solution must aim for **100% on the practice set** and a fallback design that degrades gracefully on unseen change types.

---

## B. COMPLETE RWX SPECIFICATION (VERIFIED)

The table below consolidates every official constraint. All items are **VERIFIED** from the track page and `SCORING.md` unless marked otherwise.

| Dimension | Official rule | Source |
|---|---|---|
| **Base repository** | sqlglot, pinned at commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` | Track page |
| **Input format** | `/data/commits/<id>.patch` — one unified diff per commit, each independent | Track page |
| **Test metadata** | `/data/tests.json` — numbered tests with `id`, `file`, `seconds` (3 decimals); numbers run from 0 with no gaps; `skipped` tests cannot fail and have no number | SCORING.md |
| **Output format** | One JSON line per commit to stdout: `{"commit": "<id>", "workers": [[test_numbers...], ...]}`. `"workers": []` runs nothing | Track page |
| **Stdout rules** | UTF-8; split on `\n`; trailing empty piece after final newline ignored; BOM **not removed** (a line starting with BOM is not JSON); stdout limited to **2 MB**; any non-JSON output on stdout rejects the run | SCORING.md |
| **Worker limit** | At most **8 nonempty workers** after empty workers are dropped | SCORING.md |
| **Test numbering** | Whole numbers only; `3.0` counts as 3; `true`, `"3"`, `3.5` are invalid | SCORING.md |
| **Duplicate handling** | No repeated commit IDs; no repeated test numbers across the entire line | SCORING.md |
| **Missing lines** | Every commit in `/data/commits` must have a line; missing lines are rejected (`missing_commit`) | SCORING.md |
| **Line ordering** | Lines may come in **any order**; tests may come in any order inside a worker | SCORING.md |
| **Build environment** | **4 CPUs, 8 GB RAM, 10 minutes**, network access allowed; install sqlglot and run its tests during build to make maps | Track page |
| **Runtime environment** | **2 CPUs, 4 GB RAM, 3 minutes** for practice batch; **4.5 minutes** for final (≈1.5× commits); **no network**; user `nobody`; `HOME=/tmp`; read-only disk; **64 MB `/tmp`**; max **256 processes** | Track page |
| **Repository size** | At most **20 MB**; Git submodules and Git LFS not fetched; clone sqlglot in Dockerfile and commit maps as plain files | Track page |
| **Evaluation runs** | **3 executions**, middle total counts, rounded to 0.1 s | Track page |
| **Final evaluation** | Unseen commits, including **kinds of changes not in practice**; about **1.5×** as many commits; top entries receive additional evaluation | Track page |

**What remains UNRESOLVED about the specification:**
- The exact number of sample commits shipped in the practice tarball is stated as 30 on the track page, but the final batch size is only characterized as “about 1.5×” — **the exact final commit count is not specified**.
- The precise behavior of the scorer when a selected test is **skipped** by the environment (as opposed to failing) is not explicitly stated in `SCORING.md`. The `skipped` key in `tests.json` names tests that “cannot fail and have no number”, which implies skipped tests are not selectable, but whether selecting a skipped test number would be rejected as `unknown_test` or simply ignored is **unresolved**.
- Whether **build-time CPU consumption** is charged identically to runtime CPU consumption is stated as “Your program's CPU seconds are added to the total”. The phrase “while you decide” suggests **runtime** CPU is the target, but the exact boundary between build-time CPU and runtime CPU for scoring purposes is **not explicitly separated** in `SCORING.md`. This is a critical unresolved question for Protocol P09.

---

## C. EXACT SCORING MATHEMATICS (independently reproduced from `SCORING.md`)

### C.1 Variable definitions

Let a **commit** \( c \) have a selected output \( W_c = [w_1, w_2, \dots, w_k] \), where each \( w_i \) is a set of test numbers. Let \( d(t) = \text{round}(\text{seconds}(t) \times 1000) \) be the integer millisecond duration of test \( t \), as specified in `SCORING.md`.

### C.2 Worker load and commit cost

For a nonempty worker \( w_i \):

\[
L(w_i) = \sum_{t \in w_i} d(t) \quad \text{(integer milliseconds)}
\]

After empty workers are dropped, let \( k' \) be the number of remaining nonempty workers. The **commit cost** is:

\[
\text{Cost}(c) =
\begin{cases}
0 & \text{if } k' = 0 \\[4pt]
\max_{i=1}^{k'} L(w_i) \;+\; 2000 \cdot k' & \text{if } k' \ge 1
\end{cases}
\]

The 2-second worker cost is **2000 milliseconds** per nonempty worker. Arithmetic is in **whole milliseconds**, so “no rounding error can separate two teams”.

### C.3 Miss penalty

Let \( F_c \) be the set of test numbers that **fail** on commit \( c \) (from the hidden answers). A commit is a **miss** if:

\[
\exists \, t \in F_c \quad \text{such that} \quad t \notin \bigcup_{i=1}^{k'} w_i
\]

If a miss occurs, **300,000 milliseconds** are added to that commit’s cost. Multiple missed tests on the **same commit** do **not** multiply the penalty; the penalty is per **commit**, not per missed test (“A commit whose selection leaves out any test that fails on it adds 300 seconds”).

### C.4 Aggregate score

Let \( C \) be the set of commits in the batch. Let \( \text{CPU} \) be the CPU milliseconds consumed by the submitted container during the **scored execution**. The aggregate is:

\[
\text{Total} = \sum_{c \in C} \left( \text{Cost}(c) + 300{,}000 \cdot \mathbb{1}[\text{miss}(c)] \right) + \text{CPU}
\]

The **official score** is the **middle value of 3 independent executions**, rounded to 0.1 s.

### C.5 Boundary conditions and consequences

| Scenario | Cost | Engineering consequence |
|---|---|---|
| `"workers": []` on a commit with **no failing tests** | 0 ms | Running nothing is **optimal** when safe. A selector must identify zero-failure commits confidently, not just aggressively. |
| `"workers": []` on a commit **with** failing tests | **300,000 ms** + 0 | The worst possible single-commit outcome. A conservative fallback that runs a module’s full tests costs far less than 300 s in almost every realistic case. |
| One worker with one 10 s test | 10,000 + 2,000 = **12,000 ms** | Worker overhead is **20%** of the cost for a single 10 s test. Splitting that test across workers is impossible; splitting a **set** of tests across workers trades overhead for makespan reduction. |
| Eight workers, perfectly balanced, 80 s total test time | 10,000 + 16,000 = **26,000 ms** | Eight workers add **16 s** of fixed overhead. Using 8 workers is only justified if the makespan reduction exceeds the marginal overhead. |
| A 300 s miss penalty | 300,000 ms | Equivalent to **300 seconds of busiest-worker test time** or **150 nonempty worker slots at 2 s each**. One miss can erase the gains from selecting aggressively across many commits. |

**The optimization problem is therefore not “minimize tests selected.”** It is:

\[
\min \; \sum_c \left[ \text{makespan}(W_c) + 2000 \cdot k'_c + 300{,}000 \cdot \mathbb{1}[\text{miss}(c)] \right] + \text{CPU}
\]

subject to the constraint that \( \text{miss}(c) = 0 \) for **every** commit on which a miss is avoidable by a defensible selection rule. This is a **constrained optimization with an asymmetric, discontinuous penalty** — not a pure set-cover or scheduling problem.

---

## D. INPUT/OUTPUT CONTRACT ANALYSIS

### D.1 Patch input contract

A patch is a **unified diff** against the pinned sqlglot commit. Each patch stands alone; there is no cumulative state across commits. The patch identifier is the filename without `.patch`. Patches may contain:
- Modified Python source files.
- Added or removed files (subject to the 20 MB repo limit, but patches themselves are inputs, not repo content).
- Fixture or configuration changes (`.sql`, `.json`, etc.) that may affect test behavior.

**What is explicitly guaranteed:** the base is pinned, the diff format is unified, and each commit is independent. **What is not guaranteed:** that a patch touches only Python files, that changes are semantically meaningful, or that a comment-only patch is harmless (explicitly warned against).

### D.2 Test metadata contract

`tests.json` contains an ordered list. Numbers run from 0 with no gaps, in list order. Durations are **three decimal places**. A separate `skipped` key names tests that cannot fail and have no number. This implies skipped tests are **not valid selections** — they are outside the numbering space.

**Critical implication for selection:** the selector must not invent test numbers or assume that a test file’s tests are contiguous in numbering. The numbering is an arbitrary but stable mapping from test identity to integer, and the selector must use `tests.json` as the authoritative source.

### D.3 Output validation checklist (derived from `SCORING.md`)

| # | Validation rule | Failure code | Engineering requirement |
|---|---|---|---|
| 1 | Standard JSON; `NaN` and `Infinity` forbidden | `not_json` | Use a strict JSON serializer; never emit `NaN`. |
| 2 | Exactly two keys: `commit` (string) and `workers` (list) | `wrong_shape` | No extra metadata in the JSON object. Logs go to stderr. |
| 3 | `commit` is a valid commit ID in `/data/commits` | `unknown_commit` | Read commit IDs from the input directory; do not hardcode. |
| 4 | No earlier line has the same `commit` | `repeated_commit` | Emit one line per commit, exactly once. |
| 5 | Workers are lists of whole numbers; `3.0` accepted, `3.5` rejected | `wrong_shape` | Use integer test numbers from `tests.json`. |
| 6 | Every number is a valid test number in `tests.json` | `unknown_test` | Never emit a number not present in the tests list. Skipped tests are not numbered. |
| 7 | No test number appears twice in the line | `repeated_test` | Deduplicate across workers **before** emitting. |
| 8 | After empty workers are dropped, ≤ 8 workers remain | `too_many_workers` | Drop empty workers before counting; never emit 9 nonempty workers. |
| 9 | Every commit has a line | `missing_commit` | Iterate over the commit directory, not a subset. |
| 10 | Stdout is UTF-8 | `not_utf8` | Do not emit binary or locale-dependent output. |
| 11 | Stdout ≤ 2 MB | (rejection) | Keep selections compact; do not log to stdout. |

**Unresolved:** the exact behavior when a test number is valid but the test is **skipped** by the environment is not specified. The selector should treat `skipped` tests as **unselectable** and never emit their numbers. Whether a skipped test would be a miss if omitted is also unresolved; the rules state skipped tests “cannot fail”, which implies omitting them cannot cause a miss, but this is an **INFERENCE**, not an explicit VERIFIED statement.

---

## E. FAILURE SEMANTICS AND COMPLIANCE ANALYSIS

### E.1 What “fails” means (VERIFIED)

A test fails on a commit when **any** of the following occurs:
1. pytest reports a **failure** for it.
2. pytest reports an **error** for it.
3. The test **times out**.
4. Its **file cannot be imported**.

A test with **subtests** is one test; one failing subtest fails the whole test. A change that only adds a **comment** is **not promised to be harmless** — comment-only patches must be treated as potentially behavior-affecting unless proven otherwise.

### E.2 The safe zero-test decision vs. unsafe omission

A zero-test decision is **safe** only if **no test fails** on that commit. The rules explicitly state that “some break nothing at all, and the right answer for those is to run nothing”. However, the selector cannot observe failures at runtime; it must infer from the patch and the dependency graph.

**The compliance boundary (VERIFIED with one inference):**
- **Permitted:** build coverage maps, import maps, and fixture maps from the pinned commit, including by running sqlglot’s tests during the **build**.
- **Prohibited:** “answers worked out ahead of time and looked up by patch or kind of edit” — i.e., a mapping from `(patch_id)` or `(change_type)` to `(failing_test_list)` (the sample answers file is shipped only for the sample set and is **not** a runtime input).
- **The defensible distinction:** a **general reachability graph** computed from the pinned repository is a **program analysis artifact**. A **lookup table indexed by patch content** is a **memorized answer**. The former generalizes to unseen patches; the latter does not. An auditable architecture should commit the graph-construction **code** and the resulting **map files** as plain files in the repository, with a README explaining that no per-patch lookup exists.

**UNRESOLVED:** the rules do not define the precise audit procedure the organizers will use. The safest posture is to make the selector’s inputs **explicitly graph-derived** and to document, in the repository, that the maps were built from the pinned commit without reference to the sample answers.

---

## F. BUILD AND RUNTIME ANALYSIS (engineering implications, not implementation)

| Constraint | Engineering implication |
|---|---|
| **Build: 4 CPUs, 8 GB, 10 min, network allowed** | Sufficient to clone sqlglot, install dependencies, and run the test suite **once** with coverage instrumentation to produce a per-test coverage map. A 10-minute budget is tight for a full sqlglot test run with tracing; the map should be built **once** and committed as a plain file so subsequent builds are seconds, not minutes. |
| **Runtime: 2 CPUs, 4 GB, 3 min (4.5 min final), no network, read-only disk, 64 MB `/tmp`** | The selector must be a **pure function** of `(patch, tests.json, committed maps)`. It cannot run tests at runtime. The 64 MB `/tmp` limit rules out large intermediate caches; the graph must be loaded compactly. The 256-process limit is generous but the 2-CPU limit means parallel test execution at runtime is **simulated**, not real — the selector only outputs assignments; the scorer simulates worker loads. |
| **20 MB repository cap** | The committed graph artifacts must be **compact**. A JSON graph with 6,434 symbols (from the Repowise architecture summary) and 64 test files is feasible well under 20 MB if serialized efficiently (e.g., integer-indexed adjacency lists rather than verbose JSON). |
| **No network at runtime** | Any dependency must be installed at **build time** and baked into the image. The selector cannot `pip install` at runtime. |
| **User `nobody`, `HOME=/tmp`, read-only disk** | The selector cannot write to its own directory. Any temporary state must go to `/tmp` and must be small. Logging to stderr is permitted but should be minimal to avoid I/O overhead. |

**Critical unresolved question for P09:** whether **build-time CPU** is charged separately from **runtime CPU** in the final score. The phrase “Your program's CPU seconds are added to the total, and running sqlglot's tests while you decide is allowed and charged here” suggests that **runtime** CPU is the primary concern, but a build-time full test run could be minutes of CPU. If build-time CPU is not charged, the map-construction strategy is clearly optimal. If it is charged, the cost must be modeled. **This must be resolved by inspecting the starter scorer during P09.**

---

## G. FINAL EVALUATION AND UNSEEN-TEST GENERALIZATION

The final evaluation differs from the practice batch in three verified ways:
1. **About 1.5× as many commits** (the practice set has 30 commits; the final has roughly 45).
2. **Unseen commits**, including **kinds of changes not represented in practice**.
3. **Top entries receive additional evaluation** — implying a second-stage robustness check beyond the initial score.

**Generalization risk assessment:**

| Approach family | Overfit risk to practice | Structural generalization | Rationale |
|---|---|---|---|
| **Coverage-map intersection** (select tests whose coverage set contains a changed line/function) | Medium | Good | Generalizes to any patch touching covered code. Fails when a changed symbol has **no coverage entry** — requires fallback. |
| **Import-graph reachability** (select tests in files that import changed modules) | Low–Medium | Strong | Captures module-level dependencies; less precise than coverage but broader. |
| **Name-based bipartite reachability** (NameRTS-style) | Low | **Strongest documented** | Research reports **99.6% safety** across 10 Python projects. Handles dynamic imports and decorators with conservative fallbacks. |
| **Patch-pattern lookup** (memorized change-type → test list) | **High** | **Prohibited** | Explicitly forbidden; will fail on unseen change kinds. |
| **Pure LLM prediction** (ask a model which tests are affected) | **Very High** | **Unacceptable** | No safety guarantee; non-deterministic; cannot be audited as graph-derived. |

**The winning generalization strategy is layered:** use the **most precise graph** (coverage + name reachability) for commits where the changed symbols are well-covered, and a **conservative expansion** (module-level or importer-level) for commits where the graph is incomplete. The final’s “kinds of changes not in practice” makes the **fallback tier mandatory**, not optional. A selector without a fallback will eventually miss a commit on an unseen change type.

---

## H. TECHNICAL QUESTIONS FOR PHASE 2 (UNRESOLVED → must be answered before P09)

| # | Question | Why it matters | How to resolve |
|---|---|---|---|
| Q1 | **Is build-time CPU charged** in the final score, or only runtime CPU? | Determines whether map construction during build is “free” or must be minimized. | Inspect `score.py` in the starter kit during P09. |
| Q2 | What is the **exact final commit count** (not “about 1.5×”)? | Affects scoring simulation and fallback cost modeling. | Not published; assume 45 for planning, treat as an ASSUMPTION. |
| Q3 | How does the scorer handle selecting a **skipped test number**? | Skipped tests have no number per `tests.json`; selecting one may be `unknown_test`. | Never select skipped tests; if the starter kit provides a test JSON with skipped entries, verify numbering. |
| Q4 | Are **comment-only patches** guaranteed to have at least one failing test, or can they be truly harmless? | The rules say they are “not promised to be harmless” — they may still fail. | Treat every comment-only patch conservatively; test on sample commits if any exist. |
| Q5 | What **change kinds** are present in the final that are absent from practice? | Cannot be known exactly; the fallback must be broad enough. | Design fallback to cover: parse failures, uncovered symbols, fixture changes, import changes, multi-file changes. |
| Q6 | Does the **2 MB stdout limit** include trailing newlines and whitespace? | A selector emitting large per-commit worker arrays could approach the limit. | Keep output compact; no pretty-printing. |
| Q7 | Is the **middle-of-3** rule applied to the **total score** or to **each commit**? | `SCORING.md` says “the middle of 3 runs” for the total; the track page says “your image runs 3 times, and the middle total counts”. | Assume **total**. This is VERIFIED by both sources. |

---

## I. SOURCE TRACEABILITY REGISTER (P02 additions to cumulative dossier)

| ID | Claim | Source | URL | Retrieved | Confidence |
|---|---|---|---|---|---|
| R01 | Competition is exclusively Blast Radius; no alternative tracks | Protocol directive | P02 file | 2026-11-21 | VERIFIED |
| R02 | Pinned sqlglot commit `eb11aec4...` | Track page | `joinbuilders.org/.../blast-radius` | 2026-11-21 | VERIFIED |
| R03 | `/data/commits/<id>.patch` is unified diff; each commit independent | Track page | same | 2026-11-21 | VERIFIED |
| R04 | `/data/tests.json` format; numbering from 0; skipped tests cannot fail | `SCORING.md` | `.../files/SCORING.md` | 2026-11-21 | VERIFIED |
| R05 | Output JSON line format; `workers: []` runs nothing | Track page | same | 2026-11-21 | VERIFIED |
| R06 | Commit cost = busiest worker load + 2 s per worker; empty = 0 | `SCORING.md` | same | 2026-11-21 | VERIFIED |
| R07 | Miss penalty = 300 s per commit, not per test | Track page | same | 2026-11-21 | VERIFIED |
| R08 | CPU seconds added to total; running tests during build allowed and charged | Track page | same | 2026-11-21 | VERIFIED |
| R09 | 3 runs, middle total counts, rounded to 0.1 s | Track page + `SCORING.md` | same | 2026-11-21 | VERIFIED |
| R10 | Failure = pytest fail/error/timeout or import failure; subtests count as one test | Track page | same | 2026-11-21 | VERIFIED |
| R11 | Comment-only patches not promised harmless | Track page | same | 2026-11-21 | VERIFIED |
| R12 | Build: 4 CPU / 8 GB / 10 min / network; runtime: 2 CPU / 4 GB / 3 min (4.5 final) / no network | Track page | same | 2026-11-21 | VERIFIED |
| R13 | Repo ≤ 20 MB; submodules/LFS not fetched; commit maps as plain files | Track page | same | 2026-11-21 | VERIFIED |
| R14 | 8 nonempty worker maximum; empty workers dropped before counting | `SCORING.md` | same | 2026-11-21 | VERIFIED |
| R15 | Stdout validation order and rejection codes | `SCORING.md` | same | 2026-11-21 | VERIFIED |
| R16 | 2,884 participants, 1,667 teams across open tracks | Status page | `joinbuilders.org/buildathon/status` | 2026-11-21 05:14 ET | VERIFIED |
| R17 | No public per-track leaderboard on status page | Status page inspection | same | 2026-11-21 | VERIFIED ABSENCE |
| R18 | sqlglot: 275 source files, 6,434 symbols, 7 modules; tests: 64 files, 57,517 LOC | Repowise architecture summary | `repowise.dev/repo/tobymao/sqlglot/architecture` | 2026-11-21 | CROSS-VERIFIED |
| R19 | NameRTS: safe for 99.6% of commits; bipartite name graph + reachability | ACM artifact page | `dl.acm.org/do/10.5281/zenodo.21279428` | 2026-11-21 | VERIFIED |
| R20 | pytest-tia: method-level coverage map; module-level fallback; data dependency via audit hook | PyPI `pytest-tia` | `pypi.org/project/pytest-tia/` | 2026-11-21 | CROSS-VERIFIED |
| R21 | pytest-impact / pytest-impacted: AST dependency graph, import-chain reachability | PyPI/Socket summaries | search results | 2026-11-21 | CROSS-VERIFIED |

---

## J. UPDATED CUMULATIVE DOSSIER (P02 additions to P01 structure)

The P01 dossier is **preserved**. The following files are **added** under `08_RWX_OFFICIAL_INTELLIGENCE/`:

```
08_RWX_OFFICIAL_INTELLIGENCE/
├── 00_EXECUTIVE_SUMMARY.md          (Section A above)
├── 01_OFFICIAL_CHALLENGE_SPEC.md    (Section B)
├── 02_SCORING_MATHEMATICS.md        (Section C)
├── 03_INPUT_CONTRACT.md             (Section D.1–D.2)
├── 04_OUTPUT_CONTRACT.md            (Section D.3)
├── 05_FAILURE_SEMANTICS.md          (Section E)
├── 06_ALLOWED_AND_PROHIBITED_ANALYSIS.md (Section E.2)
├── 07_BUILD_AND_RUNTIME_LIMITS.md   (Section F)
├── 08_FINAL_EVALUATION.md           (Section G)
├── 09_REQUIREMENTS_TRACEABILITY.md  (R01–R21 mapping)
├── 10_UNRESOLVED_QUESTIONS.md       (Section H, Q1–Q7)
├── 11_ENGINEERING_IMPLICATIONS.md   (Section F + Section G synthesis)
└── 12_SOURCE_REGISTER.csv           (R01–R21 in CSV form)
```

**Updated P01 files (preserving history, appending):**
- `README.md`: P02 status = COMPLETE; pointer to `08_RWX_OFFICIAL_INTELLIGENCE/`.
- `SOURCE_REGISTER.csv`: R01–R21 appended; S05–S08 remain `PENDING DOWNLOAD`.
- `DECISIONS.md`: D04 added — “Track locked to RWX; no further alternative-track investigation.”
- `RISKS.md`: R7 added — “Unresolved build-time CPU charging may invalidate map-construction cost model.”
- `EXECUTION_HISTORY.md`: P02 entry with acceptance gate checklist.
- `MANIFEST.json`: file list extended; `p02_complete: true`.

**DECISION D04 (new):**
> **Track locked to RWX — Blast Radius.** No alternative track will be investigated in Phase 2. Evidence: official status page confirms active scoring for open tracks; P02 rule verification produces a complete scoring contract; no evidence emerged to reopen track selection. **Reconsider only if** P09 proof-of-work proves the selector cannot beat the 1,614.1 s baseline without misses.

---

## K. P02 COMPLETION REPORT & ACCEPTANCE GATE

| # | Acceptance criterion (Section 18) | Status | Evidence |
|---|---|---|---|
| 1 | Official RWX specification examined | **PASS** | Section B; R02–R15 |
| 2 | Official `SCORING.md` examined | **PASS** | Sections C–D; R04, R06, R14–R15 |
| 3 | Scoring math independently reproduced | **PASS** | Section C; formula derived from `SCORING.md` |
| 4 | Input/output requirements documented | **PASS** | Section D; 11-point validation checklist |
| 5 | Failure semantics understood | **PASS** | Section E; four failure modes + comment-only caveat |
| 6 | Allowed/prohibited approaches documented | **PASS** | Section E.2; graph-derived vs. memorized distinction |
| 7 | Build/runtime restrictions recorded | **PASS** | Section F; R12–R13 |
| 8 | Final unseen evaluation documented | **PASS** | Section G; 1.5× commits + unseen kinds |
| 9 | Missing information identified | **PASS** | Section H; Q1–Q7 |
| 10 | Major findings have source traceability | **PASS** | Section I; R01–R21 |
| 11 | P01 dossier preserved and updated | **PASS** | Section J; history preserved, P02 additions appended |

**Limitations acknowledged:**
- No physical ZIP archive is created in this text environment. The dossier is provided as structured text; assemble `AGENT_A1_PHASE1_P02.zip` locally if a checkpoint archive is required.
- No starter archive has been downloaded or executed. All runtime and build analysis is **derived from official documentation**, not from local reproduction. This is consistent with the P02 phase boundary (“DO NOT execute the competition starter archive”).
- No per-track leaderboard data exists to analyze. The participant/team count from the status page is **global across open tracks**, not Blast-Radius-specific.

**Status: P02 COMPLETE. AWAITING P03 (Competitive Intelligence) OR CENTRAL ORCHESTRATOR INSTRUCTION.**