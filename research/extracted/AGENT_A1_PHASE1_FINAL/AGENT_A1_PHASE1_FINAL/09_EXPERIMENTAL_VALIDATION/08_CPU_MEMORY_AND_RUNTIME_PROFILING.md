# Validation Stage H — CPU, Memory, Storage & Runtime Profiling

Status: **`PLANNED`**. All official profiling **must** run inside `--platform linux/amd64` (2 CPUs, 4 GB RAM); M4 Pro ARM64 timings are used only for relative local iteration.

## 1. Instrumentation Plan
- **CPU (`resource.getrusage` + `time.process_time_ns`):** Separately log `user_cpu_s`, `sys_cpu_s`, total `process_cpu_s`, and per-module breakdown (`M1` startup/load, `M2` patch parse, `M3` classify, `M4/M5` graph/impact, `M6/M7` select/guard, `M8` schedule, `M9` serialize).
- **Memory (`tracemalloc` + `/proc/self/status` `VmHWM`):** Peak RSS (must stay `<< 4 GB`, target `< 250 MB`), metadata footprint, bitset RAM, temporary allocations.
- **Storage (`du -sb`):** Git repo `<= 20 MB`, `/app/meta/*` `< 5 MB`, runtime `/tmp` usage `<= 64 MB` (target `0 B`).
- **Execution Wall-Clock:** End-to-end runtime vs `3m` practice / `4.5m` final deadline.
