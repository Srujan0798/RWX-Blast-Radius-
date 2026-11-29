# 09 — HARDWARE AND COMPUTE PLAN

P04 FILE 09 | AGENT A1 | 2026-11-21 | MacBook Pro M4 Pro plan (principal-stated machine) + evaluation-environment parity. Sources: R7 (official Docker/Apple/GitHub docs fetches, live Docker Hub registry check) + P02 runtime matrix (S002, kit Makefile).

## 1. The two machines and their roles

| | Dev machine (MacBook Pro M4 Pro, 24 GB / 512 GB, arm64 macOS) | Evaluation (linux/amd64, official) |
| --- | --- | --- |
| Role | Build, map generation experiments, replay harness, agent coordination | Build (networked, 4 CPU/8 GB/10 min) + run (2 CPU/4 GB/3 min, x3) + final (4.5 min, idle machine, 5 runs) |
| Trust level | Correctness: high. Timings: smoke signals ONLY | Absolute numbers |

## 2. Local capability verification (doc-level, R7)

- Docker Desktop on Apple Silicon runs Linux containers in a VM (Apple
  Virtualization framework VMM default). Rosetta amd64 acceleration: GA since 4.31,
  on by default on macOS 14+, requires the Apple VMM (the newer "Docker VMM" does
  NOT support Rosetta -> slow amd64). Rosetta translates AVX/AVX2 but NOT AVX512;
  scheduled for availability through macOS 27.
- All scorer flags are standard Engine features (`--cpus`, `--memory`,
  `--memory-swap`, `--pids-limit`, `--read-only`, `--tmpfs`, `--platform`, `--user`);
  tmpfs usage counts AGAINST the container memory cgroup. Enforcement is faithful;
  CPU-timing distribution is NOT doc-guaranteed -> local runs = pass/fail + ranking,
  never milliseconds.
- Base image: pin `python:3.13-slim` by the MULTI-ARCH INDEX digest (the digest in the
  official kit Dockerfile is the index digest and resolves per-arch; pulling a
  per-arch amd64 digest on an arm64 host FAILS). Re-verify the digest at freeze time.
- buildx: Rosetta-accelerated amd64 build locally; QEMU fallback is "much slower".
- GitHub Actions: standard runners free + unlimited on PUBLIC repos; ubuntu-latest =
  native x64 (4 CPU/16 GB); ubuntu-24.04-arm also free -> amd64 is the CI oracle; arm
  matrix job catches arch-divergence.
- Oracle/AWS/Fly free tiers: impractical for builds (1 GB RAM / credits setup /
  no free tier) -> skip; CI only.

## 3. Resource budget (24 GB host)

| Consumer | Budget | Note |
| --- | --- | --- |
| Docker Desktop VM | 8 GB cap (set explicitly; default is 50% = 12 GB, wasteful) | Scorer container needs 4 GB + build headroom |
| Concurrent CLI agents | <=4-5 (~1 GB each, rule-of-thumb, UNVERIFIED - measure at T0) | Council bursts short-lived |
| Browser/IDE | ~3-4 GB | - |
| macOS + slack | remainder | Resource Saver mode ON (auto-parks idle VM) |
| Disk | Docker disk-usage limit ~64 GB; weekly `docker system prune` | python:3.13-slim compressed 43 MB (registry-verified); 512 GB ample |

## 4. Reproducibility chain

uv universal lockfile (arm64 dev / amd64 CI identical resolution) -> Dockerfile
`FROM python:3.13-slim@<index digest>` -> no cache mounts in the SUBMITTED Dockerfile
(the scorer builds from scratch) -> CI asserts: image builds under 10 min with
restricted-network simulation, runs under full RUN_FLAGS, output byte-identical across
3 runs, and (optionally) the amd64 manifest digest matches expectation.

## 5. Smoke checklist before trusting the local loop (30 min, T0)

1. `docker run --platform linux/amd64 --rm python:3.13-slim uname -m` -> x86_64.
2. Full kit RUN_FLAGS run: writes to / fail (read-only), /tmp write OK (64 MB), >4 GB
   alloc OOM-kills, >256 processes capped.
3. kit `make sample` end-to-end on the starter selector; score.py output matches the
   archived baseline figure (~1210.5 s local reproduction of the starter).
4. Two consecutive runs byte-identical (determinism).
5. CI: first amd64 workflow green on the scaffold repo.

## 6. Parallel-agent workload plan

- Coordination environment (this sandbox): intelligence/authoring; unlimited by the
  Mac. Seven parallel investigations executed here this cycle (VERIFIED AVAILABLE).
- MacBook: AG-5/AG-6/AG-7 subagents under Claude Code; one heavy container at a time;
  maps and replays serialized through `just` recipes to avoid VM contention.

## 7. Local vs cloud decision rule

Everything runs locally EXCEPT amd64 numeric truth (CI + official practice feedback).
No paid infrastructure is required anywhere in the plan (R7 verdict); if the Mac's
Rosetta path misbehaves on a dependency, CI remains the correctness oracle.

## 8. Cross-compilation stance

No cross-compilation of native extensions is needed: the product is pure Python +
(unidiff) with precomputed data files. If any native dep ever appears, it must either
be dropped (prefer stdlib) or built in CI amd64, never Rosetta-emulated for shipping.
