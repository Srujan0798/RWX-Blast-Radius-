# 07 — BUILD AND RUNTIME LIMITS (REVERSE-ENGINEERED)

P02 v2.0 FILE 07 | AGENT A1 | 2026-11-21 | Sources: S002 L29-L33 (verbatim), kit Makefile/Dockerfile/README (retained evidence), S005.

## The two-phase execution model (exact, with docker flags from the official kit)

BUILD (per submission, from nothing): network ON; 4 cores; 8 GB RAM; 10 minutes; downloads
restricted to PyPI/npm/Docker Hub, fixed-tag GitHub releases, sqlglot at eb11aec.
Explicitly sanctioned build-time work: clone sqlglot, install it, RUN ITS TESTS to
produce coverage/import maps. A test-running build costs minutes per submission; a
map-committed build runs in seconds. [S002 L30-L31]

RUN (per scored submission; x3): --platform linux/amd64 --network none --cpus 2
--memory 4096m --memory-swap 4096m --pids-limit 256 --read-only --tmpfs
/tmp:rw,size=64m,mode=1777 --cap-drop ALL --security-opt no-new-privileges --user
65534:65534 --env HOME=/tmp; batch wall budget 3 minutes (final 4.5); stdout <= 2 MB.
[kit Makefile RUN_FLAGS — these flags are the scorer's own; S002 L32-L33 agrees]

## Engineering implications (analysis, not product)

1. Reproducible builds: every submission rebuilds from nothing, and finals rebuild ALL
   images after the cutoff. Dependency pinning is mandatory (requirements.lock shipped in
   the kit; base image pinned BY DIGEST — python:3.13-slim@sha256:e48f59..., the image
   "we labeled every commit in"). Any unpinned float can silently change behavior between
   practice and final rebuild.
2. CPU efficiency at run time is SCORE, not comfort: every process's user+system CPU from
   start to exit is charged per microsecond. Implications: avoid spawning many selector
   processes (the 2-core limit already caps parallelism; 256-process headroom is not an
   invitation); prefer single-process, low-overhead runtimes for the selector; move all
   heavy analysis to build time where CPU is free; startup cost (interpreter boot,
   map loading) is charged — favor compact maps and lazy loading of only-needed sections.
3. Memory management: 4 GB with memory-swap=memory (NO swap) — an OOM kills the run
   (memory limit overrun = rejection). Maps for 1,620 tests x 58 files are tiny (KB-MB
   scale); the risk is only from importing heavyweight frameworks needlessly.
4. Filesystem: read-only disk; /tmp is an EMPTY 64 MB tmpfs per run; HOME=/tmp. Any
   scratch work must fit 64 MB and cannot persist across the 3 runs (each run starts
   empty — determinism is structurally enforced).
5. Multiprocess overhead: allowed (<= 256 processes) but each child's CPU counts.
   Parallelizing selector-side analysis buys wall-time, not score; wall-time matters
   only vs the 3-minute budget. Net: parallelize ONLY if the batch risks the wall clock.
6. Build-time precomputation is the free-compute haven: coverage instrumentation runs,
   import-graph extraction, map compression — all before the chargeable phase. The
   10-minute build ceiling bounds it (a build that runs sqlglot's full 103 s suite
   fits easily; heavier instrumentation needs care).
7. Runtime initialization: charged. Keep the run-time critical path minimal: read
   patches, consult maps, emit lines. Anything heavier must justify its CPU microseconds
   in saved test-seconds.
8. Cross-architecture: the scorer is linux/amd64; development happens on Apple Silicon.
   The kit itself ships --platform linux/amd64 in make build — official acknowledgment
   that local builds must target amd64 (Docker emulation is fine for correctness;
   absolute timing claims must come from official scorers/practice feedback only).
9. stdout hygiene under validation: JSON lines only; libraries must not print to stdout;
   a single stray print can reject the run (rejections burn hourly slots).
10. 3-run variance: each scored submission runs 3x on (possibly) different fleet hosts;
    all three must be valid; the middle counts. Non-deterministic runtimes (timing-based
    heuristics, thread races) are pure downside: they add validity risk without adding
    information.
