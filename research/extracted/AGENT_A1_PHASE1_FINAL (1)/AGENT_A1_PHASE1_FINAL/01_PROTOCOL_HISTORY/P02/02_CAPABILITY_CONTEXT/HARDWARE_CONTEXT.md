# Hardware Context

## Local Development Machine

**Machine:** MacBook Pro M4 Pro
**CPU:** Apple Silicon (ARM64 architecture)
**RAM:** 24 GB unified memory
**Storage:** 512 GB SSD
**OS:** macOS (assumed from Apple Silicon)

## Key Constraints

1. **No CUDA:** Apple Silicon does not support NVIDIA CUDA. Do not assume GPU acceleration.
2. **Architecture mismatch:** Local builds are ARM64. Competition runtime is linux/amd64. Docker builds must use cross-platform or explicit amd64 base images.
3. **Memory is generous locally:** 24 GB is more than competition runtimes for Blast Radius (4 GB) and Mech Royale (512 MB). Do not assume local performance reflects competition constraints.
4. **No local large models:** Do not plan to run heavyweight local LLMs. Cloud/API models are available for intelligence work.

## Competition Runtime Environments

### Blast Radius
- 2 CPUs, 4 GB RAM
- No network at runtime
- Read-only disk, empty 64 MB /tmp
- At most 256 processes
- 3 minutes for batch (4.5 min in final)

### Shopping Sessions
- 8 pinned vCPUs, 24 GB RAM
- No network at runtime
- /scratch writable (up to 50 GB with /output)
- 3-minute final cap

### Mech Royale
- 1 CPU, 512 MB RAM
- No network at runtime
- 50 ms decision deadline per tick
- Read-only /arena, 64 MB /tmp

## Implications for Research

- Algorithm recommendations must respect runtime memory limits
- Graph data structures must fit in competition memory (especially Blast Radius at 4 GB)
- Precomputation at build time is strongly preferred over runtime computation
- Docker image size limits: 20 MB (Blast Radius/Mech Royale), 50 MB (Shopping Sessions)
