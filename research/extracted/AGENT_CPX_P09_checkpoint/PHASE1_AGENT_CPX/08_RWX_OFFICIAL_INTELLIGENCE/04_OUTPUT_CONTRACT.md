# 04 — Output Contract and Validation Checklist

The rules come from S-003 (VERIFIED FACT). Each check maps to a code and to a test in `tools/test_ref_scorer.py`.

## 4.1 Pre-emit checklist (run in-process before printing anything)

| # | Check | Rejection code | Defensive implementation |
| --- | --- | --- | --- |
| 1 | Each line is standard JSON (no NaN/Infinity, no BOM, no blank lines) | `not_json` | `json.dumps(obj, allow_nan=False, separators=(",",":"))`; write with `sys.stdout.write(line+"\n")` only |
| 2 | Object with exactly the keys `commit` and `workers`; commit is a str; workers is a list | `wrong_shape` | build a fresh dict with only these 2 keys |
| 3 | `commit` = a file name in `/data/commits` without `.patch` | `unknown_commit` | derive ids from `os.listdir`, never from patch content |
| 4 | No repeated commit | `repeated_commit` | iterate over a set of ids once |
| 5 | Inner items are lists of ints (not bool, not str, not non-integral float) | `wrong_shape` | `int(t)` with `type(t) is int` assertion; numpy ints converted |
| 6 | Every number is in tests.json | `unknown_test` | intersect with the loaded number set |
| 7 | No number twice across all workers of the line | `repeated_test` | dedupe through a set before packing |
| 8 | ≤ 8 non-empty workers | `too_many_workers` | drop empty lists; assert `len ≤ 8` |
| 9 | Every commit has a line | `missing_commit` | per-commit try/except with a conservative fallback answer |
| 10 | stdout is UTF-8 | `not_utf8` | ASCII-only output (json default `ensure_ascii=True`) |
| 11 | stdout ≤ 2 MB and nothing else on stdout | (run rejected) | redirect `sys.stdout` to stderr for all library code; keep the real stdout handle private; worst case 60 commits × 1620 numbers × ~5 bytes ≈ 0.5 MB, so under the limit even for "run everything" |

## 4.2 Safe emission design (INFERENCE)
1. Hold the real stdout file descriptor, then `os.dup2(2, 1)` so any stray `print`, warning or pytest output goes to stderr.
2. Compute all answers; validate them with the same code as `ref_scorer.parse_stdout` against the actual ids and numbers.
3. Write once at the end (or per commit, flushed); the order does not matter.
4. On any unexpected exception, still emit every commit: the answer is the conservative fallback (all tests, best LPT split), which costs 36.8 s per commit but never rejects or misses.

**INFERENCE:** a rejected run makes the submission worthless (all 3 runs must be valid, RQ-12), and in the final it would score nothing. Validation must be strictly stronger than the scorer's.

## 4.3 Format regression set
`tools/test_ref_scorer.py` contains 17 accept/reject cases (14 reject, 3 accept). P09/P10 should run the shipped emitter's output through `ref_scorer.parse_stdout` and through the kit's `make check`. `make check` is not run in P02, by protocol.
