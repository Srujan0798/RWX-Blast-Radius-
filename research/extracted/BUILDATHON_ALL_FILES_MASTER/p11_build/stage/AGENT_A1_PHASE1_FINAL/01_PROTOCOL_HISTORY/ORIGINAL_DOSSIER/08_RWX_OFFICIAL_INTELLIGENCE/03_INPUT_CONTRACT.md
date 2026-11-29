# 03 — INPUT CONTRACT

P02 v2.0 FILE 03 | AGENT A1 | 2026-11-21 | Sources: S005 SCORING.md (verbatim), S002, kit files (retained evidence).

## Patch inputs

| Property | Official specification | Class |
| --- | --- | --- |
| Format | Unified diff, one file per commit: /data/commits/<id>.patch | VERIFIED [S005 L5; S002 L16] |
| Base | Each diff is against sqlglot at eb11aec4be8cb2122afe713a4816662c3f0fb2fa | VERIFIED [S002 L15] |
| Independence | "Each one stands alone"; "none builds on another" | VERIFIED [S002 L15; kit README] |
| Identifier | Commit id = filename without .patch (e.g., k7q2, 2haz, 3utz) | VERIFIED [S005 L5] |
| Count | Practice batch: 30 sample commits; final "about 1.5x as many commits" (~45) | VERIFIED [kit; S002 L32] |
| Changed-file info | Derivable by parsing the diff (---/+++ headers, hunks); NOT provided as metadata | INFERENCE (format-implied) |
| Added/removed/modified lines | Present in the unified diff itself; parsing is our responsibility | INFERENCE (format-implied) |
| Renames/binary changes | NOT officially specified for the final set — what diff shapes appear is UNRESOLVED until Phase 2 | UNRESOLVED |
| Patch semantics | git-apply-style textual patches; semantic meaning (which functions changed) must be derived by us | INFERENCE |

## Test metadata (tests.json)

Schema [S005 L4, verbatim]: {"tests": [{"number": 12, "id": "tests/test_parser.py::TestParser::test_union", "file": "tests/test_parser.py", "seconds": 0.031}, ...], "skipped": [...]}.

| Property | Official guarantee |
| --- | --- |
| number | integer, 0-based, NO gaps, in listed order |
| id | pytest node id (file::class::test) |
| file | test file path |
| seconds | recorded runtime, exactly three decimals |
| skipped | second key naming tests the environment SKIPS — "They cannot fail and have no number" |
| Population (sample kit) | 1,620 tests + 1 skipped across 58 files; total 103.047 s; median 0.003 s; max 28.817 s; top files: test_optimizer.py 167, dialects/test_snowflake.py 116, test_dialect.py 113, test_parser.py 81, test_expressions.py 79 |

Relationships between numbers and files: number -> file is a pure lookup given tests.json;
many tests share one file (avg ~28/file); file-level granularity is the natural map key
for import/coverage aggregation (permitted maps) — file-level analysis is also what the
RTS literature's file-dependency techniques use (Ekstazi tracks file-level dependencies).

## What the scoring rules explicitly GUARANTEE vs what remains unknown until Phase 2

GUARANTEED (VERIFIED):
- Every commit appears as exactly one .patch file and REQUIRES exactly one output line.
- tests.json fully enumerates the runnable tests and their recorded durations.
- Skipped tests cannot fail and carry no number — they can be ignored entirely.
- Durations are the recorded values used by the scorer (simulated time, not re-measured).
- Practice uses the same /data contract as the final (final batch ~1.5x larger, 4.5 min).

UNKNOWN until Phase 2 / hidden by design (UNRESOLVED — do not infer answers):
- The identity of practice/final commits beyond the 30 samples (answers never mounted).
- The change-kind distribution of the final set ("including kinds of change not in
  practice" — deliberately broader than code/fixture/multi/comment).
- Whether final patches include exotic diff shapes (renames, mode changes, deletions).
- The scorer fleet's exact hardware (affects CPU-cost variance; middle-of-3 absorbs some).
- Whether the 1-hour submission limit will be raised for us in practice (S002 L44 says
  "We raise the limit if the queue stays short"; status page currently shows queue 0).
