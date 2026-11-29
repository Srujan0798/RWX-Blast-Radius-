# Build & Runtime Environment (`SRC-02`)

| Phase | CPU | RAM | Time Cap | Network | Disk / User / Procs | Source |
| --- | --- | --- | --- | --- | --- | --- |
| **Build** | 4 cores | 8 GB | 10 min | PyPI, npm, Docker Hub, fixed-tag GitHub, `sqlglot@eb11aec` | Rebuilt from scratch each sub; repo `<= 20 MB`, no submodules/LFS | SRC-02 |
| **Runtime** | 2 CPUs | 4 GB | 3m practice / 4.5m final | **None** | `nobody`, `HOME=/tmp`, read-only disk, `64 MB /tmp`, `<= 256` procs | SRC-02 |
