# Hardware and Compute Plan — M4 Pro Development / amd64 Scoring

## Known local hardware (user supplied)

- MacBook Pro, Apple M4 Pro.
- 24 GB unified memory.
- 512 GB storage.
- Apple Silicon (ARM64).
- Cloud/API-backed high-capability agents available by user's report; exact providers, quotas, subscriptions and API credentials are not verified here.

## What the Mac should do

- Git/source exploration, diff/AST development, map-builder experiments.
- Run unit tests and sample tools when the starter is supplied.
- Coordinate remote agents and maintain Git worktrees.
- Build/test images, inspect memory and CPU profiles.
- Maintain evidence, benchmark and decision ledgers.

Do not plan to train large models locally. The development machine is not a substitute for a 2 CPU/4 GB Linux scoring container.

## Memory allocation policy (planning guidance, not measured limits)

| Consumer | Policy |
|---|---|
| macOS + IDE + Docker Desktop | Keep capacity reserved; close idle heavy apps before full tests |
| Local code-analysis jobs | Run bounded jobs; avoid duplicating full repo indexes in many agents |
| Local LLM inference | Not a prerequisite; avoid large models in shared 24 GB unified memory |
| Agent council | Prefer cloud/API model calls; local agents share repo artifacts, not heavyweight inference |
| Docker runtime test | Apply scorer memory/CPU caps; inspect actual cgroup limits inside container |
| Disk | Track Docker image/layer/cache and worktree growth; 512 GB is finite |

No exact concurrent-agent limit is asserted without profiling. Parallelize reasoning remotely; serialize local memory-heavy test/map jobs if system pressure appears.

## ARM64 versus Linux/amd64

Apple Silicon host is ARM64. RWX product target documented in P02 is Linux/amd64. Docker's official multi-platform documentation describes QEMU emulation, native multi-node builders and cross-compilation. QEMU is easy but may be much slower for compute-heavy compile/compress work. Use:

1. Local arm64 for fast developer feedback only where dependencies support it.
2. Docker Buildx target `linux/amd64` for build/package compatibility checks.
3. A native x64 Linux runner or equivalent remote host for authoritative performance tests.
4. The official competition scorer for final truth.

Do not interpret QEMU runtime speed as a performance estimate for the competition machine.

## CI/remote x86 options

GitHub-hosted runners document public Linux x64 standard runner as 4 CPU / 16 GB RAM. Private standard Linux x64 runner is documented as 2 CPU / 8 GB RAM. These are not identical to the RWX runtime (2 CPU / 4 GB), and machine hardware/virtualization may still differ. Use them for amd64 build compatibility and smoke tests; cap resources when possible and trust the official scorer for ranking.

## Product resource budget

P02 records official packaging/runtime conditions: repository ≤20 MB; build 4 CPU, 8 GB, 10 minutes; runtime 2 CPU, 4 GB, 3 minutes practice / 4.5 minutes final; no runtime network; user `nobody`; read-only disk; `/tmp` empty with 64 MB; ≤256 processes; stdout ≤2 MB; output only strict JSON lines. Re-check exact current official page and `SCORING.md` in Phase 2.

Implications:
- Precompute permitted baseline maps at build time and commit them as plain files.
- Avoid large third-party runtime frameworks and large binary indexes.
- Avoid writable-cache assumptions; test against read-only filesystem and 64 MB `/tmp`.
- Keep process count far below 256; multiprocessing startup costs CPU.
- Measure total CPU, not just wall-clock.
- Ensure product is offline and works as `nobody`.

## Storage plan

512 GB is enough for the code repo, Docker images and several worktrees with discipline; this statement is a planning estimate, not a measured quota. Use one canonical local checkout, shallow/focused clones where practical, remove stale image layers only after confirming they are not needed, and retain final reproducibility artifacts. Competition repo-size limit is far smaller than available disk; keep submission repository lean.
