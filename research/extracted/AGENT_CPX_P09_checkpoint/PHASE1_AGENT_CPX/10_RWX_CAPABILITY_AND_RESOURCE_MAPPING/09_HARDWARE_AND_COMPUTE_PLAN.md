# 09 — Hardware and Compute Plan

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC

## Inputs
| Item | Value | Class |
| --- | --- | --- |
| Team Mac | MacBook Pro M4 Pro, 24 GB unified memory, 512 GB SSD, arm64, no CUDA | supplied by the team (not inspected) |
| Core count of that Mac | M4 Pro ships in more than one core configuration. **Exact count UNKNOWN.** | UNKNOWN; team to confirm with `sysctl -n hw.ncpu` |
| Scorer | linux/amd64. Run: no network, 2 cores, 4 GB, RO disk, 64 MB /tmp, user nobody, ≤ 256 procs, 3 min batch (4.5 min final). Build: network, 4 cores, 8 GB, 10 min. | VERIFIED FACT (08/07) |
| My sandbox | x86_64 Linux, 2 vCPU, ~7.8 GB, 13 GB free, Python 3.14.8, **no Docker** | VERIFIED (E-P4-0) |
| Labelling base image | `python:3.13-slim@sha256:e48f59…` + `requirements.lock` (pytest 9.2.0, pytest-timeout 2.4.0, pytest-xdist 3.8.0, duckdb 2.0.0, pandas 3.1.1, numpy 2.5.5 …) | VERIFIED FACT (08/07) |

## Key constraint: emulation is for correctness, not for timing
- Docker documents that QEMU emulation "can be much slower than native builds, especially for compute-heavy tasks" (S-080).
- Docker VMM "does not currently support Rosetta, so emulation of amd64 architectures is slow" (S-079).
- Rosetta acceleration exists only with the Apple Virtualization framework VMM (S-081).
- **Decision (D-23):** the Mac answers "is stdout correct and identical under the scorer's limits". **Native x86** answers "how much CPU does the container use". The score's test seconds come from the recorded durations in `tests.json` (S-003), so they do not depend on our hardware at all.

## Resource budget on the Mac (PLAN, adjust after the first hour)
| Consumer | CPU | Memory | Disk | Notes |
| --- | --- | --- | --- | --- |
| macOS + IDE + browser | — | ~6 GB | — | ESTIMATE |
| Harness processes (Claude Code CLI and ≤ 6 subagents) | low; models run in the cloud | ~1–2 GB total | small | subagent work is API-bound, not local-CPU-bound (S-076: subagents are separate model contexts). Local load comes from the commands they run. |
| Docker Desktop VM | cap at (cores − 2) | **10 GB** (default would be 50 % of host = 12 GB, S-081) | cap 40 GB | ≥ 8 GB needed to mirror the official build limit |
| Labelling runs (pytest-xdist inside the container or natively) | most cores | ~3–4 GB | /tmp trees ~18 MB each (08/07: tracked tree 17.7 MB) | the dominant local workload |
| Repos, corpus, maps, logs | — | — | < 5 GB | — |

**Concurrent agents:** up to 6 subagents + orchestrator (04) is feasible, because their compute is remote. The local bottleneck is **labelling CPU**. Only **one labelling job at a time** may run (A6 owns it), so timing noise from contention does not leak into other agents' measurements.

## Labelling throughput (ESTIMATE, to be measured in hour 1)
- Facts: full suite single-process ≈ 103 s in the sandbox; under coverage ≈ 219 s (08/07, pre-P01 IR-010, Py 3.14).
- Estimate: 200 mutants × ~103 s CPU ≈ 5.7 CPU-hours. With N parallel workers this is ≈ 5.7 h ÷ N wall, plus emulation overhead if run as amd64.
- **Plan:** label **natively on arm64**: python:3.13 arm64 image or a native 3.13 venv with the same lockfile. Then **re-label a 10 % stratified sample as linux/amd64** on x86 (CI runner) to confirm the outcomes agree (**E-P4-8**). The native wheels (duckdb, numpy, pandas) are the main place where arm64 and amd64 could disagree (INFERENCE).
- Fallback if E-P4-8 finds disagreement: label on the x86 runner only, and cut the corpus size to what fits.

## Native x86 options
| Option | Spec | Use | Class |
| --- | --- | --- | --- |
| GitHub Actions `ubuntu-latest` | x64, 4 CPU, 16 GB, 14 GB SSD (S-092) | build the image from nothing (like the scorer), run with `--cpus 2 --memory 4g --network none --read-only --tmpfs /tmp:size=64m --user nobody`, measure container CPU, re-label the sample | PUBLICLY AVAILABLE; minutes/quota for the team's account UNVERIFIED. Use a **private** repo until the planned publish time (R-18). |
| My sandbox | x86_64, 2 vCPU, no Docker | Python-level CPU microbenchmarks of the selector on Py 3.14 (indicative only: not 3.13, not the image) | VERIFIED AVAILABLE |
| Cloud VM (any x86) | — | only if Actions is unavailable | UNTESTED; costs unknown |

## Image footprint and build
- Product image = the official base + selector (stdlib) + maps (≤ 20 MB repo limit; 08/07). sqlglot is not needed at run time unless dynamic verification (E-P3-3, D-17) is adopted. In that case, copy the pinned tree at build time (allowed: the build may clone sqlglot at eb11aec).
- Build must run "from nothing" within 10 min on 4 cores (08/07). With committed maps, the build is a copy step (B-b, 08/07 §7.2).
- Repro rules: pin the base image by digest; `--platform linux/amd64`; no network at run; `PYTHONDONTWRITEBYTECODE=1` or precompiled bytecode (08/07 §7.3, HYPOTHESIS to measure).

## Reproducibility checklist (Phase 2)
1. `docker buildx build --platform linux/amd64` on the Mac and in CI → identical file list and map hashes.
2. Same stdout for every corpus commit across Mac-emulated, CI-native and 5 repeated runs (D-17 determinism).
3. CPU per commit measured only on CI-native x86, reported as median of 5.
4. Map rebuild from scratch → byte-identical (E-P4-1 method).

## What not to do
- Do not quote Mac-emulated timings as score estimates.
- Do not run labelling in parallel with timing measurements.
- Do not train or run local LLMs (no CUDA, and no product need).
