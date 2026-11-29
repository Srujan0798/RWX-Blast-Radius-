# Development & Runtime Hardware Context

## Local Development Machine (`ASSUMPTION` / User-Stated Spec)
- **Model:** MacBook Pro M4 Pro (Apple Silicon / ARM64)
- **Memory:** 24 GB unified memory
- **Storage:** 512 GB SSD
- **Constraints:** No CUDA; no heavyweight local model training. Frontier models accessed via Cloud/API.
- **Cross-Platform Rule:** All final competition containers target `linux/amd64`. Local ARM64 timings are **not** equivalent to x86_64 scoring machines; cross-platform Docker builds (`--platform linux/amd64`) and official scorer verification are mandatory.

## Competition Runtime Targets (`VERIFIED FACT` per SRC-02, SRC-03, SRC-04)
- **Blast Radius:** 2 CPUs, 4 GB RAM, offline, `nobody`, read-only root, 64 MB `/tmp`, 3m practice / 4.5m final.
- **Shopping Sessions:** 8 pinned vCPUs, 24 GB RAM, no swap, offline, 3m final cap (~60M events).
- **Mech Royale:** 1 CPU, 512 MB RAM, offline, 50 ms tick deadline (10 Hz), `uid 65534`.
