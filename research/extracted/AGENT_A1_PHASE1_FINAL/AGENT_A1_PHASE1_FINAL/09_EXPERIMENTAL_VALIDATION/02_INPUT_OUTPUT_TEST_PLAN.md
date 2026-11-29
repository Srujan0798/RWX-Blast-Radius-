# Validation Stage B — Input, Metadata, Output & Robustness Contract Tests

Status of all Stage B suites: **`PLANNED`**. Implemented as deterministic `pytest` suites (`tests/test_contracts.py`, `tests/test_patch_parser.py`, `tests/test_serializer.py`).

## 1. Input Validation (`M1`, `M2`)
| Case | Test Scenario | Acceptance Criterion |
| --- | --- | --- |
| **B-IN-01** | Missing commit patch file | `M1` skips or fails predictably without corrupting prior/next commit JSONL lines. |
| **B-IN-02** | Empty patch (`0` bytes) | `M7` Tier 0 emits `{"commit": id, "workers": []}` (`0` workers). |
| **B-IN-03** | Malformed unified diff (bad `@@` header / truncated hunk) | `M2` sets `parse_ok=False`; `M7` escalates to Tier 4 (`all_tests`), zero crash. |
| **B-IN-04** | Unexpected file paths (non-`.py`, docs, `.github/`, new files) | `M3` classifies `CONFIG_OR_DATA` or `UNKNOWN`; triggers Tier 3/4 as configured. |
| **B-IN-05** | Multiple changed files in one patch | `M5` unions impact across all modified files without dropping any file. |
| **B-IN-06** | File additions (`--- /dev/null`) | `M3` flags new module/test; new test file selected; new source triggers Tier 3/4. |
| **B-IN-07** | File deletions (`+++ /dev/null`) | `M5` resolves reverse-import/NameRTS dependents of deleted file before deletion. |
| **B-IN-08** | File renames (`rename from` / `rename to`) | `M2` captures both old and new paths; `M7` escalates to Tier 3/4. |
| **B-IN-09** | Binary diff (`GIT binary patch`) | `M2` sets `parse_ok=False`; `M7` escalates to Tier 4. |

## 2. Test Metadata Validation (`M1`, `M6`, `M8`)
| Case | Test Scenario | Acceptance Criterion |
| --- | --- | --- |
| **B-MD-01** | Valid `tests.json` IDs (`int` or `str`) | 100% round-trip preservation in `TestCatalog`. |
| **B-MD-02** | Duplicate IDs in `tests.json` | `M1` deduplicates cleanly or raises `FatalInputError` per `SCORING.md` spec. |
| **B-MD-03** | Missing duration values | `M8` substitutes median test duration and logs warning to `stderr`. |
| **B-MD-04** | Invalid durations (`<= 0`, `NaN`, negative) | Clamped to `0.001 s` (or median) with `stderr` warning; `M8` never crashes. |
| **B-MD-05** | Large test lists (`10,000+` tests) | Bitset & LPT complete in `< 20 ms` (`HYPOTHESIS`). |
| **B-MD-06** | Empty test suite (`tests.json` empty) | Returns `workers: []` for all commits cleanly. |
| **B-MD-07** | Missing/corrupt `/app/meta/*` | `M1` sets `degraded=True`; `M7` routes non-empty commits to Tier 4 (`all_tests`). |

## 3. Output Validation (`M9`)
1. Exactly 1 line per commit in `/data/commits/*.patch`.
2. Valid UTF-8 JSON (`json.loads` succeeds) with exact keys `{"commit", "workers"}`.
3. Exact matching `commit` ID; every element in `workers` is a valid ID from `tests.json`.
4. `len(workers) <= 8`; zero empty worker sublists (`[]` inside `workers` forbidden).
5. Zero duplicate test IDs across or within workers.
6. Deterministic ordering of commits, workers, and test IDs.
7. Total `stdout` bytes `<= 2,097,152` (`2 MB`); **zero** diagnostic/logging lines on `stdout` (100% routed to `stderr`).

## 4. Execution Robustness (`M10`)
- Simulated `SIGTERM`/timeout handling, missing `/tmp` space (`64 MB` cap), `4 GB` memory pressure, corrupt `meta_manifest.json`, and injected `RuntimeError` inside `M5` -> `M10` catches per-commit exception, logs to `stderr`, and emits valid Tier-4 JSONL.
