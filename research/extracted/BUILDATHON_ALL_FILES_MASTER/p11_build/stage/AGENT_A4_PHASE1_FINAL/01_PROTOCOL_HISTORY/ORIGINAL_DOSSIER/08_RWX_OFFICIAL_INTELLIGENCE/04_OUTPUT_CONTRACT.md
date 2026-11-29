# 04 — OUTPUT CONTRACT AND STRICT VALIDATION CHECKLIST

P02 v2.0 FILE 04 | AGENT A1 | 2026-11-21 | Sources: S005 SCORING.md (verbatim rules), S002, kit README.

## Required output

One JSON line per commit on STDOUT: {"commit": "<id>", "workers": [[<test numbers>], ...]}.
- "workers": [] runs nothing (the correct answer for a commit that breaks nothing).
- Lines may arrive in ANY order; tests may appear in ANY order inside a worker.
- Empty workers are dropped before any counting.
- Logs go to STDERR only. ANY other stdout content, or > 2 MB stdout, rejects the run. [S002 L19]

## The official per-line validation order (first broken rule rejects; message names rule + line number, never content) [S005 L9-L20]

| Order | Rule | Code |
| --- | --- | --- |
| 1 | Line is standard JSON (NaN and Infinity are NOT JSON) | not_json |
| 2 | Object with EXACTLY two keys: "commit" (string) + "workers" (list) | wrong_shape |
| 3 | commit is an id present in /data/commits | unknown_commit |
| 4 | No earlier line used the same commit | repeated_commit |
| 5 | workers items are lists; their items are whole numbers (3.0 counts as 3; true, "3", 3.5 do NOT) | wrong_shape |
| 6 | Every number is a test number in tests.json | unknown_test |
| 7 | No number repeats in the line (within one worker or across workers) | repeated_test |
| 8 | After dropping empty workers, at most 8 workers remain | too_many_workers |
| post | EVERY commit in /data/commits has a line (reported without line number) | missing_commit |
| global | stdout decodes as UTF-8 (BOM is NOT stripped: a BOM-led line is not JSON) | not_utf8 |

## Complete submission-validation checklist (pre-submission gate for Phase 2)

1. stdout contains EXACTLY one JSON line per patch file in /data/commits (no more, no fewer).
2. Every line: exactly two keys, commit (string) + workers (list of lists of integers).
3. Every commit id matches a filename in /data/commits (minus .patch); no duplicates.
4. Every test number exists in tests.json; skipped-listed tests are NOT number-addressable.
5. No test number appears twice anywhere in a line.
6. At most 8 NON-EMPTY workers per commit (emit fewer deliberately; empties are dropped but
   emitting them is pointless and riskier).
7. All numbers are JSON integers (emit ints, never 3.0/3.5/true/strings).
8. stdout is UTF-8 without BOM; nothing but the JSON lines is written to stdout
   (no debug prints, no library leakage; libraries must be silenced or redirected).
9. stdout total <= 2 MB (worst case: 30 lines of up-to-1,620 numbers — comfortably small;
   final ~45 lines still tiny; the 2 MB limit only bites on runaway output).
10. stderr carries diagnostics freely (not parsed, not shown on success).
11. Program exits 0 without crash; completes well inside 3 minutes (practice) /
    4.5 minutes (final) WALL time on 2 cores; stays under 4 GB and 256 processes.
12. Behavior deterministic across the 3 scored runs (all three must be VALID).
13. Build reproducible from nothing: Dockerfile at repo top; repo <= 20 MB; no
    submodules/LFS; downloads only from PyPI/npm/Docker Hub/fixed-tag GitHub releases/
    pinned sqlglot; every submission rebuilt (map-committed builds run in seconds,
    test-running builds cost minutes per submission).
14. Repository stays public with all submitted commits until results publish.

## Crash / timeout / memory / build rejections [S002 L42]

"A broken rule, crash, timeout, memory limit overrun, or failed build rejects the
submission with the reason and never changes your best score." Rejections still burn the
hourly submission slot (S001 L20) — validation is not optional hygiene, it is budget.
