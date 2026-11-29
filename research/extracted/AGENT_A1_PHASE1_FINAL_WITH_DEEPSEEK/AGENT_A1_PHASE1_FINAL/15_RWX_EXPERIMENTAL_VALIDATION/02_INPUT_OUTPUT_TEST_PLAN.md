# Input / Output Contract Test Plan

Source of truth: [official SCORING.md](https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1) and [challenge page](https://www.joinbuilders.org/buildathon/tracks/blast-radius).

## Official output parser rules

The evaluator decodes stdout as UTF-8 and splits on newline. A final empty piece caused by a trailing newline is ignored. A byte-order mark is not stripped. Each line must be standard JSON (no NaN/Infinity), an object with exactly `commit` and `workers`, with a string commit ID and list of workers. Commit IDs must exist and occur once. Every worker must be a list of whole-number test IDs; `3.0` counts as 3, while `true`, `"3"` and `3.5` do not. Every test ID must exist and appear at most once per commit across all workers. Empty workers are dropped before the maximum of eight is checked. Every commit needs a line. Lines and tests within workers may be in any order. Stdout must be UTF-8 and at most 2 MB.

## Contract test catalogue

| ID | Case | Expected result |
|---|---|---|
| IO-01 | Valid single commit, one worker | Accept |
| IO-02 | Multiple commits, arbitrary line order | Accept |
| IO-03 | Trailing newline | Accept; no phantom record |
| IO-04 | Empty workers among non-empty workers | Empty workers dropped; count only non-empty |
| IO-05 | Exactly eight non-empty workers | Accept |
| IO-06 | Nine non-empty workers | Reject |
| IO-07 | Duplicate commit line | Reject as repeated commit |
| IO-08 | Missing commit line | Reject after line processing |
| IO-09 | Unknown commit ID | Reject |
| IO-10 | Unknown test ID | Reject |
| IO-11 | Duplicate test within one worker | Reject |
| IO-12 | Duplicate test across workers | Reject |
| IO-13 | Worker item `3.0` | Accept as whole number per documented semantics |
| IO-14 | Worker item `true`, `"3"` or `3.5` | Reject |
| IO-15 | Extra JSON key / missing key / wrong type | Reject |
| IO-16 | NaN or Infinity | Reject |
| IO-17 | UTF-8 BOM at line start | Reject as non-standard JSON in this contract |
| IO-18 | Non-UTF-8 stdout | Reject |
| IO-19 | Stdout > 2 MB | Reject |
| IO-20 | Debug log on stdout | Reject or cause parse failure; logs belong on stderr |
| IO-21 | Zero selected tests | Emit `workers: []` where policy chooses run-none |
| IO-22 | Empty test inventory | Handle only if compatible with official input; test harness must classify |
| IO-23 | Extremely large but valid commit batch | Complete within runtime cap |

## Input and metadata validation

Test valid official input plus synthetic defensive cases: absent patch, empty patch, malformed unified diff, unknown path, added/deleted/renamed file, multi-file patch, repeated hunk, binary marker, invalid UTF-8 path if supported, zero tests, duplicate test metadata, gap in test numbering, absent duration, negative/non-finite duration and corrupt metadata. These synthetic cases are robustness tests, not assertions that the official evaluator will send malformed input.

Official `tests.json` numbers begin at zero without gaps and follow listed order; skipped tests are named but have no number and cannot fail. Preserve exact test number identity; do not use test display-name ordering as IDs.

## Acceptance criteria

- 100% of valid official samples pass the independent output validator.
- All required commit IDs appear exactly once.
- No unknown or duplicate test numbers.
- No more than eight non-empty workers.
- Stdout only contains JSON lines and stays below 2 MB.
- All diagnostics go to stderr.
- Invalid synthetic inputs trigger documented internal handling or controlled failure; no malformed output is silently emitted.
