# 02 — Input / Output Contract Test Plan (Stage B)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:** specification. Every case below is **PLANNED** unless marked otherwise. Tests run against the M0–M10 modules (14/07) and the built image. The oracle for output validity is our ref_scorer, which must first pass Stage A conformance with the kit `score.py`.

## Corrections to the P09 brief (official text wins)
- **"No empty workers"** is **not** an official rule. SCORING.md: "Empty workers are dropped before anything is counted, so `[[1, 2], []]` is one worker."
  - Our product still never emits empty workers. This is hygiene (D-66), and the test is "product property", not "official rule".
- **"Valid test identifiers"**: the output carries test **numbers** (0…N−1 from tests.json), not string ids. The id strings are only used internally to join maps.
- **"Valid ordering"**: SCORING.md says "Lines may come in any order. Tests may come in any order inside a worker." Our product emits commits in sorted id order for determinism. That is a product property, tested under Stage J.

## B1. Input validation
For every case, the expected behaviour comes from 14/13 (error policy D-54). Acceptance means the exact behaviour, plus output that is valid per ref_scorer, plus a stderr diagnostic code.

| ID | Case | Construction | Expected behaviour | Acceptance |
| --- | --- | --- | --- | --- |
| B1-01 | `/data/commits` missing | no mount | FATAL `E-ENV-NOCOMMITS`, exit 2, empty stdout | exit 2 and stdout == b"" |
| B1-02 | `/data/commits` empty | empty dir | 0 lines, exit 0 (a valid run: no commit is missing) | stdout == b""; ref_scorer ok with 0 commits |
| B1-03 | empty patch file (0 B) | `touch x.patch` | no changed file can be identified, so the product cannot prove anything → RUN_ALL line (U-EMPTY-PATCH). `[]` would probably be correct, but is not proven, and an empty patch is not expected in the official data. | the line equals the precomputed run-all line |
| B1-04 | malformed unified diff (bad hunk header, counts wrong, missing `+++`) | 12 hand-made variants | M2 raises E-PATCH → that commit gets RUN_ALL; the others are unaffected | 1 RUN_ALL line + correct lines for the others |
| B1-05 | hunk does not apply to the pinned source (context mismatch) | shift the context by 1 line | E-APPLY → RUN_ALL | as above; matches `git apply --check` failing (X-13) |
| B1-06 | path outside the repo (`../x`, absolute path, `a/` prefix missing) | 4 variants | E-PATH → RUN_ALL; no file outside `/app` is read | RUN_ALL; an audit hook in the test harness shows no read outside the source root |
| B1-07 | multiple changed files (2, 10, 50) | generated | union of per-file decisions; the tier is the max over files | equals the union computed by an independent harness function |
| B1-08 | file addition (new .py, new test file, new fixture) | `--- /dev/null` | new `sqlglot/*.py` → L2 (package users) unless imported nowhere, in which case L1 (UE-05). New test file → its tests are not in tests.json, so nothing to select from it. Note it. | rule trace equals the 14/09 table |
| B1-09 | file deletion | `+++ /dev/null` | deleted source file → L2 or RUN_ALL if imported eagerly (R6) | rule trace |
| B1-10 | rename (`rename from/to`, with and without content change) | git-style headers | treated as delete + add → L2 at least | rule trace |
| B1-11 | binary diff (`GIT binary patch`, `Binary files differ`) | 2 variants | U-BINARY → RUN_ALL | RUN_ALL |
| B1-12 | mode-only change (`old mode/new mode`) | 1 variant | no content change; not T1, because the mode could matter for executables; L1 for that file | rule trace |
| B1-13 | CRLF patch, no trailing newline, `\ No newline at end of file` | 3 variants | parsed correctly | post-image equals `git apply` (X-13) |
| B1-14 | patch id with unusual characters (`-`, `_`, digits, unicode) | file names | the `commit` string equals the file stem exactly (SCORING.md) | the JSON string round-trips |
| B1-15 | very large patch (≥ 5 MB) | generated | parse within budget or valve → RUN_ALL | wall < 2 s per commit in the sandbox; no crash |

## B2. Test metadata (`tests.json`)
These cases are robustness only. SCORING.md guarantees that numbers run from 0 with no gaps and that `seconds` has three decimals.

| ID | Case | Expected | Acceptance |
| --- | --- | --- | --- |
| B2-01 | valid file (sample) | FULL mode | loads; 1,620 tests; 1 skipped |
| B2-02 | duplicate `id` | keep the first; stderr `W-DUP-ID` (UE-11); both numbers are still valid output targets | no crash; output valid |
| B2-03 | duplicate `number` | a number collision makes the cost model ambiguous → DEGRADED → RUN_ALL over the unique numbers (never FATAL: run-all is still valid) | output valid (no `repeated_test`) |
| B2-04 | missing `seconds` | cost = max observed (UE-11) | output valid |
| B2-05 | invalid `seconds` (negative, string, NaN) | treated as missing | output valid |
| B2-06 | 10× the tests (16,200) | performance within budget | CPU recorded (Stage H) |
| B2-07 | `tests: []` | every line `"workers": []` (nothing can fail) | output valid |
| B2-08 | `tests.json` missing or not JSON | FATAL `E-ENV-TESTS`, exit 2, empty stdout | exit 2 and empty stdout |
| B2-09 | test ids not in the maps (drift) | unmapped → always included (D-60); > 5% unknown → DEGRADED_NO_MAPS → RUN_ALL (UE-07) | thresholds behave as specified |
| B2-10 | `skipped` key absent or extra keys present | ignored | loads |

## B3. Output validation
Every Stage B–K run passes its stdout through ref_scorer's `parse_stdout` **and**, in Phase 2, the kit's `score.py --batch`.

| ID | Property | Official? | Acceptance |
| --- | --- | --- | --- |
| B3-01 | exactly one line per commit; no missing or extra lines | yes (`missing_commit`, `unknown_commit`, `repeated_commit`) | line count == patch count; set of commits == set of patch stems |
| B3-02 | standard JSON; no NaN; no BOM; LF line ends | yes (`not_json`) | `json.loads(strict)` on each line |
| B3-03 | exactly the keys `commit`, `workers` | yes (`wrong_shape`) | key set equality |
| B3-04 | integers only (never floats or bools) | yes; floats are tolerated officially, but we emit ints | the type check |
| B3-05 | all numbers ∈ tests.json numbers | yes (`unknown_test`) | set inclusion |
| B3-06 | no duplicates within or across workers | yes (`repeated_test`) | len == len(set) |
| B3-07 | ≤ 8 non-empty workers | yes (`too_many_workers`) | count |
| B3-08 | no empty worker lists | **product hygiene** (D-66) | count of `[]` inner lists == 0 |
| B3-09 | stdout ≤ 2,000,000 B (UE-10: we use the smaller reading of "2 MB") | yes (2 MB) | byte count; M10 guard test at 90 commits × the worst case (X-15) |
| B3-10 | nothing but answer lines on stdout | yes ("Any line on stdout that is not an answer rejects the run") | ref_scorer ok; stderr captured separately; a test that injects `print()` in a dependency must still pass, because the product redirects `sys.stdout` during analysis (14/13) |
| B3-11 | worst-case line size: run-all on every commit | yes (2 MB) | 8,648 B × N in default separators; compact separators give ≈ 7,027 B. The product uses compact separators: 90 × 7,027 = 632 KB < 2 MB. |

## B4. Execution robustness
| ID | Case | Injection | Expected | Acceptance |
| --- | --- | --- | --- | --- |
| B4-01 | SIGTERM mid-run | send after 50% of commits | buffered stdout: either nothing or complete lines. The design buffers all lines and writes once at the end (14/13), so a kill gives empty stdout = rejected run. | documented; the grader's own timeout is the only killer, and the valve (D-64) prevents reaching it |
| B4-02 | slow analysis | sleep injected in M5 for one commit | 120 s valve → remaining commits RUN_ALL | the run finishes < 150 s; output valid |
| B4-03 | missing map file | delete `maps/cov.bin.z` | DEGRADED_NO_MAPS → RUN_ALL for all | output valid; stderr code |
| B4-04 | corrupt map (bad zlib, truncated, wrong hash) | 3 variants | manifest hash check fails → DEGRADED_NO_MAPS | as above |
| B4-05 | memory pressure | `--memory 512m` | completes (planned peak ≤ 512 MB, 14/12) or fails loud | peak RSS recorded; no partial stdout |
| B4-06 | unexpected exception inside a rule | monkeypatched raise | that commit → RUN_ALL, `E-INTERNAL` on stderr | other commits unaffected |
| B4-07 | read-only FS + `/tmp` 64 MB + user nobody | the Makefile flags | runs | exit 0 |
| B4-08 | `HOME=/tmp`, no network | Makefile flags | no network syscall | strace / audit hook: no `socket.connect` |
| B4-09 | pid limit 256 | Makefile flags | single process (D-62) | max processes == 1 (+ the shell, if any) |

## Exact acceptance for Stage B (Gate 2 input)
- 100% of B1–B4 cases produce the specified behaviour.
- 0 ref_scorer rejections, except the cases specified to produce an empty stdout (FATAL).
- 0 score.py disagreements.
