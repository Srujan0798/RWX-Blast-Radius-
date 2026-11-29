# Baseline Reproduction Plan

## Purpose

Establish a trusted, reproducible measurement environment before changing the starter selector. Official baseline reference: **1,614.1 simulated seconds**, described on the challenge page as the starter's run-all-tests approach split across three workers. Do not assume that number includes selector CPU; the scoring document says the board adds container CPU and `make sample` does not measure it.

## Required Phase 2 materials

- Official `blast-radius-sample.tar.gz` downloaded from the challenge page.
- Bundled `README`, `Makefile`, `Dockerfile`, starter selector, `score.py`, sample patches, `tests.json`, and sample `answers` file.
- Pinned sqlglot base commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`.
- Docker/BuildKit versions and host information.
- SHA-256 hashes for the downloaded archive and extracted files.

## Procedure

1. Create a clean, empty workspace. Download only from the official challenge page. Record retrieval timestamp and SHA-256 before extraction.
2. Inspect the archive listing before extraction. Extract into the clean workspace; reject unexpected path traversal entries.
3. Read the starter README, Dockerfile, Makefile, selector, scorer and answer format. Record exact commands; do not substitute assumed commands.
4. Confirm the sqlglot commit and every dependency pin. Record base image digest and package versions.
5. Inspect `score.py` and compare its line-by-line semantics with public `SCORING.md`. Create a separate small scorer cross-check using hand-computable cases; do not modify the official scorer.
6. Run untouched `make sample` according to the official README. Capture stdout, stderr, exit status, wall time, container CPU usage, peak RSS, process peak, output bytes and generated image/repository sizes.
7. Repeat three times from identical image and inputs. All runs must be valid. Record the median total and each component separately.
8. If the starter prints only simulated seconds, instrument selector CPU separately using Linux cgroup CPU accounting (`cpu.stat` `usage_usec` delta) or a validated equivalent. Do not silently treat simulated seconds as total score.
9. Independently recompute each commit cost from the starter output and sample labels. Compare the result with `score.py`. Differences must be zero at integer-millisecond precision before any architecture experiment begins.
10. Preserve the untouched baseline commit and artifact hashes.

## Baseline record

Record:
- Published reference: 1,614.1 simulated seconds.
- Reproduced local simulated score: blank until execution.
- Selector CPU seconds: blank until measured.
- Local total including CPU: blank until measured.
- Run 1 / 2 / 3 outputs and scorer version.
- Difference from published reference, with explanation.

## Acceptance

- Clean extraction and deterministic build succeed.
- The official sample command succeeds unchanged.
- All 30 commits receive one valid output line.
- Local scorer and independent arithmetic agree exactly before final rounding.
- All 3 repeat runs valid.
- Measured CPU is reported separately from simulated test seconds.
- No sample answer data is copied into product artifacts or Docker build context.

## Failure interpretation

If baseline cannot be reproduced, stop all selector comparisons. Diagnose environment, archive, pinned commit, scorer, timing and version discrepancies first. An unreproduced baseline makes every later score claim unreliable.
