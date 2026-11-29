# 06 — RUNTIME AND PACKAGING MATRIX (A1 LANE DEPTH)

P02 FILE 06 | AGENT A1 | 2026-11-21 | Every value traceable; kit Makefile/Dockerfile/README are verbatim evidence.

## 1. Execution envelopes side by side

| Dimension | RWX Blast Radius | Shopping Sessions | Mech Royale |
| --- | --- | --- | --- |
| Arch | linux/amd64 | linux/amd64 (mandated) | linux/amd64 |
| Build: CPU/RAM/time | 4 cores / 8 GB / 10 min | (not stated) / (not stated) / 10 min | (not stated) / (not stated) / 10 min |
| Build: network | ON, registries-only (PyPI, npm, Docker Hub, GitHub releases at fixed tag, sqlglot pinned) | ON, 10 min | ON, 10 min, "pin versions because finalists are rebuilt" |
| Run: CPU | 2 cores (--cpus 2) | 8 pinned vCPUs (hyperthreads), NCPU=8 | 1 core (--cpus 1) |
| Run: RAM | 4 GB (--memory 4096m --memory-swap 4096m => no swap) | 24 GB (MEM_GB=24), no swap | 512 MB (--memory 512m), no swap |
| Run: time budget | 3 min whole batch; final 4.5 min | per final run 3 min CLIFF; practice <=5 min and <=2x baseline | 8:00 match; 50 ms per decision |
| Run: network | none (--network none) | none | none (--network none) |
| User | nobody, uid 65534, HOME=/tmp, cap-drop ALL, no-new-privileges | uid 1000 | uid 65534, no capabilities |
| Filesystem | read-only disk; /tmp 64 MB empty tmpfs | /data ro; /scratch writable; /output writable; /scratch+/output <=50 GB; root ro except /tmp 64 MB | read-only; /tmp 64 MB tmpfs; /arena ro |
| Process cap | 256 (--pids-limit 256) | 4,096 processes+threads | 128 processes+threads |
| Output caps | stdout <=2 MB total; stderr free | stdout <=50 MB; Parquet to /output | <=64 KiB per action line; stderr free |
| Repo/image size | repo <=20 MB; no submodules/LFS | image <=8 GB | repo <=20 MB |

Sources: S002 L29-L33; S005 kit Makefile RUN_FLAGS (verbatim flags above for RWX); S003 env/constraints; S007 §3 + check.py docker flags for MR.

## 2. Packaging rules per track

| Rule | RWX | Shopping | Mech |
| --- | --- | --- | --- |
| Submission artifact | public GitHub repo URL + commit hash | public GitHub repo URL + commit hash | public GitHub repo URL + commit hash |
| Dockerfile at repo top | required | required | required (copy python/ or ts/ contents to repo root) |
| Rebuild policy | EVERY submission built from nothing; final rebuilds every image after cutoff | rebuilt for final (chosen commit) | built per submission; finalists rebuilt |
| Starter assets | blast-radius-sample.tar.gz (downloaded+archived: S009) | starter-pyspark/duckdb/polars.zip + dev-answer.zip + generator.zip (NOT downloaded yet) | mechfight-kit.tar.gz (protocol.md archived: S007; kit itself NOT downloaded yet) |
| Local scorer | score.py + make sample (exact simulated seconds; CPU not measured locally) | make check-dev + dev-answer expected outputs | check/check.py (conformance only, not a simulation) |

## 3. Feasibility notes from A1 (INFERENCE, tagged)

- F-1: RWX is the ONLY track where our own compute is literally subtracted from the score (CPU microseconds of every process, start to exit, build excluded). Product-time algorithm choice must be CPU-cheap; expensive inference belongs in build-time map generation.
- F-2: Shopping is the only track with WRITABLE scratch (50 GB) and 8 cores: parallelism and spilling are legal levers; 24 GB RAM allows full-materialization strategies on 60M rows only with care (60M x row width; pandas will not fit; columnar/streaming required).
- F-3: Mech's 512 MB + 128 procs + 50 ms is the tightest envelope; no heavyweight models; torch-class frameworks are implausible in 512 MB with 1 CPU — small/heuristic policy or precomputed tables (verify feasibility arithmetic in P07/P09).
- F-4: All three mandate linux/amd64; our dev box is Apple Silicon. The RWX kit itself ships --platform linux/amd64 in its Makefile — official acknowledgment that local builds must target the scorer arch. Docker desktop on Apple Silicon emulates amd64 (qemu) for build/run; acceptable for CORRECTNESS, NOT for absolute timing claims.
- F-5: RWX environment pinning: the official Dockerfile pins python:3.13-slim by digest "the image we labeled every commit in... keep it if your image runs them" — any run-time test execution or import probing must match that Python/SQLite to label correctly.

## 4. Deviation risks (packaging-level rejections)

| Track | Rejection triggers (verbatim-sourced) |
| --- | --- |
| RWX | broken rule / crash / timeout / memory overrun / failed build (rejected "with the reason"); stdout pollution (>2 MB or non-JSON lines); >8 non-empty workers; duplicate tests; unknown tests; missing commit lines; non-UTF-8 stdout; BOM-led lines; NaN/Infinity literals |
| Shopping | failed build; dev-set correctness failure; practice run >5 min or >2x baseline (practice cap); final run >3 min = NO FINAL SCORE (not a rejection — a zero) |
| Mech | failed build or failed check.py (rejected with reason); protocol violations (bad lines ignored but >2% late ticks fail check); crash in match = scored as sitting target, NOT rejected |
