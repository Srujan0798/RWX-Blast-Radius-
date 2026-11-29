# RWX — BLAST RADIUS: OFFICIAL COMPETITION SOURCEBOOK

Consolidated from P02 and re-verified twice: live against the official site on 2026-11-21
(S01–S02, retrieval 15:0xZ) and against the **official starter kit obtained during Phase 1**
(S009 — `02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/` in this archive, captured
07:52Z, containing SCORING.md, tests.json, sample answers, Dockerfile, Makefile, score.py,
starter selector). Sources: S009 kit + S01 track page + S03 pinned commit; full register in
`12_SOURCE_AND_EVIDENCE/SOURCE_REGISTER.csv`. The kit's own SCORING.md states: "For the same
output, the simulated seconds you compute locally are the simulated seconds the server
computes" — and kit vs live extraction agree on every rule (verified line-by-line).
Everything below is VERIFIED FACT unless tagged.

## 1. Identity and objective

- Challenge: **RWX — Blast Radius** (Builders Buildathon 2026). Objective: given a batch of
  code changes to sqlglot (Python SQL parser), pick the tests that catch each change and
  split them across at most 8 workers; print one JSON line per commit to stdout; lower total
  wins. Scope lock: this track exclusively (P11 §2).
- Target: sqlglot @ `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` (verified upstream: "fix(sqlite):
  parse variadic IIF and IF calls [CODEX] (#9187)", Nov 17, 2026 [S03]).

## 2. Input contract (runtime filesystem)

| File | Content |
| --- | --- |
| `/data/tests.json` | `{"skipped": [...], "tests": [{"number", "id", "file", "seconds"}...]}` — numbers gapless from 0; `seconds` 3 decimals; skipped tests cannot fail and have no number. **Kit ground truth: 1,620 tests + 1 skipped, 58 test files, suite total 103.047 s.** |
| `/data/commits/<id>.patch` | One unified diff per commit against the pinned commit. **"Each stands alone: none builds on another"** (kit README). Commit id = filename minus `.patch`. |
| answers (sample set only, never mounted for the program) | `{"commits": {"<id>": {"failing": [...], "kind": "..."}}}`. **Kit sample: 30 commits; kinds {code 16, fixture 8, multi 3, comment 3}; 12 commits break nothing; 18 break ≥1; failing slots 73, max 37.** |

Dataset composition: "Most changes break at least one test; some break nothing at all (for
which the right answer is to run nothing)" [S01]. Practice board ran ~40 commits (baseline
identity, see SCORING_MODEL §2); final ≈ 1.5× practice [kit README], 4.5-minute limit.

## 3. Output contract (stdout; exact rules)

1. stdout decoded UTF-8, split on `\n`; trailing empty piece ignored; empty stdout = no lines;
   BOM not stripped. **stdout may hold 2 MB — more rejects the run** [kit README].
2. Each line standard JSON (no `NaN`/`Infinity`; >4300-digit integer literals parse as float).
3. Each line: object with exactly two keys `commit` (string) and `workers` (list of lists of
   whole numbers; `3.0` counts, `true`/`"3"`/`3.5` do not).
4. `commit` must exist in `/data/commits`; no duplicate commit lines; **every commit must have
   exactly one line** (rejection code `missing_commit` otherwise).
5. Every number must be a test number in tests.json (`unknown_test`); no duplicates within a
   line (`repeated_test`); after dropping empty workers ≤ 8 remain (`too_many_workers`).
6. Any invalid line rejects the run (`not_json`, `wrong_shape`, `not_utf8`).
7. Lines/tests in any order; empty workers dropped before counting.

Rejection codes (from shipped `score.py`): `not_utf8`, `not_json`, `wrong_shape`,
`unknown_commit`, `repeated_commit`, `unknown_test`, `repeated_test`, `too_many_workers`,
`missing_commit`. "A rejected submission tells you which rule it broke and nothing more."

## 4. Cost model (exact)

- Whole-ms arithmetic; duration = `floor(seconds*1000 + 0.5)` ms (JavaScript-style halves-up,
  per shipped score.py — agrees with SCORING.md `round`).
- Worker load = sum of its tests' durations; with no workers cost = 0; otherwise
  **cost = largest load + 2 s × non-empty workers**.
- Miss: ≥1 failing test unselected → **+300 s once per affected commit**.
- Run total: `simulated = Σ commit costs + 300 s × misses`; `total = simulated + CPU time`
  (all container processes, user+sys, start→exit, µs). **Build not charged.**

## 5. Failure semantics (kit README — governs what a "miss" is)

- "Fails" = pytest reports failure, error or timeout, **or the test's file cannot be imported**.
- A test with subtests is one test: one failing subtest fails it (pytest 9 prints `SUBFAILED`
  beside `PASSED` — that test failed).
- sqlglot executor tests are skipped unless `SKIP_INTEGRATION=0`; labeling ran with it set, so
  those tests can fail (the single `skipped` entry in tests.json is separate).
- "A change that only adds a comment is not promised to be harmless" — comment-kind commits are
  not automatically safe to run nothing on.

## 6. Runtime environment (Makefile flags — the scorer's exact limits)

`--rm --platform linux/amd64 --network none --cpus 2 --memory 4096m --memory-swap 4096m
--pids-limit 256 --read-only --tmpfs /tmp:rw,size=64m --cap-drop ALL --security-opt
no-new-privileges --user 65534:65534 --env HOME=/tmp` + read-only mounts of `commits/` and
`tests.json`. **Time limits: 3 minutes for the whole batch (practice), 4.5 minutes (final).**
The scorer builds on linux/amd64 — on Apple Silicon use `--platform linux/amd64` locally.

## 7. Build environment (kit README)

- Build has network but **only public registries**: PyPI, npm, Docker Hub, GitHub releases at a
  fixed tag, and sqlglot's own repository at the pinned commit. Nothing from team-controlled
  addresses. **The final rebuilds every image after the cutoff.**
- Build resources: 4 cores, 8 GB memory, 10 minutes. It **may clone sqlglot at the pinned
  commit, install it and run its tests to make coverage or import maps** (explicitly allowed).
- Repository ≤ 20 MB; Git submodules and LFS files are not fetched — commit maps as plain files.

## 8. Compliance-critical rules (kit README §Rules)

1. **"No answers worked out ahead of time and looked up by patch: no table from a patch, or
   from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage,
   imports, fixtures) are allowed. Top entries are read."** — patch→tests and edit-kind→tests
   lookup tables are banned; pinned-commit-derived maps are the permitted knowledge.
2. Submit your own team's repository; a submission sharing repository, commit or archive with
   another team's is disqualified (the later one).
3. Submission = public GitHub repo + Dockerfile at top + repo/commit entered on the track page;
   the final scores the chosen commit; if none chosen, your best practice submission counts.
4. Keep every submitted commit in the repo until results are published; logs to stderr only.

## 9. Submission scoring

- Image runs 3 times; all valid; score = median of 3 totals rounded to 0.1 s (halves up);
  lower wins; equal scores rank earlier submission first.
- Practice board carries no prize; only the final counts; finals use unseen commits including
  unseen change kinds; top-5 re-scored 5 runs each.
- Baseline to beat (board row): **1,614.1 s** — the starter (run everything, LPT across 3
  workers). Decomposition resolved: suite T = 103.047 s; starter cost 40.349 s/commit at W=3;
  board identity ≈ ×40 commits + ~0.1 s CPU → practice batch ≈ 40 commits (SCORING_MODEL §2).
- Deadline: cutoff Sunday 4:00 PM UTC.

## 10. Shipped kit contents (in this archive at
`02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/`)

`blast-radius-sample.tar.gz` (the verbatim kit: Dockerfile, Makefile, README.md, SCORING.md,
requirements.lock, **score.py** — the official local scorer, selector.py, sample/tests.json,
sample/answers.json, 30 commits) + per-file copies captured at 07:52Z (S009). The starter
selector runs every test via float-LPT across 3 workers.

## 11. Discrepancies and their resolutions (P11 §4 — no silent corrections)

- **Baseline decomposition:** Phase 1 early notes left T unknown; the kit resolves it
  (T = 103.047 s). The reconstruction-era claim "T ∈ [1608.1, 4824.3]" was an artifact of
  misreading the baseline as per-commit — corrected in `SCORING_MODEL.md` §2 with the
  arithmetic shown. (Logged transparently; the original dossier's own B-01 entry documents
  the same reconciliation.)
- **Time limits / CPU / RAM / network:** confirmed by kit README + Makefile (3 min/4.5 min,
  2 CPU, 4 GB, no run network) — no longer unresolved.
- **Prize:** track page states "$5,000 prize" (164 teams at first capture; 225 by the P03
  leaderboard polls); the Phase 1 directive records $20,000 winner-take-all for the
  buildathon. Both retained (DA-4); no engineering impact.
- **Prize/teams drift:** team count is time-varying (164 → 225 during Phase 1) — snapshots are
  timestamped; treat counts as of their capture time.

## 12. What Phase 2 must still inspect (narrowed)

Most Day-1 inspection items are DONE (kit inventoried; scorer read; sample data parsed;
desk arithmetic executed — see `09_EXPERIMENTAL_VALIDATION/`). Remaining Day-1 items: confirm
the live board's baseline row still matches the kit-era value; check for any SCORING.md drift
vs S005/S009; verify GitHub/LFS rules unchanged; and run the first official-shape submission
(E0 in `11_.../BASELINE_REPRODUCTION.md`).
