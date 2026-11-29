# Hardware and execution context

## User-supplied development machine

- MacBook Pro with Apple M4 Pro
- 24 GB unified memory
- 512 GB storage
- Apple Silicon architecture

## Planning implications

- Do not assume CUDA or an NVIDIA GPU.
- Do not plan heavyweight local model training as a prerequisite.
- Cloud/API-backed high-capability models may be used for research and planning when available.
- Local machine is suitable for repository work, orchestration, local tests and integration, subject to disk/RAM discipline.
- Use competition-compatible containers and verify `linux/amd64` builds where required. Apple Silicon local behavior must not be treated as authoritative competition-runtime performance.
- Keep data, Docker layers, model caches and agent traces under storage control; 512 GB is finite.

## Evidence label

All hardware details above are user-provided context. They are not independently benchmarked in P01. No claim is made about exact sustained CPU throughput, memory bandwidth, thermal behavior or Docker emulation performance.


## P04 compute plan update

P04 maps Apple Silicon development to Linux/amd64 product packaging. Docker multi-platform documentation identifies QEMU, native multi-node builders and cross-compilation; QEMU may be substantially slower for compute-heavy work. Use an x64 remote runner or competition scorer for authoritative performance. See `../10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/09_HARDWARE_AND_COMPUTE_PLAN.md`. No local performance measurements have been performed.
