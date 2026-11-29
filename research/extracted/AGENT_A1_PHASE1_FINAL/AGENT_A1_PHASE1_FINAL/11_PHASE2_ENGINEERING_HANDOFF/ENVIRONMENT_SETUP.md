# Phase 2 Environment Setup (MacBook Pro M4 Pro -> `linux/amd64`)

## 1. Required Software & Constraints
- **Target Runtime Platform:** `linux/amd64`, 2 CPUs, 4 GB RAM, 0 network, RO rootfs, `HOME=/tmp`, `64 MB /tmp`, `<= 256` procs (`[VERIFIED]` via [RWX Track Spec](https://www.joinbuilders.org/buildathon/tracks/blast-radius)).
- **Build Environment:** 4 CPUs, 8 GB RAM, `10m` limit, network allowed to PyPI/npm/Docker Hub/fixed-tag GitHub/`sqlglot@eb11aec` (`[VERIFIED]`).
- **Python Version:** Exact version defined in starter `Dockerfile` (`[UNRESOLVED]` until Phase 2 starter inspection; expected Python 3.11/3.12).
- **Local Hardware:** MacBook Pro M4 Pro (24 GB RAM, 512 GB SSD, ARM64) running Docker Desktop with `--platform linux/amd64` emulation (`[PROPOSED]`).

## 2. Commands (Tagged `[VERIFIED]`, `[DOCUMENTED]`, or `[PROPOSED]`)
- `[DOCUMENTED]` Fetch starter archive & scoring spec locally:
  - `curl -L -o blast-radius-sample.tar.gz "https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/blast-radius-sample.tar.gz"`
  - `curl -L -o SCORING.md "https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1"`
- `[PROPOSED]` Extract & inspect: `tar -xzf blast-radius-sample.tar.gz && ls -la`
- `[PROPOSED]` Build `linux/amd64` container: `docker build --platform linux/amd64 -t rwx-blast-radius:dev .`
- `[PROPOSED]` Run sandbox parity check: `docker run --rm --platform linux/amd64 --network none --cpus=2 --memory=4g --read-only --tmpfs /tmp:rw,size=64m rwx-blast-radius:dev`
