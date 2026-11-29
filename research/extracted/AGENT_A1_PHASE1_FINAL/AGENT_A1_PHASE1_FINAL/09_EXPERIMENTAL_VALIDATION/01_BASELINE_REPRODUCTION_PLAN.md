# Validation Stage A — Official Baseline Reproduction Plan

## 1. Objective (`EXP-A01`, Status: `PLANNED`)
- **EXPERIMENT_ID:** `EXP-A01`
- **ARCHITECTURE:** Official Starter Baseline (`all tests, 3 workers` per [RWX Track Spec](https://www.joinbuilders.org/buildathon/tracks/blast-radius))
- **HYPOTHESIS:** Running the unmodified official starter inside `--platform linux/amd64` reproduces the documented reference score of **`1,614.1` simulated seconds** (`VERIFIED` reference) and confirms exact parity between our local evaluator script and `SCORING.md`.
- **INPUT:** Official `blast-radius-sample.tar.gz` (`/data/tests.json`, `/data/commits/*.patch`) + `SCORING.md`.
- **CONFIGURATION:** `linux/amd64` Docker container (2 CPUs, 4 GB RAM, 0 network, RO disk, `HOME=/tmp`, `64 MB /tmp`, `<= 256` procs).
- **PROCEDURE:**
  1. Download and verify `blast-radius-sample.tar.gz` and `SCORING.md` checksums in Phase 2.
  2. Inspect how the starter selects tests (`all`), partitions across 3 workers, and measures `cpu_s` (user+sys vs wall) and `missed_commit`.
  3. Execute `make sample` 3 consecutive times; take the middle score rounded to `0.1 s`.
  4. Compare our standalone local scorer output against the official `make sample` scorer on: (a) starter baseline, (b) empty `workers: []` submission (to verify `missed_commit` `+300.0 s` math), and (c) `k=1` vs `k=8` synthetic partitions.
- **EXPECTED_OUTPUT:** Exact match to `1,614.1 s` (within `cpu_s` hardware variance) and `0.0 s` discrepancy between local scorer and `SCORING.md`.
- **METRICS:** `WALL_CLOCK_SECONDS`, `SIMULATED_TEST_SECONDS` (`busiest_worker_test_s`), `WORKER_OVERHEAD_SECONDS` (`2*k`), `CPU_SECONDS`, `PEAK_MEMORY`, `MISSED_TEST_COUNT`, `OFFICIAL_SCORE`.
- **RESULT:** `PLANNED` (Do not fabricate until Phase 2 execution).
- **DECISION:** Blocks all `EXP-*` comparisons until `local_scorer == SCORING.md` is proven.
- **REPRODUCTION_COMMAND:** `docker run --rm --platform linux/amd64 --network none --cpus=2 --memory=4g ... make sample`
