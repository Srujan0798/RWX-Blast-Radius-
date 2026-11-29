# 08 — CPU, Memory and Runtime Profiling (Stage H)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:** specification. The only CPU numbers in the dossier are sandbox measurements (E-P8-1/2, E-P9-3), tagged `env=sandbox-py3.14`. Nothing here predicts the grader's CPU.

## 1. Why CPU matters in the score
"CPU time is what every process in your container used, user and system together, from start to exit, in microseconds" (SCORING.md). It is added once per run, and the board uses the median of 3 runs.

Every 0.1 s of CPU is one rounding step of the final score. The P08 budget (14/12) is ≤ 0.2 s + 0.025 s × N for N commits. It is a budget, not a measurement.

## 2. Environment tags (never mixed in one comparison)
| Tag | Host | Allowed use |
| --- | --- | --- |
| `x86-native-image` | a native x86-64 Linux host (e.g. GitHub-hosted x64 runner), our image, the Makefile `RUN_FLAGS` | **the only tag for CPU / wall / RSS decisions** |
| `mac-arm64-emul` | MacBook M4 Pro, `--platform linux/amd64` (QEMU/Rosetta) | correctness, output hashes, determinism. **Not** for timings: the kit README says timings and wheels differ on Apple Silicon. |
| `sandbox-py3.14` | this Phase 1 sandbox | relative comparisons of algorithms only |

Every ledger row has an `ENV` value inside `CONFIGURATION` (14). The decision rules (15) reject a comparison across tags.

## 3. Instrumentation
| Quantity | Instrument | Where | Product cost |
| --- | --- | --- | --- |
| container CPU user + sys (µs) | cgroup v2 `cpu.stat` (`usage_usec`, `user_usec`, `system_usec`) read before and after `docker run`, or `docker stats` / `/sys/fs/cgroup/<id>/cpu.stat` | harness (dev) | none |
| process CPU | `resource.getrusage(RUSAGE_SELF)` at exit → one stderr line `PERF cpu_user=… cpu_sys=…` | product M0 (stderr only) | < 1 µs |
| phase CPU: startup, init/map decode, parse (M2), impact (M3–M6), tiers (M7), scheduling (M8), serialization (M9/M10) | `time.process_time_ns()` deltas, accumulated per phase, printed **once** to stderr at exit | product (stderr) | ≈ 7 timer calls per commit |
| interpreter startup and import cost | `python -X importtime -I -B main.py` | harness only (never in the image CMD) | — |
| peak RSS | `ru_maxrss` (KiB on Linux) + cgroup `memory.peak` | product stderr + harness | none |
| allocations by site | `tracemalloc` snapshot in a separate dev entry point | dev only | not shipped |
| map / metadata footprint | `sys.getsizeof` walks + decoded-structure byte counts | dev harness on M4 | — |
| graph construction (build time) | wall + CPU of each Layer A step, logged | build logs (dev) | not charged by the scorer ("The build is not charged") |
| stdout bytes | `len(buffer)` before the write | product M10 guard | already required |
| `/tmp` usage | `du -sb /tmp` at exit (harness), plus the product writes nothing to /tmp | harness | — |
| process count | cgroup `pids.peak` | harness | — |

**Parallel execution overhead** is not applicable to the primary product, which is single-process (D-62). It is measured only for the optional XC variant: forked children CPU from `RUSAGE_CHILDREN`.

## 4. Storage measurements
| Item | Measurement | Limit |
| --- | --- | --- |
| submission repo size | `git count-objects -vH` on a fresh clone at the tagged commit + `du -sb` of the export | 20 MB at the submitted commit (S-186) |
| maps | bytes per artifact (MANIFEST) | part of the 20 MB |
| dependency footprint | `pip freeze` in the image, diffed against the kit `requirements.lock`; the product's own code imports only the stdlib (D-19) | no extra runtime packages beyond the kit's pinned set |
| image size | `docker image inspect --format '{{.Size}}'` | no official limit; recorded |
| build artifacts | the `__pycache__` from compileall | readable by nobody (S-186) |
| temporary files | none expected | /tmp 64 MB |

## 5. Profiling experiments (PLANNED)
| ID | Hypothesis | Input | Procedure | Metric | Acceptance | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| PH-01 (= X-04) | product CPU fits the budget | S30, SYN 60-commit and 90-commit batches | 5 runs, `x86-native-image` | container CPU µs median/max; per-phase CPU | median ≤ 0.2 s + 0.025 s × N | profile the top phase; lazy decode; drop work |
| PH-02 | startup dominates small batches | an empty batch (0 commits) | 5 runs | CPU of startup + init | recorded; it is the fixed cost | if > 0.15 s: trim imports (`-X importtime`) |
| PH-03 | memory fits | the 90-commit batch | 5 runs | peak RSS, cgroup memory.peak | ≤ 512 MB (P08 budget) and < 4 GB (official) | sharded maps |
| PH-04 | the CPU of an implementation change is real | before/after the change | 10 runs each, alternating | ΔCPU median with a bootstrap 95% CI | CI excludes 0 **and** output hash identical | treat as noise; revert if more complex |
| PH-05 | wall is not binding | the 90-commit batch | 5 runs | wall s | ≤ 60 s (practice limit 180 s, final 270 s) | investigate; the valve is the backstop |
| PH-06 | repo and image within limits | the export | sizes | bytes | repo ≤ 20 MB | shrink maps |
| PH-07 | the CPU noise floor | the same image, the same input | 20 runs | stdev of CPU | recorded; used as ε in 06 §4 | — |
| PH-08 | a worst-case commit cannot blow the budget | adversarial large patch (K-catalogue 11) | single run | per-commit CPU | < 2 s; the valve works | cap the work per commit |

## 6. Reproducible benchmark environment
- Pin the base image by digest (as the kit Dockerfile does).
- Pin runner OS and CPU model in the ledger (`lscpu` model name).
- Use `--cpus 2` as in the Makefile. Record the kernel version. Disable nothing that the grader might have, since we cannot know its settings.
- Run alternating A/B order to cancel drift. Use the median of ≥ 5 runs, and report the max.
- Record the commands verbatim in `REPRODUCTION_COMMAND` (14).
