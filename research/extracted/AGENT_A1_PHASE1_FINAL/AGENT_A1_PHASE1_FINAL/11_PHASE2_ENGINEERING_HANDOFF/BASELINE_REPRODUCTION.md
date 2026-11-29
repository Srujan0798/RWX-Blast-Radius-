# Baseline Reproduction Procedure (`EXP-A01`)

- **Objective:** Reproduce the official **`1,614.1` simulated seconds** starter baseline (`[VERIFIED]` reference) and verify `local_scorer == SCORING.md`.
- **Inputs:** Unmodified starter repository + `blast-radius-sample.tar.gz` (`/data/tests.json`, `/data/commits/*.patch`).
- **Execution Environment:** `linux/amd64` Docker container (2 CPUs, 4 GB RAM, 0 network).
- **Procedure:**
  1. Run starter baseline 3 consecutive times (`[PROPOSED]` `make sample` or equivalent documented command from starter README).
  2. Record `busiest_worker_test_s`, `2 * num_workers` (`6.0 s` for `k=3`), `cpu_s`, `missed_commit`, `wall_clock_s`, and `peak_rss` separately.
  3. Verify middle-of-3 score matches `1,614.1 s` (within hardware `cpu_s` variance).
- **Failure Conditions:** Any `local_scorer` mismatch `> 0.1 s` vs `SCORING.md`, or container permission/mount mismatch blocks `T02–T16` until resolved.
