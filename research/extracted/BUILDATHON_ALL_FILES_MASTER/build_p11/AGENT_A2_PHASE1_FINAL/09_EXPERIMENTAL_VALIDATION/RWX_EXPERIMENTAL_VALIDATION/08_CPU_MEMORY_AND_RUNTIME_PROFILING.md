# 08 — CPU, MEMORY AND RUNTIME PROFILING (VALIDATION STAGE H)

PROTOCOL: P09 | STAGE: H — Performance and resource profiling | OWNER: AG-7 (harness) with AG-2 (DAG)
STATUS: PLANNED. The official score adds container CPU (user+system, every process,
build excluded) to simulated seconds, and hard-caps the run at 2 cores / 4 GB /
3-min (4.5-min final) wall with a 64 MB tmpfs. Profiling is therefore score work, not
convenience work. Local MacBook measurements are never mixed with official-envelope
measurements (R-004, S031).

---

## 1. CPU instrumentation plan (P09 §11)

| What | How (Phase 2 tooling, dev-side only) | Product-side echo |
| --- | --- | --- |
| Total user/system CPU | container accounting: cgroup cpu.stat from `docker run` + host `docker stats --no-stream`; cross-checked with `/proc` inside image where available | none (read-only observation) |
| Process CPU of selector | time.process_time_ns() + resource.getrusage(RUSAGE_SELF) ru_utime/ru_stime deltas, logged to stderr at exit | stderr line (allowed; stdout stays pure) |
| Parallel execution overhead | currently N/A by design (single process, D-043); E-84 verifies single-process assumption and would quantify overhead IF multiprocessing is ever introduced | n/a |
| Graph construction cost | per-artifact load timers (A1–A8 mmap/parse) around M4 init | stderr stage timings |
| Selection computation cost | per-commit timers in M3–M7 (µs resolution) | stderr per-commit budget line (D-046 hooks) |
| Serialization cost | M9 timer + output byte count | stderr |

All timers are monotonic-clock deltas with µs resolution; every timer value is a
MEASUREMENT CANDIDATE only after E-79 runs — nothing is pre-filled.

## 2. Memory instrumentation plan

Peak resident memory: cgroup memory.peak + getrusage ru_maxrss; graph storage vs
metadata vs temporaries vs interpreter overhead broken out via targeted RSS probes
(after each load stage; tracemalloc on demand in dev builds only — tracemalloc itself
is not in the product image). Acceptance reference: D-046 allocation ≤ 200 MB RSS
(estimate), official cap 4 GB (4096m with memory-swap pinned — swap does not rescue a
breach, it voids nothing but thrashes CPU).

## 3. Storage audit plan

Final repository size ≤ 20 MB (git-tracked payload); artifacts A1–A8 ≤ ~11 MB total
(D-046); /tmp usage ≤ 64 MB tmpfs (E-31/R-07 stress); no build artifacts leak into the
runtime image layers that matter (image layer audit); temporary files counted and
cleaned. Verification: `git count-objects -v`, image `du` per layer, /tmp high-water
probe.

## 4. Execution-phase breakdown (the 7 phases, P09 §11)

startup → initialization → parsing → impact analysis → selection → scheduling →
serialization. Each phase gets: wall ms, CPU ms, allocations, and a per-commit
amortized view. Budget hooks per D-046: startup ≤ 1.5 s; per-commit analysis ≤ 0.25 s
average; wall ≤ 3.6 min practice / ≤ 4.5 min final with ≥ 20% margin; CPU ≤ 10 s
target / 20 s hard cap per batch.

## 5. Reproducible benchmark environments (P09 §11 mandate)

1. OFFICIAL envelope: Makefile RUN_FLAGS verbatim (--platform linux/amd64 --cpus 2
   --memory 4096m --memory-swap 4096m --pids-limit 256 --read-only --tmpfs
   /tmp:rw,size=64m --cap-drop ALL --security-opt no-new-privileges --user 65534:65534
   --env HOME=/tmp --network none) on an x86 CI runner (S031: amd64 ground truth).
2. DEV envelope: same flags on Apple Silicon via --platform emulation — behavior
   parity checked (E-25), TIMINGS NEVER COMPARED cross-platform.
3. Labeling-environment parity: requirements.lock + python:3.13-slim@sha256:e48f59...
   digest pin; sqlglot checkout on PYTHONPATH; SKIP_INTEGRATION=0 for any labeled run.
4. Every profiling ledger row records: host class, platform, container flags, image
   digest, corpus hash, command — making the row reproducible by construction (14_
   schema REPRODUCTION_COMMAND field).

## 6. Stage H ledger (all PLANNED)

| ID | Hypothesis | Procedure | Metrics | Acceptance | Failure condition | Compliance |
| --- | --- | --- | --- | --- | --- | --- |
| E-79 | CPU attribution is complete (Σ stages ≈ total within 5%) | instrument all 7 phases; run sample replay 3× | per-phase user+sys µs | attribution sum within 5% of cgroup total; unattributed < 5% | gap > 5% → hidden process/work found (e.g., interpreter startup, import side effects) | instrumentation is stderr-only |
| E-80 | Full-stack CPU fits budget | INTEGRAL on 40-commit-shaped synthetic batch; median of 3 on x86 CI | CPU s per batch | ≤ 10 s target; hard cap 20 s (E-16 lineage) | > 20 s → artifact downgrade ladder (14_/12 §7); > cap at final → revert to backup stack | CPU measured container-side, never local-only |
| E-81 | Memory fits limits | stress corpus run with RSS probes | peak RSS; breakdown | ≤ 200 MB (budget); never near 4 GB | breach → data-structure audit (DS register) | cgroup limits identical to official |
| E-82 | Storage fits limits | repo + image audit | repo bytes; artifact bytes; tmpfs peak | repo ≤ 20 MB; artifacts ≤ 11 MB; tmpfs ≤ 64 MB | breach → artifact compaction or repo cleanup | git-tracked only; no submodules/LFS (S009) |
| E-83 | Wall-clock fits deadline with margin | timed full runs ×3 per platform class | wall s per batch; phase breakdown | ≤ 3.6 min practice / ≤ 4.5 min final envelope test with ≥ 20% margin | margin < 20% → deadline watchdog retune (E-31/R-02) | deadline behavior validated under official flags |
| E-84 | Single-process assumption holds | process-tree observation during run | process count, threads | ≤ 2 processes at all times (python + container init) | more → D-043 violated → architecture deviation logged | pids-limit 256 headroom documented |
| E-85 | Cross-platform mixing is prevented | same corpus on Apple-Silicon dev vs x86 CI | timing pairs, behavior digests | behavior identical; timings reported per-platform-class only; no cross-platform deltas in any ledger row | any cross-platform timing comparison found in ledger → row invalidated | enforces R-004/S031 discipline |

## 7. Outputs feeding later stages

- CPU per-stage attribution → ablation cost table (06_ §3) and THRIFT downgrade ladder.
- Memory/storage proofs → GATE 1/GATE 5 evidence (12_).
- Platform-class discipline → every comparative claim in Stages E/F/G is same-platform.

STATUS: Stage H PLANNED. Every budget number cited is an ALLOCATION (D-046), not a
measurement; E-79..E-85 exist to test them.
