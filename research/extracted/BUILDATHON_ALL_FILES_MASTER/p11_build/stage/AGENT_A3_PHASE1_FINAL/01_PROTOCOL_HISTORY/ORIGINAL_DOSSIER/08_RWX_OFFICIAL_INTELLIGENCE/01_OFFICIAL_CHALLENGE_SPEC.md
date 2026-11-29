# 01 — OFFICIAL RWX CHALLENGE SPECIFICATION (VERIFIED)

P02 v2.0 FILE 01 | AGENT A1 | 2026-11-21
Sources: S002 (track page), S005 (SCORING.md verbatim), S009 (kit files, inspected under
P02 v1.0 — retained evidence), S016 (status page, NEW), S001 (homepage).

## Section 3 fact-by-fact verification (orchestrator's list vs official sources)

| # | Orchestrator fact | Verification result | Source | Class |
| --- | --- | --- | --- | --- |
| 1 | Base project sqlglot | CONFIRMED ("a batch of code changes to sqlglot, a Python SQL parser") | S002 L8 | VERIFIED |
| 2 | Pinned commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa | CONFIRMED | S002 L15 | VERIFIED |
| 3 | Independent unified patches | CONFIRMED ("Each one stands alone"; kit README: "none builds on another") | S002 L15; kit README | VERIFIED |
| 4 | /data/commits/<id>.patch | CONFIRMED | S002 L16; S005 L5 | VERIFIED |
| 5 | /data/tests.json numbered tests, paths, durations | CONFIRMED (+ schema detail: numbers 0.. no gaps; seconds 3 decimals; skipped key) | S005 L4 | VERIFIED |
| 6 | One output line per commit | CONFIRMED (+ missing_commit rejection rule) | S002 L18; S005 L20 | VERIFIED |
| 7 | Up to 8 workers | CONFIRMED ("at most 8 workers" after empty drop) | S002 L18/L41; S005 L19/L21 | VERIFIED |
| 8 | Empty workers dropped | CONFIRMED ("[[1, 2], []] is one worker") | S005 L21 | VERIFIED |
| 9 | Repo max 20 MB | CONFIRMED (no submodules/LFS) | S002 L29 | VERIFIED |
| 10 | Build 4 CPU / 8 GB / 10 min | CONFIRMED (networked; may run sqlglot tests for maps) | S002 L30 | VERIFIED |
| 11 | Runtime 2 CPU / 4 GB / 3 min | CONFIRMED (whole batch; kit Makefile: --cpus 2 --memory 4096m --memory-swap 4096m) | S002 L32; kit Makefile | VERIFIED |
| 12 | Final allowance 4.5 min | CONFIRMED ("about 1.5x as many commits") | S002 L32 | VERIFIED |
| 13 | No runtime network | CONFIRMED (--network none) | S002 L32; kit Makefile | VERIFIED |
| 14 | User nobody | CONFIRMED (kit Makefile resolves to uid 65534; HOME=/tmp) | S002 L33; kit Makefile | VERIFIED |
| 15 | Read-only disk, 64 MB tmpfs | CONFIRMED (--read-only --tmpfs /tmp:rw,size=64m; "empty 64 MB /tmp") | S002 L33; kit Makefile | VERIFIED |
| 16 | Max 256 processes | CONFIRMED (--pids-limit 256) | S002 L33; kit Makefile | VERIFIED |
| 17 | Baseline 1614.1 s | CONFIRMED as the board's number; reproduction conflict logged (C-01) | S002 scoring table; C-01 | VERIFIED (value) / UNRESOLVED (decomposition) |

## Complete challenge definition (consolidated)

Given a batch of standalone patches to pinned sqlglot, for each patch output the tests
to run and their split across up to 8 workers, to minimize simulated CI seconds while
never leaving a failing test unselected (300 s penalty per offending commit). Score adds
our container's own CPU time. Middle of 3 runs counts. Finals re-score chosen submissions
on unseen commits (including change kinds absent from practice) with 4.5 minutes and
re-score the top entries 5 times on one idle machine. Lower is better; final ties within
1 second of the best rank by earliest submission.

## Structural facts that shape the solution space (VERIFIED unless noted)

- Test inventory is KNOWN at run time (tests.json carries every test with file and
  recorded duration): 1,620 numbered tests + 1 skipped, 58 files, 103.047 s total suite
  time, median test 0.003 s, largest 28.817 s. [S005 L4; kit tests.json]
- Patch content is KNOWN at run time (raw unified diffs readable by our program).
- Ground truth (which tests fail) is NEVER available at run time for practice/final
  commits; sample answers exist for development only and are never mounted. [kit README]
- Feedback after a scored submission: simulated seconds, CPU seconds, miss COUNT — never
  which commits; stdout on the server is never shown. [S002 L39/L43]
- Rejections name the broken rule only. [kit README]
- Build-time computation is FREE (not charged); run-time computation is charged per
  microsecond. [S005 L33] — the pivotal asymmetry for architecture.
- Maps derived from the pinned commit (coverage/imports/fixtures) are explicitly
  permitted; patch->tests and edit-kind->tests tables are explicitly banned;
  top entries are audited. [S002 L47]
- One submission per hour (may rise if queue short); one queued entry at a time; every
  submission counts even if rejected. [S002 L44; S001 L20]
- Status page (2026-11-21): RWX p50 scoring 51 s, p95 3m33s, queue 0, 0 rejections, 4/8
  workers busy — scoring capacity is currently unconstrained. [S016]
- MIT license; public repo with submitted commits preserved until results; same
  repo/commit/archive as another team = later entry disqualified. [S001 L164; S002 L45/L48]

No contradictions with the orchestrator's fact list were found beyond C-01 (above).
