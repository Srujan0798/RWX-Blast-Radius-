# 11 — Adversarial Test Catalogue (Stage K)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:** every case is **UNVERIFIED** until its acceptance test passes in Phase 2. "Do not assume the system handles a case unless it passes the corresponding experiment." The "expected behaviour" column is the design intent from P08 (05, 09, 13), not an observed result.

**Common facts:**
- A miss costs 300 s.
- A RUN_ALL line for one commit costs at most that commit's run-all cost: 36.8 s with the best k on the sample durations (E-P9-1).
- A rejected run invalidates the whole submission (SCORING.md: "the first rule a line breaks rejects the run").

The design therefore prefers, in this order: **valid output > no miss > low cost**.

**Fallback levels (P08 13):**
- **L1:** file users of the changed files.
- **L2:** package or directory users.
- **L3 / RUN_ALL:** every catalog test, packed by M8.
- **Batch-level floor:** a RUN_ALL line for every commit. It is emitted when initialisation fails.

Abbreviations: ACC = acceptance test; CMP = compliance implication. Harness = K17 (`eval/`). Every case is a fixture file in `eval/adversarial/AD-xx/` with its expected properties. Expected properties are never expected test lists, except where a list follows from the official rules alone.

| ID | Case | Failure mechanism | Expected system behaviour | Correct fallback | ACC (pass criterion) | CMP |
| --- | --- | --- | --- | --- | --- | --- |
| AD-01 | malformed diff | truncated hunk, bad `@@` header, hunk does not apply to eb11aec, binary patch, wrong `a/`/`b/` prefixes | M2 raises E-PATCH for that commit only; the other commits proceed | RUN_ALL line for that commit | valid stdout; that commit's line = all catalog tests; other lines unchanged vs a run without the bad commit; exit 0 | none: no lookup; a conservative choice |
| AD-02 | empty commit | 0-byte patch, or headers only with no hunks | no changed region. A literal T1 reading would give `[]`; **design choice: an empty or hunk-less patch is treated as unknown → L3** (D-72), because nothing official promises it is harmless | RUN_ALL | the line is present (missing_commit would reject the run) and has all tests | none |
| AD-03 | file renamed across modules | `rename from/to` (similarity) or delete + add of a `sqlglot/` .py | R8: a deleted or renamed SRC_PY → L3 | RUN_ALL | the selection equals the catalog; a SYN rename mutant (GC-15) has 0 misses | none |
| AD-04 | deleted function | REMOVED_DEF n in C | R5: `cov(C.n)` plus users of the name via the readers index | widen to users(C) when the reader set is a hub (UE-03) | SYN GC-12 stratum: 0 misses; callers of the deleted function selected | none |
| AD-05 | shared variable modified | module-level dict or table edited (DY-04) | R2: readers ∩ executed, widened to `users(C)` for import-time readers | L1 if readers are unknown | SYN GC-03 stratum: 0 misses | maps from the pinned commit only |
| AD-06 | import changed | IMPORT_STMT edit; `importlib` path change (dialects/__init__.py:64, :124) | R6: `F(m)` ∪ F of its static importers; eager closure or a registry file → L3 | L3 | SYN GC-04 stratum: 0 misses | none |
| AD-07 | cyclic imports | a patch introduces an import cycle → ImportError at test time; many tests fail | the import edit triggers R6; if m is in the eager closure → L3 | L3 | a SYN mutant that creates a cycle: 0 misses (L3 run-all) | none |
| AD-08 | unknown symbol | a reference to a name that does not exist (NameError at call or import time) | name-based rules find no readers → coverage of the edited span (R1) still applies; module-level unknown name → R2 import-time → module users | L1 | SYN mutant with a typo in a module-level name: 0 misses | none |
| AD-09 | missing coverage entry | an edited line with no `cov` entry (not executed at baseline, or a blind spot X-12) | a span with no coverage → widen to L1 file users (D-60 + 09 §4); tests on the blind list are always added when their module is touched | L1 | inject edits into dead code and blind-spot regions: 0 misses; L1 is triggered (logged on stderr) | maps from the pinned commit |
| AD-10 | dynamically resolved attribute | `getattr(self, f"_parse_{x}")`-style dispatch (DY-06), `TRANSFORMS` tables (generator.py:131, DY-11) | R1 via coverage catches executed paths; table entries → R2 | L1 | SYN DY-06/DY-11 strata: 0 misses | none |
| AD-11 | unexpected test duration | `tests.json` `seconds` differ from the build-time copy (new ids; changed durations) | M8 uses the **run-time** `/data/tests.json` durations only (the scorer's numbers); unknown ids → treated as unmapped → always included (D-60); > 5% unknown → DEGRADED_NO_MAPS → RUN_ALL (UE-07) | RUN_ALL if > 5% unknown | a fixture `tests.json` with permuted durations and 3% / 10% unknown ids: valid output; 10% → RUN_ALL lines | none |
| AD-12 | extremely long-running test | one test with `seconds` = 120 | M8: LPT places it alone; k-sweep may choose more workers for the rest; the cost is ≥ 120 s anyway | none needed | SG-01-style check: cost = LB on the injected set; the selection with and without the heavy duration is identical (duration never influences selection) | none |
| AD-13 | all tests selected | the selection is the whole catalog (RUN_ALL) | M8 packs 1,620 numbers; k-sweep picks the best k (k = 4 on sample durations, 36.8 s) | — | line bytes ≈ 7 KB; 90 such lines < 2,000,000 B (B3 checks; 632 KB computed from the 7,027 B line, 02) | none |
| AD-14 | no tests selected | T1 proof holds → `[]` | the line is `{"commit": "<id>", "workers": []}`; cost 0 | — | SYN GC-08 stratum: no false `[]` (X-06); comment edits in source-read files are excluded (DY-14) | the official caveat: "A change that only adds a comment is not promised to be harmless" |
| AD-15 | scheduling imbalance | one heavy test + many light tests; or many equal tests | LPT + k-sweep; exact for n ≤ 12 | — | the cost equals LB or exact on the injected sets (SG-01) | none |
| AD-16 | eight-worker boundary | the k-sweep would like > 8 workers | the sweep is bounded to 1..8; M10 counts non-empty workers ≤ 8 | M10 → RUN_ALL line if violated | SG-07: 0 lines with > 8 non-empty workers over 10,000 random sets; M10 unit test with a 9-worker input → guard fires | too_many_workers rejects the run (SCORING.md rule 8) |
| AD-17 | output serialization failure | a non-int in a worker (numpy/float leak), NaN, a BOM, a log line on stdout, a missing trailing newline, an exception mid-write | M9 emits `json.dumps(..., separators=(',', ':'))` of Python ints only; M10 re-parses every line with ref_scorer's rules before the single write; logs go to stderr | the guard replaces a bad line with a RUN_ALL line; init failure → batch floor | B3 suite (02) passes; a fault-injection build that inserts a float or prints to stdout is caught by M10 | any stdout line that is not an answer rejects the run (README) |
| AD-18 | missing precomputed artifact | a map file missing, unreadable by `nobody` (mode 600), truncated, or with a wrong sha | M1 verifies the MANIFEST hashes and the permissions at start → DEGRADED_NO_MAPS | RUN_ALL lines for all commits (the floor) | delete / chmod / truncate each map in turn: valid output, all RUN_ALL, exit 0 | the README warns about mode 600 maps |
| AD-19 | memory pressure | huge patch, map decode spike | lazy loading (M4); per-commit work caps; peak RSS budget 512 MB (PH-03) | a per-commit cap → L3 for that commit; OOM is not recoverable, so it must be prevented | run under `--memory 4096m` with a 50 MB synthetic patch: no OOM; peak RSS recorded | 4 GB official limit |
| AD-20 | runtime timeout | slow commits push the batch past 180 s (practice) / 270 s (final) | UE-09 valve: at 120 s wall, RUN_ALL lines for the remaining commits (stdlib, no analysis) | RUN_ALL for the rest | fault-injection: an artificial sleep in M5 → the valve fires; output valid; wall < 150 s | a timeout presumably rejects the run (the exact verdict is not documented: UNRESOLVED) |

**Notes:**
- **AD-02:** the literal T1 reading was rejected in favour of L3, recorded as D-72.
- **AD-12:** a long test can never be dropped by the selector because of its duration. Dropping is decided only by impact.

## Additional cases (from the P08 failure analysis and this protocol)
| ID | Case | Expected | ACC |
| --- | --- | --- | --- |
| AD-21 | duplicate commit ids in `/data/commits` (impossible by filename; a symlink is possible) | one line per file name | the harness creates a symlink copy: no repeated_commit |
| AD-22 | patch touches only `tests/` | R4 family | SYN GC-07: 0 misses |
| AD-23 | patch with CRLF line endings or no trailing newline | M2 handles it or raises E-PATCH | both fixtures: valid output, no miss |
| AD-24 | non-UTF-8 bytes in a patch | E-PATCH → RUN_ALL for that commit | fixture: valid output |
| AD-25 | 0 commits in `/data/commits` | empty stdout (SCORING.md: "Empty stdout has no lines"; valid when there are no commits) | fixture: exit 0, stdout empty |
| AD-26 | `/data/tests.json` unreadable or malformed | batch floor is impossible without the catalog → emit `workers: []` lines? **No**: without the catalog no valid test numbers are known. Exit non-zero and log to stderr; this is UNRESOLVED (UE-17) | fixture records the behaviour; decision before AG2 |

**AD-26 is a genuine open point.**
- Without `tests.json` the product cannot name any test. An empty selection would be valid JSON, but it would miss every failing commit.
- The official environment always mounts `tests.json`, so the case is defensive only. It is recorded as UE-17 and is not hidden.
