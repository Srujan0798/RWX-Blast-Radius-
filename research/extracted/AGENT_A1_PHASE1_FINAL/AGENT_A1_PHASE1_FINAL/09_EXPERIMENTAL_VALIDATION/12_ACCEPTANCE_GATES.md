# Validation Stage L — Seven Formal Phase 2 Acceptance Gates

All 7 gates are **`PLANNED`** and must pass sequentially before final submission:

1. **GATE 1 — Environment:** `docker build --platform linux/amd64` succeeds `< 10m`; runtime runs as `nobody`, `HOME=/tmp`, RO disk, `64 MB /tmp`, 0-network, `<= 256` procs; repo `<= 20 MB` with zero submodules/LFS.
2. **GATE 2 — Contract:** `stdout` emits 1 valid JSONL line/commit (`{"commit", "workers"}`), `<= 8` non-empty workers, zero duplicate/unknown IDs, `stdout <= 2 MB`, zero logs on `stdout`.
3. **GATE 3 — Correctness:** `EXP-A01` reproduces `1,614.1 s` baseline; all Stage B & Stage K tests pass.
4. **GATE 4 — Safety:** `missed_commit == 0` across all evaluated practice commits and synthetic holdouts; `M7` 4-Tier Guard verified.
5. **GATE 5 — Performance:** `cpu_s` & peak RSS (`< 4 GB`) measured in `linux/amd64`; runtime `<< 3m` practice / `4.5m` final; official score improves over `1,614.1 s` (target `< 140 s`).
6. **GATE 6 — Generalization:** LOCO & offline `eb11aec` synthetic suites pass with `0` misses; zero patch-to-failure lookup tables.
7. **GATE 7 — Final Submission:** Official conformance checks pass; MIT `LICENSE` + NameRTS attribution in `README.md`; public repo live; final submission uses locked Primary (**Hybrid 2**) or Backup (**Hybrid 1**).
