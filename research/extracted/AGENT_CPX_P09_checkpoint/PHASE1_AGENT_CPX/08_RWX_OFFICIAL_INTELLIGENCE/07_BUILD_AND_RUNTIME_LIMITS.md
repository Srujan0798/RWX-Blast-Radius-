# 07 — Build and Runtime Limits and Their Implications

## 7.1 Limits (CROSS-VERIFIED, S-002 + S-004)

| Phase | Limit | Value |
| --- | --- | --- |
| Build | network | yes, but downloads only from PyPI, npm, Docker Hub, GitHub releases at a fixed tag, sqlglot at eb11aec; nothing team-controlled |
| Build | resources | 4 cores, 8 GB, 10 min |
| Build | charged? | no ("The build is not charged") |
| Build | allowed work | clone sqlglot at the pinned commit, install it, run its tests to make coverage or import maps |
| Build | rebuild | "Every submission is built from nothing"; the final rebuilds every image after the cutoff |
| Repo | size | ≤ 20 MB; no submodules, no LFS |
| Run | resources | no network, 2 cores, 4 GB |
| Run | wall clock | 3 min per batch (practice ≈ 40 commits); 4.5 min in the final (≈ 1.5× commits) |
| Run | filesystem | read-only disk; `/tmp` empty, 64 MB |
| Run | identity | user `nobody`, `HOME=/tmp`, ≤ 256 processes |
| Run | stdout | ≤ 2 MB, answers only |
| Platform | scorer | linux/amd64 |

Base image used for labelling: the kit `Dockerfile` starts from `python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90`; `requirements.lock` pins pytest 9.2.0, pytest-timeout 2.4.0, pytest-xdist 3.8.0, duckdb 2.0.0, pandas 3.1.1, numpy 2.5.5, setuptools 84.2.1, mypy 2.4.1 and others (VERIFIED FACT, kit files read in pre-P01).

## 7.2 Build strategy implications (INFERENCE)

| Option | Pro | Con | Verdict |
| --- | --- | --- | --- |
| B-a: compute coverage during `docker build` | maps always match the image | full suite under coverage took 219 s in my sandbox (EXPERIMENTALLY VALIDATED, sandbox-py3.14; IR-010); on 4 cores it fits in 10 min, but it is slow for every submission, and executor tests need `SKIP_INTEGRATION=0` plus duckdb/pandas; nondeterminism risk at rebuild time | possible, not preferred |
| B-b: compute maps offline, commit them as plain files, build only copies them | build in seconds (track page recommends: "A map you make once and commit builds in seconds"); deterministic final rebuild | maps must be generated in the labelled env (amd64, lockfile); must fit in 20 MB | **preferred** |
| B-c: hybrid (commit maps plus a build-time sanity check that hashes the sqlglot checkout) | detects drift | a few seconds of build | recommended add-on |

Size check: my pre-P01 raw coverage DB was 7.4 MB. A compact line → test-bitset map (1620 tests ≈ 203 bytes per line, sparse in practice) is expected to be well under 20 MB. HYPOTHESIS until measured in P09.

## 7.3 Run-time implications
1. **CPU is score.** Measured CPU floor in my sandbox (`tools/cpu_floor.txt`, EXPERIMENTALLY VALIDATED, sandbox-py3.14.8, not the official image): bare Python 12 ms, `import sqlglot` 112 ms, `import pytest` 143 ms. A pure-Python selector that does not import sqlglot can plausibly keep total CPU well under 1 s per batch. Importing sqlglot (e.g. to parse SQL fixtures semantically) costs ~0.1 s per process. Running tests at run time costs their full CPU.
2. **Wall clock:** 3 min for ≈ 40 commits gives ~4.5 s per commit. Running candidate tests at run time is therefore only feasible for a small subset. Running the full suite even once (103 s recorded, single process) uses most of the budget.
3. **Read-only disk:** maps must be loaded from the image (any path readable by `nobody`). Applying a patch to sqlglot for dynamic checks must happen in `/tmp` (64 MB). Measured with `git archive` at eb11aec (VERIFIED FACT): whole tracked tree 17.7 MB, `sqlglot/` + `tests/` 12.2 MB, `sqlglot/` alone 3.3 MB. A patched copy of the package (plus only the needed test files, or symlinks to the read-only originals) fits easily in 64 MB. A full-tree copy fits once but leaves little room for pytest caches.
4. **Permissions:** `chmod -R a+rX` on all shipped maps; build as root, run as `nobody` (RQ-24).
5. **Processes ≤ 256:** pytest-xdist with ≤ 2 workers is the most that is useful on 2 cores.
6. **Python bytecode caching:** the disk is read-only and `HOME=/tmp`, so `__pycache__` writes fail silently or go nowhere. Set `PYTHONDONTWRITEBYTECODE=1` or precompile at build (`python -m compileall`) to cut import CPU. HYPOTHESIS, measure in P09.
7. **Determinism:** no randomness and no time-based budgets in the selection; otherwise the 3 runs can differ in simulated cost (02 §2).
8. **Apple Silicon dev machine:** build and test with `--platform linux/amd64` (RQ-37). Timings under emulation are not representative; use them for correctness only (P01 R-04).

## 7.4 Container contract (INFERENCE from S-004 "How your image runs")
The image's default command is what the scorer runs, and its stdout is the answer. The kit's `Dockerfile` and `selector.py` show the reference entrypoint; they were read in pre-P01 and are not modified or executed in P02.
