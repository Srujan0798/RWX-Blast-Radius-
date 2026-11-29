# 09 — HARDWARE AND COMPUTE PLAN

**Full document (seat A5): `/workspace/verify/hardware_compute_plan.md` (43 KB)**.

## 9.1 The four machines, and the one that matters

| Machine | Spec | Role | Trust its timings? |
|---|---|---|---|
| **The scorer's container** | linux/amd64, 2 CPU, 4 GB, no network, 3 min (4.5 final) | **the only one that counts** | — |
| The team's **MacBook Pro M4 Pro** | 24 GB unified, 512 GB, Apple Silicon | development, the map build, the image build | **no — amd64 runs are emulated** |
| Our **measurement sandbox** | 2 vCPU, 3 GB, Linux amd64, NAS storage, **no Docker** | where all our numbers were taken | for *functional* checks yes; for *timing*, pessimistic (NAS latency) |
| A remote **amd64** builder | — | fallback for the image build | yes |

## 9.2 The reframing that changes the plan

> **We do not ship an image; we ship a repository.** The organisers rebuild our
> image after the cut-off, so what we must deliver is a `Dockerfile` plus a
> public repo — and the Dockerfile must be **copy-only**: no `pip install`, no
> `RUN pytest`, no map regeneration. Ours already is.

## 9.3 The three Apple-Silicon mechanisms, and their costs

| Mechanism | Use it for | Cost |
|---|---|---|
| **Docker Desktop** (GUI) | everything | simplest; heaviest on 24 GB |
| **Colima** (CLI, recommended for 24 GB) | everything | lighter; `--vz-rosetta` speeds up amd64 emulation if Rosetta 2 is installed |
| **A remote amd64 builder** | the final amd64 image, if local emulation is painful | no local CPU cost; needs a host |

## 9.4 The emulation trap — the single most important caveat in this file

**Local CPU seconds under emulation are an UPPER BOUND, not an estimate of
what the scorer will see.** Our product's CPU is ~1.8 s here; under QEMU it
will read higher; on the real amd64 scorer it will be lower. **⇒ Do not tune
against an emulated CPU number. Tune against a real amd64 measurement** (the
remote builder, or CI), and keep the product's CPU low *by construction*
(no computation, lazy per-file map loading, a committed model).

**Our product is, fortunately, almost immune to this**: it performs no
computation, so emulation changes nothing about its behaviour — only the
measurement of it.

## 9.5 The resource budget for the M4 Pro

| Resource | Allocation | Note |
|---|---|---|
| **24 GB unified memory** | the map build alone may use ~8–12 GB | **one worker per test file** — we proved `-n 2` OOM-kills a worker at 3 GB; do not raise the agent count while a build runs |
| **CPU** | the map build is the long pole (36–40 min on 2 cores) | run it **unattended** and do the other lanes in parallel — but cap the agent fleet so the build is not starved |
| **512 GB disk** | the sqlglot clone + the coverage file (6.8 MB) + the Docker image + the 20 MB repo | no pressure |
| **Docker** | the image is ~30 MB (python:3.13-slim + our 5.4 MB of maps) | far below any limit |

## 9.6 A critical unverified item A5 raised: **Python 3.11 vs 3.13**

Our coverage map was built on **CPython 3.11.2**; the product's base image
(and, presumably, the organiser's labelling environment) is
**`python:3.13-slim` (3.13.18)**. sqlglot's own version gate is trivial
(`sqlglot/helper.py:38`, used once at `sqlglot/executor/env.py:255` with a
`>= (3, 8)` test that is true on both) — but the **executed-line set** can
still differ between interpreter versions, and a wrong map is a wrong
selection, which is a miss.

**⇒ ACTION (highest priority): rebuild the coverage map under CPython 3.13
and diff it against the 3.11 map.**

---

### 9.6a RESOLVED — the 3.11 map is the RIGHT one, and following the "rebuild
in 3.13" recommendation would have cost us 6 misses

**This is the most important measurement in P04. It was executed, and it
overturns the recommendation above.**

| | CPython **3.11.2** (our shipped map) | CPython **3.13.15** |
|---|---|---|
| Suite result | **1620 passed, 1 skipped** | **1621 passed, 0 skipped** |
| Coverage edges (test → line) | 2 551 597 | 2 524 991 |
| Map built from it, **scored by the official scorer** | **176.732 s — 0 misses** | **1891.546 s — 6 misses** |

**The organisers' own `tests.json` is the fingerprint of their labelling
environment:**

> `tests.json` lists exactly **1620** numbered tests and names
> `tests/dialects/test_sqlite.py::TestSQLite::test_variadic_iif_execution`
> in **`skipped`**.

- Under **3.11** that test **is skipped** (the bundled sqlite3 predates
  variadic IIF) → **1620 + 1 skipped**, matching `tests.json` exactly.
- Under **3.13** it **runs and passes** (newer bundled sqlite3) → 1621 + 0
  skipped, which `tests.json` would have had to reflect. It does not.

**⇒ The organisers' labelling environment behaves like 3.11, exactly like
ours. Our map is built in the right environment. The 3.13 map is wrong for
our purposes, and the edge diff proves it is not a trivial difference:
33 604 edges differ (1.3 %), of which 1 069 belong to the test that only
runs under 3.13 and the rest are concentrated in `parser.py` (10 999),
`generator.py` (6 988), `tokenizer_core.py` (1 862) and `expressions/core.py`
(1 662) — the interpreter's own tracing behaviour.**

**Two consequences that change the plan:**

1. **Do NOT rebuild the map on 3.13.** The earlier recommendation to do so is
   **withdrawn**: it would have replaced a 0-miss map with a 6-miss one — a
   **1 800 s** regression on the sample set.
2. **The container's Python version is irrelevant to correctness.** The
   starter's `python:3.13-slim` is the *packaging* environment for **our
   program**, which never runs a test — it only reads `tests.json` and emits
   selections. The *labelling* environment (where "which tests fail" is
   decided) is a different machine, and `tests.json` tells us it behaves
   like 3.11.

**The transferable rule, and it is a good one:**

> **The organisers' `tests.json` is a fingerprint of their labelling
> environment. Read it before you choose the interpreter you build your map
> under.** We happened to build on 3.11 and got it right; had we "modernised"
> to match the starter image, we would have lost 1 800 s.
>
> **Generalised:** when a published artefact enumerates a set that a runtime
> would produce, treat that set as evidence about the runtime, and check it
> before optimising anything.

## 9.7 The ordered plan on the M4 Pro

| Step | Action | Gate |
|---|---|---|
| 0 | `sysctl` inventory; install Docker Desktop or Colima; `docker buildx ls` shows a `docker-container` builder | a builder exists |
| 1 | create a builder and **pin the base image by digest** (`python:3.13-slim@sha256:e48f59cd…`, the digest the starter already pins) | the digest resolves |
| 2 | build the **native arm64 mirror** — the fast functional truth loop | it runs |
| 3 | build the **amd64 image** (the artefact under test) | it builds in < 60 s (UNTESTED) |
| 4 | functional verification under the exact scorer contract (`--network none --cpus 2 --memory 4096m --pids-limit 256 --read-only --tmpfs /tmp:rw,size=64m --user 65534:65534 --env HOME=/tmp`) | `make sample` → **0 misses**; `make check` → "format ok" |
| 5 | **byte-compare** the arm64 and amd64 outputs | identical |
| 6 | measure the container's CPU on a real amd64 host | **≤ 2.0 s** |
| 7 | record the base-image digest in `PROVENANCE.md` | recorded |

## 9.8 The pre-submission checklist (T-72 h / T-24 h / T-2 h)

**T-72 h** — inventory done; builder exists; repo ≤ 20 MB (`git archive HEAD | wc -c`); a script proves **no patch→failing-test table** exists anywhere in the tree *or its history*; the map rebuilt in `python:3.13-slim` and the 3.11-vs-3.13 diff is empty (or the 3.13 map is the one shipped).

**T-24 h** — `make sample` → **0 misses**; `make check` → "format ok"; the **amd64 CI lane green** (builds `--platform linux/amd64` and runs the scorer with the official flags); the container runs as `--user 65534:65534 --read-only` with the map files readable (mode 0644); stdout ≤ 2 MB and contains **only** answer lines; the Dockerfile contains **no** `RUN pytest`, **no** map regeneration, **no** `pip install`.

**T-2 h** — the exact commit pushed, public, and `git rev-parse HEAD` is what goes on the track page; one final `make sample` on that commit; **a local `docker save` of the last good image** — if the organisers' rebuild fails, we need a same-day fix, not a same-week one.
