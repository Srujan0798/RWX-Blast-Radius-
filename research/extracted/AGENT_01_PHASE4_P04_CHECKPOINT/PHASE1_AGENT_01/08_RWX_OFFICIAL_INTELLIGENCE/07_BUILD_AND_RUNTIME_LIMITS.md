# 07 — BUILD AND RUNTIME LIMITS

**Class: VERIFIED FACT** for the limits; **CROSS-VERIFIED** for our measured
fit.

## 7.1 Build

| Constraint | Value | Consequence for us |
|---|---|---|
| CPUs / RAM | 4 / 8 GB | ample — the constraint is time, not memory |
| **Time** | **10 minutes** | **decisive**: our coverage build takes 36–40 min, so the map is **committed, not built** |
| Network | allowed, from public registries, GitHub releases at a fixed tag, and sqlglot @ `eb11aec` | we depend on nothing outside the pinned commit |
| Everything else | **not allowed** — "Nothing from an address your team controls, because the final rebuilds every image after the cutoff." | our image depends only on `python:3.13-slim` and our own files |
| Repo | ≤ 20 MB, no submodules, no LFS | our tree is **5.1 MB** |
| Reproducibility | "the final rebuilds every image after the cutoff" | we **pin the base image by digest**, exactly as the starter does: `python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90` |

**The decisive build-time decision:** *"Every submission is built from nothing,
so a build that runs sqlglot's tests takes minutes each time you submit. A
map you make once and commit builds in seconds."* The organisers tell us the
right answer themselves. Our Dockerfile therefore **clones nothing and installs
nothing** — it copies `app/` and runs `python /app/selector.py`.

## 7.2 Runtime

| Constraint | Value | Consequence for us |
|---|---|---|
| CPUs / RAM | 2 / 4 GB | trivial for a map lookup |
| **Time** | **3 min** practice / **4.5 min** final | our batch runs in **2.6 s wall** — 0.15 % of the limit |
| Network | **none** | nothing in our product opens a socket |
| User | `nobody` (65534) | our files are world-readable; we write nothing |
| `HOME` | `/tmp` | we never write to `$HOME` |
| Disk | read-only | we never write to disk; `/tmp` is untouched |
| `/tmp` | empty, 64 MB | unused |
| Processes | ≤ 256 | we run **one** process |
| stdout | ≤ 2 MB | our 60-commit output is ~8 KB |
| stderr | logs allowed | all diagnostics go to stderr |

**The starter's own `Makefile` is the reference harness** — it runs the image
under exactly these flags:

```
--rm --platform linux/amd64 --network none --cpus 2 --memory 4096m --memory-swap 4096m
--pids-limit 256 --read-only --tmpfs /tmp:rw,size=64m,mode=1777 --cap-drop ALL
--security-opt no-new-privileges --user 65534:65534 --env HOME=/tmp
```

Our acceptance gate runs the product under **these exact flags**.

## 7.3 CPU efficiency is a scored quantity

SCORING.md: *"CPU time is what every process in your container used, user and
system together, from start to exit… The build is not charged."* So our
container's CPU is added to the score.

| Decision | Effect |
|---|---|
| Do not run tests, do not import sqlglot, do not do computation | the only work is a map lookup |
| Do not parse an 87 MB JSON at startup | split the line map **one file per source file** and load only the 1–3 files a patch touches |
| Precompute `reader → tests` at build time | the class-scope path opens no foreign line map |
| Keep the container to one process | no multiprocess overhead |
| **Measured** | 30 commits in **2.6 s wall / 1.8 s CPU** — **0.6 %** of the 317.8 s scaled score |

**Before the split:** 3.2 s CPU. **After:** 1.8 s. A 1.4 s saving is 0.4 %
of the score — small, but the 1-second final tie band is 0.3 %, so one CPU
second is about one tie-band width. **CPU time is not free.**

## 7.4 The platform gap, stated honestly

Our measurements ran on a 2-CPU / 3 GB Linux sandbox with NAS-backed storage;
the team's dev machine is an Apple Silicon MacBook; the scorer is `linux/amd64`
on Intel Xeon. Three consequences:

1. **Never trust a Mac timing.** sqlglot's own Makefile flags it: *"The
   scorer is linux/amd64, so on an Apple Silicon Mac `--platform` makes your
   local run match it."* Emulated timing is not a performance number.
2. **Our 3 GB sandbox OOM-killed a coverage worker** running duckdb's TPC-H
   executor tests under `pytest -n 2`. One worker per test file is slower but
   survives; this is a *sandbox* constraint, not the scorer's (24 GB).
3. **NAS latency masquerades as CPU cost.** Measured: 24 small gzip reads
   cost 1.45 s of JSON decoding — an artefact of network storage. On the
   scorer's local disk this is ≈0.1 s. **Do not optimise for our filesystem.**

## 7.5 Multiprocess and threading — the one place we almost shipped a bug

The starter's partitioner is about *test assignment across workers*, not about
our own processes. Our product is single-process by design.

But the **measurement** environment needed care: sqlglot's fixture tests use a
spawned `ProcessPoolExecutor`, and the child processes are invisible to the
parent's coverage. Building the map with an in-process pool fixed the
attribution and **changed the tests' semantics** (measured: `test_simplify`
fails with 651 subtests on the real pool, passes in-process). The pool effect
is therefore re-injected explicitly — see `05_FAILURE_SEMANTICS.md` §5.3 and
RISK R2.
