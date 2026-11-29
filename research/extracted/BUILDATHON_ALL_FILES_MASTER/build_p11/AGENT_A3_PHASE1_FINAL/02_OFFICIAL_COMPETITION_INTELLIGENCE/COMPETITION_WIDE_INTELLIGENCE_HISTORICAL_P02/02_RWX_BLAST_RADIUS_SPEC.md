# 02 — RWX BLAST RADIUS: COMPLETE TECHNICAL SPECIFICATION

P02 FILE 02 | AGENT A1 | 2026-11-21
SOURCES: S002 (track page), S005 = SCORING.md (COMPLETE, 38 lines, verbatim capture + kit copy),
S009 = starter kit blast-radius-sample.tar.gz (DOWNLOADED, EXTRACTED, ARCHIVED in
01_OFFICIAL_SOURCES/starter_kits/blast_radius/). Both P01 ambiguities A-A1-01 and A-A1-02 are now RESOLVED.

## A. Problem definition

- Input: a batch of standalone code changes (patches), each a unified diff against sqlglot pinned at eb11aec4be8cb2122afe713a4816662c3f0fb2fa. "Each one stands alone." [S002 L15; kit README]
- For each change the program must print which tests to run and how to split them across up to 8 workers. [S002 L8]
- "Most changes break at least one test. Some break nothing at all, and the right answer for those is to run nothing." [S002 L9]
- Failing test (exact definition): pytest reports a failure, an error, OR a timeout for it, OR its file cannot be imported. A test with subtests is ONE test; one failing subtest fails it. "A change that only adds a comment is not promised to be harmless." [S002 L26-L27]
- Zero-test breaks: possible and common — 12 of the 30 sample commits break nothing. [kit answers.json; computed]
- Multiple failures per commit: possible — sample distribution of failing-test counts: 0 (12 commits), 1 (13), 2 (1), 3 (1), 8 (1), 10 (1), 37 (1). [kit answers.json; computed]
- Commits are treated as independent; none builds on another. [kit README]

## B. Input and output specification

Directory structure (run time):
- /data/commits/<id>.patch — one unified diff per commit; the commit id is the filename without .patch. [S005 L5]
- /data/tests.json — {"tests": [...]} each entry {"number": 12, "id": "tests/test_parser.py::TestParser::test_union", "file": "tests/test_parser.py", "seconds": 0.031}. Numbers run from 0 with no gaps, in listed order. "seconds" has three decimals. A second key "skipped" names tests the environment skips: they CANNOT fail and have no number. [S005 L4]
- Sample-set answers (development only, NEVER mounted into the running program): {"commits": {"<id>": {"failing": [12, 845], "kind": "code"}}}. [S005 L6; kit README]

Sample kit ground truth (computed from kit files): 1,620 tests + 1 skipped, across 58 test files; total recorded suite time 103.047 s; median test 0.003 s; largest single test 28.817 s; top files: test_optimizer.py (167 tests), dialects/test_snowflake.py (116), test_dialect.py (113), test_parser.py (81), test_expressions.py (79). Change kinds in sample: code 16, fixture 8, multi 3, comment 3.

Output: ONE JSON line per commit on stdout: {"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}. Each inner list is one worker's test numbers. "workers": [] runs nothing. Lines may come in any order; tests in any order inside a worker; empty workers are dropped before counting ([[1,2],[]] is one worker). [S002 L18; S005 L21]

Validation rules — checked per line IN ORDER; the first broken rule rejects the run; the error names the rule and line number, never the content [S005 L9-L20]:

| Order | Rule | Code |
| --- | --- | --- |
| 1 | Line is standard JSON (NaN and Infinity are NOT valid JSON) | not_json |
| 2 | Object with exactly two keys "commit" (string) and "workers" (list) | wrong_shape |
| 3 | commit is the id of a commit in /data/commits | unknown_commit |
| 4 | No earlier line used the same commit | repeated_commit |
| 5 | Every workers item is a list of whole numbers (3.0 counts as 3; true, "3", 3.5 do not) | wrong_shape |
| 6 | Every number is a test number in tests.json | unknown_test |
| 7 | No number appears twice in the line (within or across workers) | repeated_test |
| 8 | After dropping empty workers, at most 8 workers remain | too_many_workers |
| After last line | Every commit in /data/commits must have a line (reported without line number) | missing_commit |

Additional traps: stdout decoded as UTF-8 (non-UTF-8 -> not_utf8); split on \n; trailing-newline empty piece ignored; empty stdout = no lines; a BYTE ORDER MARK is not removed, so a line starting with one is not JSON. [S005 L8]

Restrictions: logs to stderr only; ANY other stdout content, or more than 2 MB stdout, rejects the run. [S002 L19]

Valid example (official): {"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}.
Invalid example (official, by rule): a line that is not JSON (or NaN/Infinity), duplicate commit lines, an unknown test number, 9+ non-empty workers.

## C. Scoring mechanics (exact)

Per-commit cost [S005 L22-L27]:
- Arithmetic in whole milliseconds; a test's duration = round(seconds * 1000) ms.
- A worker's load = sum of its tests' durations.
- With NO workers, the commit costs 0.
- Otherwise: cost = largest worker load + 2 seconds per worker (worker cost = 2 s).

Misses [S005 L29]: a commit is a MISS when at least one of its failing tests is in none of its workers; each miss adds 300 s; the commit's own cost still counts.

Run total [S005 L31-L33]: simulated = sum of commit costs + 300 x misses; total = simulated + CPU time. CPU time = every process in the container, user and system together, from start to exit, in MICROSECONDS. The BUILD is not charged. (P01 ambiguity A-A1-01 RESOLVED; A-A1-02 RESOLVED: zero workers cost zero; empty workers dropped first.)

Submission score [S005 L35-L36]: the image runs 3 times; ALL 3 must be valid; score = MIDDLE of the 3 totals, rounded to a tenth of a second with halves rounded up: floor((microseconds + 50000) / 100000) / 10. Lower is better. Equal scores rank the earlier submission first.
- Locally, "make sample" prints simulated seconds and misses EXACTLY for that output but does NOT measure CPU; the board adds server-side CPU and takes the middle of 3 runs, "so expect it a little higher." [kit README]

Baseline: 1614.1 s ("Starter: run every test, split across 3 workers"). [S002 scoring table]
CROSS-CHECK CONFLICT (logged per V4, not averaged): reproducing the shipped starter's LPT packing on the shipped tests.json yields busiest-worker 34.349 s -> predicted 30-commit baseline 1210.5 s (+ CPU). Alternative splits: LPT-ascending 1546.6 s; round-robin 2218.9 s. None reproduces 1614.1 exactly. Hypotheses (INFERENCE): (a) the board's Baseline includes the container's CPU seconds as measured on the scorer fleet; (b) minor kit/tests.json drift since the board row was set. Impact on us: none strategic — the target is the human frontier (~149.7 s), not the baseline. UNRESOLVED, flagged for P03.

Scorer version: blast-radius-1. Server scorer and kit score.py "are compared on thousands of outputs before the event... For the same output, the simulated seconds you compute locally are the simulated seconds the server computes." [S005 L2]

Mathematics of improvement (my lane's arithmetic, computed):
- Baseline-equivalent floor if running EVERYTHING on every commit with 8 workers, perfect balance: 103.047/8 + 16 = 28.9 s per commit -> ~867 s over 30. Already far above the ~149.7 s frontier: SELECTION, not packing, is the decisive lever.
- A no-op commit answered "workers": [] costs 0. The sample set has 12 of 30 such commits (worth up to ~12 x 40 s vs the starter's behavior).
- One missed test costs +300 s — more than TWICE the entire visible frontier total (149.7 s). Expected-value rule (INFERENCE): any selection rule whose per-commit miss probability p satisfies p x 300 > expected test-seconds saved is score-negative; near the frontier, p must be driven to near-zero for likely-breaking changes (e.g., import-graph reachability).
- Worker overhead 2 s each: running k tests split over w workers costs max_load + 2w; for tiny tests, fewer workers are better (1 worker on a 0.5 s set costs 2.5 s; 3 workers cost 6.5 s).
- Own CPU is charged per MICROSECOND across all processes: heavy run-time analysis directly buys score away; precomputing maps at BUILD time (uncharged) is the structurally favored place to spend compute.

## D. Runtime and packaging

Build: network ON; 4 cores; 8 GB; 10 minutes; MAY clone sqlglot at the pinned commit, install it, and RUN ITS TESTS to build coverage/import maps. [S002 L30; kit README]
Run: NO network; 2 cores; 4 GB; 3 minutes for the WHOLE batch (final: 4.5 minutes, about 1.5x as many commits); read-only disk; /tmp 64 MB empty at start; user nobody (uid from Makefile: 65534) with HOME=/tmp; at most 256 processes; stdout max 2 MB. [S002 L32-L33; S002 L19]
Exact scorer flags (from kit Makefile, VERIFIED — these reproduce the sandbox): --platform linux/amd64 --network none --cpus 2 --memory 4096m --memory-swap 4096m --pids-limit 256 --read-only --tmpfs /tmp:rw,size=64m,mode=1777 --cap-drop ALL --security-opt no-new-privileges --user 65534:65534 --env HOME=/tmp. Note memory-swap = memory => NO SWAP.
Packaging: public GitHub repo, Dockerfile at top; repo max 20 MB; git submodules and LFS NOT fetched — clone sqlglot inside the Dockerfile; commit maps as plain files. Every submission is BUILT FROM NOTHING (a build that runs sqlglot's tests takes minutes per submission; "a map you make once and commit builds in seconds"). [S002 L29-L31]
Environment-pinning fact (from the official Dockerfile, VERIFIED): the starter builds FROM python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90 with the comment: "The digest is the image we labeled every commit in: its Python and SQLite decide which sqlglot tests run, so keep it if your image runs them." [kit Dockerfile] — INFERENCE: any run-time test execution or import probing must reproduce this exact environment or its conclusions may mislabel.
Permitted build downloads: public package registries (PyPI, npm, Docker Hub), GitHub releases at a fixed tag, and sqlglot at commit eb11aec. NOTHING from team-controlled addresses (finals rebuild every image after the cutoff). [S002 L46]

## E. Restrictions and fairness — the memorization boundary

- FORBIDDEN [S002 L47, verbatim]: "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks."
- ALLOWED [same line]: "Maps built from the pinned commit (coverage, imports, fixtures) are allowed."
- Enforcement: "Top entries are read." [S002 L47]
BOUNDARY ANALYSIS (my lane's careful reading; INFERENCE unless quoted):
1. A map keyed by the CONTENT/IDENTITY of a patch (hash, diff text, filename) -> tests is explicitly banned.
2. A map keyed by a COARSE EDIT CLASS ("a kind of edit") -> tests is also banned — even without per-patch memorization. So "changed files in dialects/ -> run snowflake tests" as a FIXED LOOKUP TABLE from edit-kind to failing tests sits ON the forbidden side; what separates permitted from forbidden is DERIVATION FROM THE PINNED COMMIT's properties vs. ANSWER-DERIVED tables.
3. Permitted: maps derived from the pinned sqlglot commit WITHOUT reference to which tests break on which patches: coverage maps (which test touches which line), import maps (which test imports which module), fixture maps (which test reads which fixture). These are properties of the pinned codebase.
4. The sample answers.json ships broken-test lists for exactly the 30 sample commits and is never mounted into the running program ("Your program never sees sample/answers.json" [kit README]). Using them to TUNE or VALIDATE a selector locally is unavoidable development practice; BAKING per-commit or per-edit-kind answers into the product is banned. The defensible product principle (INFERENCE): at run time the program may use (a) the patch itself, (b) maps derived from the pinned commit, (c) reasoning executed live — but not any table whose entries encode observed patch->failure outcomes.
5. Gray zone flagged for P07/P10: live execution of sqlglot's tests at RUN time is allowed and charged (CPU) — a legitimate but expensive signal. Also live static analysis of the PATCH (parse the diff, resolve touched symbols, intersect with pinned-commit maps) is the clearly-permitted core path.

## F. Final evaluation

- At the cutoff, the chosen commit (best, unless another picked) is scored on UNSEEN commits, "including kinds of change not in practice." [S002 L52]
- Final batch: about 1.5x as many commits as practice; run budget 4.5 minutes (vs 3). [S002 L32]
- At least the top 5 entries are re-scored on those same commits: 5 runs each instead of 3, one at a time on ONE IDLE MACHINE; that middle total REPLACES their first score. [S002 L52]
- Final tie rule: scores at most 1 second behind the best count as tied and rank by EARLIEST submission; the remaining entries group the same way from the next best. First place wins. [S002 scoring table]
- Only the final counts; the practice board carries no prize. [S002 L49]
- Feedback asymmetry: on practice/final runs you learn simulated seconds, CPU seconds, and HOW MANY commits missed — never WHICH; you never see your program's stdout on the server. A rejected submission names the rule broken, nothing more. [S002 L39, L43; kit README]

## G. Requirement-by-requirement traceability (P02 Section 4 items -> official source)

| Requirement item | Answer | Source locator |
| --- | --- | --- |
| A input / patch content | unified diff vs pinned commit | S002 L15; S005 L5; kit README |
| A tests available | tests.json schema | S005 L4; kit tests.json |
| A failing definition | pytest fail/error/timeout/import | S002 L26 |
| A zero-break / multi-break | yes / yes (12 and up-to-37 in sample) | kit answers.json |
| B directory, formats, output | /data/commits, /data/tests.json, JSON lines | S005 L3-L8, L18; S002 L16-L18 |
| B validation order | 8-rule table + missing_commit + not_utf8 | S005 L9-L20 |
| C scoring equation | busiest + 2s/worker + 300s x misses + CPU; middle of 3 | S005 L21-L36 |
| C baseline / ties / version | 1614.1 s / 1-second final tie band, earliest / blast-radius-1 | S002 scoring table; S005 L37 |
| D runtime + packaging | exact flags and limits | S002 L29-L33; kit Makefile/Dockerfile/README |
| E restrictions | memorization boundary | S002 L45-L48; kit README Rules |
| F final | unseen commits, new kinds, 1.5x, idle-machine rescoring | S002 L32, L52 |
| G docs examined | page + SCORING.md + kit README/Makefile/Dockerfile/selector.py + score.py presence | S002/S005/S009 |

No winning algorithm is prescribed here (P07 scope).
