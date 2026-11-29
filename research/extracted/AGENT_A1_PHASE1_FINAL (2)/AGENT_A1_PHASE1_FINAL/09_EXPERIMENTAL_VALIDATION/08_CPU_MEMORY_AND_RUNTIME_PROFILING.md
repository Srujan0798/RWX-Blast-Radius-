# CPU, Memory and Runtime Profiling Plan

## Official limits to enforce

| Resource | Build | Runtime |
|---|---:|---:|
| CPU | 4 cores | 2 cores |
| RAM | 8 GB | 4 GB |
| Time | 10 minutes | 3 minutes practice / 4.5 minutes final |
| Network | Only documented allowed build sources | None |
| Identity | — | `nobody` |
| Filesystem | Build environment | Read-only; `HOME=/tmp`; empty 64 MB `/tmp` |
| Processes | — | At most 256 |
| Repository | ≤20 MB | same packaged repository |
| Stdout | — | ≤2 MB, strict JSON only |

## Measurements

### CPU

Measure all processes in the container from process start to exit, user + system. Prefer cgroup v2 `cpu.stat` `usage_usec` delta at the container boundary; cross-check with a validated process-tree measurement where possible. Record selector CPU seconds separately from simulated test seconds. Build CPU is not charged.

### Memory

Record cgroup v2 `memory.peak` or equivalent container peak RSS; also record host-side peak if used, with method specified. Monitor graph/map loading, patch parsing and batch processing separately if instrumentation overhead is negligible and disabled in final measurement mode.

### Wall time

Use a monotonic clock at container entry/exit. Wall time is operational, not the same as CPU or simulated test time.

### Storage and process count

Record repository bytes, image bytes, metadata artifact bytes, `/tmp` peak bytes, and `pids.peak`/maximum process count. Confirm no runtime network calls.

### Stage timing

Record: startup, metadata validation, tests.json loading, patch reading, parsing, impact lookup, selection, scheduling, serialization. Stage timing is for diagnosis; official CPU remains the total score charge.

## Provisional safety margins

These are internal targets, not official limits and not observed results:
- Practice wall time target ≤108 s (60% of 180 s).
- Final wall time target ≤162 s (60% of 270 s).
- Peak memory target ≤2 GB, subject to measured actual need.
- Repository target ≤16 MB to leave margin under 20 MB.
- Runtime `/tmp` target ≤8 MB; preferred no writes.
- One selector process; no virtual worker processes.

## Environment matching

The user's MacBook M4 Pro is a development host only. Do not compare ARM64 native measurements directly with Linux/amd64 competition runtime. Use an official-like linux/amd64 container and the closest available CPU/memory constraints. If QEMU emulation is used on Apple Silicon, label it emulated and do not treat its time as authoritative. Prefer native amd64 CI/remote execution for release measurements.

## Acceptance

- All official caps met with measured headroom.
- CPU time included in total-score comparison.
- Peak RSS and process count captured.
- Runtime network unavailable and not required.
- Read-only execution works.
- Three valid runs.
