# HARDWARE CONTEXT — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

## 1. Development environment (given)

| Item | Value | Classification |
| --- | --- | --- |
| Machine | MacBook Pro M4 Pro | VERIFIED FACT (principal-stated) |
| Memory | 24 GB unified | VERIFIED FACT (principal-stated) |
| Storage | 512 GB | VERIFIED FACT (principal-stated) |
| Architecture | Apple Silicon (arm64, macOS) | VERIFIED FACT (principal-stated) |
| GPU/CUDA | None assumed; no heavyweight local model training | VERIFIED FACT (principal constraint) |
| Cloud/API intelligence | Available for high-tier models | VERIFIED FACT (principal-stated) |
| Local role | Development, local orchestration, repos, testing, integration, benchmark prep | VERIFIED FACT (principal-stated) |

## 2. Evaluation environments (verified from track pages, 2026-11-21)

| Track | Build time | Run time CPU/RAM | Run time other limits | Notes |
| --- | --- | --- | --- | --- |
| RWX Blast Radius | networked, 4 cores, 8 GB, 10 min | 2 cores, 4 GB | 3 min WHOLE BATCH (final: 4.5 min, approx 1.5x commits); NO network; user nobody; HOME=/tmp; read-only disk; empty 64 MB /tmp; max 256 processes; stdout max 2 MB | Final re-scores top 5 on one idle machine, 5 runs each |
| Shopping Sessions | networked, up to 10 min; image linux/amd64, max 8 GB | 8 pinned vCPUs (hyperthreads), 24 GB, no swap | final run cap 3 min (over-cap = no score); /data read-only; /scratch + /output max 50 GB; /tmp 64 MB; uid 1000; max 4096 threads; stdout max 50 MB | NCPU=8, MEM_GB=24 env vars provided |
| Mech Royale | linux/amd64, networked, max 10 min; repo max 20 MB | 1 CPU, 512 MB | 50 ms answer budget per observation (10 Hz); NO network; uid 65534; no disk writes outside /tmp (64 MB); read-only /arena map | Late answers skipped; near-limit bots score differently on rerun |

Classification of the table: VERIFIED FACT (track pages, access 2026-11-21).

## 3. Parity risks (my lane's core hardware findings)

| Risk | Mechanism | Severity | Mitigation direction |
| --- | --- | --- | --- |
| Architecture mismatch | Development on arm64/macOS; all three tracks build and run on linux/amd64 | HIGH | Build every submission in Docker with --platform linux/amd64 from day one; never submit an image not built in that target |
| Performance transfer | Apple Silicon single-core and memory-bandwidth performance differs from eval CPUs; Mech 50 ms budget and RWX 3-minute batch are absolute | HIGH | Benchmark on the eval envelope, not on the Mac; keep design margins (e.g., target under 40 ms for Mech ticks) |
| Memory ceiling discipline | RWX 4 GB and Mech 512 MB are hard limits with rejection or in-match penalty | HIGH | Profile memory inside containers; avoid loading full maps when a disk-backed or lazy structure fits |
| Docker storage math | Shopping image max 8 GB; RWX repo max 20 MB (no submodules/LFS) | MEDIUM | RWX: commit precomputed maps as plain files inside the 20 MB budget; Shopping: minimize image size |
| /tmp and process ceilings | RWX: empty 64 MB /tmp, max 256 processes, read-only disk; Mech: /tmp 64 MB | MEDIUM-HIGH | No temp-file-heavy strategies; stream; respect worker ceilings (RWX max 8 workers scored, 256 process cap) |
| CPU-seconds charging (RWX) | Program's own CPU seconds are added to the score; running sqlglot tests during DECISION time is allowed and charged | HIGH | Compute-budget awareness is a scoring variable, not just an engineering preference (semantics: ambiguity A-A1-01) |

## 4. Open hardware questions (feeding P02/P04/P09)

- Q-A1-07a: What CPU model clocks the evaluation machines? (Unknown; affects margins.)
- Q-A1-07b: Is RWX CPU-seconds measured as process CPU time across all threads?
  (Ambiguity A-A1-01, needs SCORING.md.)
- Q-A1-07c: Do eval machines run submissions concurrently (noisy neighbor effects)?
  RWX final explicitly re-scores top 5 "one at a time on one idle machine" — implying
  practice scoring may NOT be on an idle machine. (Observation; verify at P02.)

## 5. Local benchmarking plan placeholder (P04/P09 scope)

- Local Docker linux/amd64 harness reproducing each track envelope as closely as
  possible (cgroup limits where available on macOS; note macOS Docker runs in a VM, so
  absolute timings must be trusted only from the official scorer).
- All absolute performance claims must ultimately come from official submissions
  (practice feedback) or the bundled local scorers, never from Mac-native timings.
