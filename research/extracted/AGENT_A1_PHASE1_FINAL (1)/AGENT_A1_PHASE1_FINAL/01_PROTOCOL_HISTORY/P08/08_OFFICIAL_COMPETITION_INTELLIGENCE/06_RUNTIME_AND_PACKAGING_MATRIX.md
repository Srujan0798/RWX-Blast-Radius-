# Runtime and Packaging Matrix

**Evidence Type:** [VERIFIED FACT]
**Sources:** SRC-002, SRC-003, SRC-004
**Date:** 2026-11-21

---

## Build Environment (All Tracks)

| Parameter | Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| Architecture | linux/amd64 | linux/amd64 | linux/amd64 |
| Network | ON | ON | ON |
| CPU | 4 cores | 4 cores | 4 cores |
| RAM | 8 GB | 8 GB | 8 GB |
| Time Limit | 10 minutes | 10 minutes | 10 minutes |
| Version Pinning | Required (finalists rebuilt) | Required | Required |

## Runtime Environment

| Parameter | Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| Network | OFF | OFF | OFF |
| CPU | 2 cores | 8 vCPUs (pinned) | 1 CPU |
| RAM | 4 GB | 24 GB | 512 MB |
| Swap | None | None | None |
| Root FS | Read-only | Read-only | Read-only |
| Writable /tmp | 64 MB | 64 MB | 64 MB |
| User | nobody | uid 1000 | uid 65534 |
| HOME | /tmp | /scratch | /tmp |
| Max Processes | 256 | 4,096 | 128 |
| Max Threads | 256 | 4,096 | 128 |
| Max stdout | 2 MB | 50 MB | 64 KiB/line |
| Log destination | stderr | stderr | stderr |

## Track-Specific Runtime Details

### Blast Radius
- Batch time: 3 minutes (4.5 minutes in final)
- Disk: Read-only + empty 64 MB /tmp
- Input: /data/commits/*.patch, /data/tests.json
- Output: stdout (JSON lines)

### Shopping Sessions
- Practice time: at most 2x baseline (344s), never more than 5 minutes
- Final cap: 3 minutes per run; exceeding = no final score
- Disk: /data read-only, /scratch writable, /output writable
- /output and /scratch together: at most 50 GB
- Environment variables: DATA_DIR=/data, OUTPUT_DIR=/output, SCRATCH_DIR=/scratch, HOME=/scratch, NCPU=8, MEM_GB=24
- Input: /data/events/, /data/clicks/, /data/links/, /data/products.csv, /data/campaigns.csv, /data/manifest.json
- Output: /output/user_daily/*.parquet, /output/campaign_daily/*.parquet

### Mech Royale
- Decision deadline: 50 ms per tick (10 ticks per match-second)
- Late answers: skipped, coast then idle after 1.0s
- Disk: Read-only /arena (map files), writable /tmp (64 MB)
- Input: stdin (JSON observations)
- Output: stdout (JSON actions)

## Packaging Requirements

| Parameter | Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| Repository | Public GitHub | Public GitHub | Public GitHub |
| Dockerfile | At repo root | At repo root | At repo root |
| Size Limit | 20 MB | 50 MB | 20 MB |
| Submodules | Not fetched | Not fetched | Not fetched |
| Git LFS | Not fetched | Not fetched | Not fetched |
| Data in repo | Not applicable | Prohibited | Not applicable |
| Pre-existing code | Allowed (name in README) | Allowed (name in README) | Allowed (name in README) |

## Dependency Download Rules (All Tracks)

Permitted sources during build:
- Public package registries (PyPI, npm, Docker Hub)
- GitHub releases at a fixed tag
- Track-specific repositories at pinned commits

Prohibited:
- "Nothing from an address your team controls, because the final rebuilds every image after the cutoff." [VERIFIED FACT — Blast Radius rules; assumed applicable to all tracks]

## Local Development Implications

### MacBook Pro M4 Pro (24 GB RAM, Apple Silicon)
- Local builds: ARM64 natively, but competition requires linux/amd64
- Docker Desktop can build linux/amd64 images with `--platform linux/amd64`
- 24 GB local RAM exceeds all competition runtime limits — do not assume local performance reflects competition constraints
- No CUDA — do not plan GPU-dependent approaches
- Network available locally but NOT at runtime — all dependencies must be vendored into the image
