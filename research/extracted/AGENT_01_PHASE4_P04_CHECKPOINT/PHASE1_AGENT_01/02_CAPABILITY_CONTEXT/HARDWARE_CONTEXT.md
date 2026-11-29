# HARDWARE CONTEXT — what was assumed, what was measured, what differs

## The three environments

| Environment | Spec | Used for |
|---|---|---|
| **Development (our sandbox)** | 2 vCPU, 3 GB RAM, x86-64 Linux, NAS-backed storage, no Docker | all measurements in this dossier |
| **Development (the team's machine)** | MacBook Pro M4 Pro, 24 GB unified memory, 512 GB, Apple Silicon | the real build host; **cross-platform Docker build required** |
| **Competition runtime** | Track A: 2 CPU, 4 GB, no network, 3 min per batch, uid `nobody`, read-only disk, 64 MB tmpfs, ≤256 processes · Track B: 8 pinned vCPU, 24 GB, no swap, 3 min · Track C: 1 CPU, 512 MB, 50 ms per observation | the thing that is actually scored |

## The three incompatibilities that matter

1. **Apple Silicon ≠ the scorer's x86-64.** sqlglot's own Makefile flags this:
   *"The scorer is linux/amd64, so on an Apple Silicon Mac `--platform` makes
   your local run match it."* Every local timing on the Mac is therefore
   **emulated** and must not be trusted as a performance number. Our track
   choice deliberately makes this **irrelevant**: the shipped Track A product
   performs no CPU-bound work, so emulation fidelity is a non-issue.
2. **Our sandbox (2 CPU / 3 GB) is smaller than the scorer's container.** This
   bit us once, concretely: `pytest -n 2` with `pytest-cov` **OOM-killed a
   worker** on the duckdb executor tests. The fix was one worker per test file.
   The same asymmetry is why the Track B timings in `ss_work/RESULTS.md` are
   explicitly labelled *lower bounds* for the scorer (≈4× the cores).
3. **NAS latency masquerades as CPU cost.** Measured here: 24 small gzip reads
   cost 1.45 s of JSON decoding — an artefact of network storage, not of the
   algorithm. On the scorer's local disk this is ~0.1 s. **Do not optimise for
   our filesystem.**

## Constraints recorded for the product

| Constraint | Consequence for the design |
|---|---|
| Track A: 20 MB repository | The shipped tree is **5.1 MB** (map 1.13 MB + symbols 0.73 MB + pinned source 3.5 MB + code). The map is committed rather than built at image-build time, because the build limit is 10 minutes and the coverage build takes ~36–40. |
| Track A: 3 min per batch, 2 CPUs | The product does no test execution and no network I/O; a 30-commit batch runs in **2.6 s wall / 1.8 s CPU**. |
| Track A: CPU seconds are **added to the score** | The runtime is a map lookup, not a computation; the map is split per file and loaded on demand so the runtime opens 1–3 files per commit instead of one 87 MB JSON. |
| Track A: `nobody`, read-only disk, 64 MB /tmp | The product writes nothing; all maps are read-only files inside the image. |
| No CUDA / no local model training | Nothing in the design needs one. The one place a model would help (predicting *which* covering test will fail) is exactly where the 300 s penalty forbids guessing — so it is deliberately absent. |
