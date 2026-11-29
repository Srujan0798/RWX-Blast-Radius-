# Adversarial Attack G — CPU, Memory & Runtime Resource Failures

Constraints (`VERIFIED`): `2 CPUs`, `4 GB RAM`, `linux/amd64`, `0 network`, `RO disk`, `64 MB /tmp`, `<=256 procs`, `3m` practice / `4.5m` final, `<= 20 MB` repo.

1. **Repo Size Overflow (`> 20 MB`):** Raw JSON coverage bitsets for `40k` lines x `5k` tests can exceed `20 MB` uncompressed (`HIGH-CONFIDENCE RISK`). *Fix:* Store delta-encoded `zlib`-compressed binary bitsets (`< 2 MB`) or `sqlite`/packed bytes; enforce `<= 15 MB` CI gate.
2. **Startup Memory Spike (`4 GB` limit):** Loading huge JSON dicts into Python objects creates `5–10x` object overhead (`HIGH-CONFIDENCE RISK`). *Fix:* Use compact integer arrays/bitsets; measure `VmHWM` in `linux/amd64` (`Stage H`).
3. **Build-Time `10m` Timeout:** Running `pytest` with per-test `coverage.py` tracing on `sqlglot` can be `3–10x` slower than normal `pytest` (`HIGH-CONFIDENCE RISK`). *Fix:* Benchmark build time immediately in `T03`; if `> 6m`, use `sys.monitoring` (Python 3.12+) or file/module-level coverage fallback.
4. **No Fabricated Timings:** Exact `cpu_s` and `VmHWM` remain `UNKNOWN` until `Stage H` runs inside `--platform linux/amd64`.
