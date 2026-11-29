# Runtime and packaging matrix

| Constraint | RWX | Shopping Sessions | Mech Royale |
|---|---|---|---|
| Build target | Docker image; build 4 cores, 8GB, 10min | linux/amd64 image ≤8GB; network 10min | linux/amd64; network ≤10min |
| Runtime CPU | 2 cores | 8 pinned vCPUs (hyperthreads) | 1 CPU |
| Runtime RAM | 4GB | 24GB; no swap | 512MB; no swap |
| Runtime duration | 3min practice batch; 4.5min final batch | practice ≤2×172s and ≤5min; final each ≤3min | decision response ≤50ms; hello ready ≤20s |
| Runtime network | None | None | None |
| UID | `nobody` | 1000 | 65534 |
| Filesystem | Read-only; `/tmp` empty 64MB | `/data` read-only; `/scratch` writable; output + scratch ≤50GB; root read-only except tmpfs `/tmp` 64MB | Read-only; `/arena` read-only; only `/tmp` 64MB writable |
| Processes / threads | ≤256 processes | ≤4,096 processes and threads | ≤128 processes and threads |
| Stdout | ≤2MB; exact one JSON per commit | ≤50MB; logs stderr | Each raw JSON line ≤64KiB; protocol only; flush after every line |
| Repo cap | 20MB | 50MB, no data checked in | 20MB |
| Required root artifact | Dockerfile | Dockerfile | Dockerfile |
| Public persistence | Keep public, submitted commits available until results | Same | Same |
| Submissions/hour | Initially 1 | 2 | 4 |
| Build downloads | Public package registries, fixed-tag GitHub releases, pinned sqlglot commit only; no team-controlled address | Build network up to 10min; specific download whitelist not specified in visible rules | Build network up to 10min; protocol says vendor deps for runtime, pin versions |

## Operational consequences

1. **One local machine is not the scoring fleet.** M4 Pro local timings are suitable for relative profiling, not final score claims. Confirm on linux/amd64 or the official platform.
2. **Offline runtime is universal.** Do not assume runtime calls to Claude, GPT, Kimi, Grok, Hermes services or remote APIs are possible. These systems may be used in development-time orchestration only.
3. **Disk pressure differs sharply.** Shopping alone explicitly allows `/scratch` spill with 50GB combined output/scratch quota; it still does not allow retaining arbitrary datasets in the submitted repo.
4. **Concurrency must be track-specific.** A local agent swarm cannot be blindly reflected in runtime thread/process counts.
5. **Submission quotas affect experiment allocation.** A rejected submission consumes an hourly slot; each track accepts one in-flight submission per team at a time.
