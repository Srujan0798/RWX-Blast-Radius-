# Phase 2 — environment setup

## Machine and environment distinction

Development machine: MacBook Pro, Apple M4 Pro, 24 GB unified memory, 512 GB storage. Use this for editing, tests and local analysis. The official build/runtime image is separate and must be treated as authoritative. Do not assume CUDA or Linux/amd64 parity from native macOS execution.

## Verified vs proposed

- **Documented by official challenge:** Docker-based execution, `make sample`, Python 3.9+ mentioned by challenge materials, build and runtime resource limits recorded in the official sourcebook.
- **Must inspect in starter before fixing:** exact Python version, Docker base image/architecture, dependency versions, Makefile targets, environment variables, default entrypoint, build cache, evaluator interface and mounted paths.
- **Proposed:** Docker Desktop or another Docker-compatible runtime supporting Linux/amd64 emulation on Apple Silicon; pin all dependencies; use a Python virtual environment only for local analysis, but reproduce the exact official container before scoring.

## Required software

1. Git.
2. Docker engine/desktop with `linux/amd64` build/run support.
3. Python version exactly matching starter `Dockerfile` / project configuration (do not infer a minor version from `3.9+`).
4. `make` and standard build utilities as required by the starter.
5. Hash tools (`shasum -a 256` or `sha256sum`) and a JSON validator.
6. Optional local IDE; no required IDE plugin.

## First actions

- Create a new clean working directory and preserve original starter archive hash.
- Extract starter without editing; inspect `README*`, `SCORING.md`, `Dockerfile*`, `Makefile`, source entrypoint, requirements/lock files, `/data` samples and test assets.
- Use explicit Docker platform matching official image, if starter indicates amd64.
- Store raw stdout, stderr, exit code, image digest, Git SHA, wall time, CPU and memory measurements under an experiment directory outside product context.

## Commands

| Command | Status | Purpose |
|---|---|---|
| `make sample` | Documented on challenge page; confirm target in starter | Official sample path |
| `docker build --platform linux/amd64 -t rwx-a1:baseline .` | Proposed; inspect Dockerfile/build context first | Reproduce target architecture |
| `docker run --rm --platform linux/amd64 rwx-a1:baseline` | Proposed placeholder only; replace with actual documented runtime command | Local image smoke run |
| `python -m pytest` | Proposed only if starter/test config requires it | Unit tests outside the scored runtime |
| `shasum -a 256 <file>` | Standard host utility | Capture immutable source hashes |

Do not execute placeholder Docker commands until the starter's entrypoint, volumes and environment are known. Do not invent required environment variables.
