# Phase 2 Acceptance Gates (`Gate 1`–`Gate 7`)

1. **Gate 1 (Environment):** `docker build --platform linux/amd64 < 10m`; `nobody`, `HOME=/tmp`, RO disk, `64 MB /tmp`, 0-network, `<= 256` procs; repo `<= 20 MB`, 0 submodules/LFS.
2. **Gate 2 (Contract):** 1 JSONL line/commit on `stdout` (`<= 2 MB`), exact `{"commit", "workers"}`, `<= 8` non-empty workers, 0 duplicate/unknown IDs, 0 `stdout` logs.
3. **Gate 3 (Correctness):** `EXP-A01` reproduces `1,614.1 s`; all Stage B & Stage K (`ADV-01..20`) tests pass.
4. **Gate 4 (Safety):** `missed_commit == 0` across all sample & synthetic holdout commits; `COR-01..05` verified.
5. **Gate 5 (Performance):** `cpu_s` & `VmHWM` (`<< 4 GB`) measured in `linux/amd64`; total runtime `<< 3m` practice / `4.5m` final; score `< 140 s` target.
6. **Gate 6 (Generalization):** LOCO & offline `eb11aec` synthetic mutation tests pass with `0` misses; 0 patch-to-failure lookup tables.
7. **Gate 7 (Submission):** MIT `LICENSE` + NameRTS attribution in `README.md`; public repo; `5x` determinism (`EXP-J01`) verified.
