# Hardware and Runtime Context

## Team development machine (ASSUMPTION — supplied by the team, not inspected)
- MacBook Pro M4 Pro, 24 GB unified memory, 512 GB SSD, Apple Silicon (arm64). No CUDA.
- Cloud/API models for the heavy reasoning.

## My sandbox (VERIFIED by inspection, P01)
- Linux, 2 vCPU, ~7 GB RAM, no swap, Python 3.14.8, git, pip. **No Docker daemon.**
- Effect: I can reproduce scoring logic and run Python workloads, but I cannot build or run the official images. Image-level verification stays on the team's Mac.

## Official runtimes (VERIFIED FACT, track pages)
| Track | Build | Run | Notes |
| --- | --- | --- | --- |
| Blast Radius | network, 4 cores, 8 GB, 10 min | no network, 2 cores, 4 GB, 3 min batch (4.5 min final), user nobody, RO disk, 64 MB /tmp, ≤256 procs | CPU seconds are part of the score |
| Shopping Sessions | network, 10 min, image ≤8 GB, linux/amd64 | 8 pinned vCPU, 24 GB, no swap, no network, /scratch writable, uid 1000 | final cap 3 min per run on ~60M events |
| Mech Royale | network, 10 min, linux/amd64 | 1 CPU, 512 MB, no network, uid 65534, RO disk, 64 MB /tmp | 50 ms per observation |

## Cross-platform implications
- Docker on Apple Silicon has to use `--platform linux/amd64` (emulated). **Timings are not representative**; only correctness transfers.
  - Shopping Sessions (pure speed) is hurt most.
  - Mech Royale (50 ms budget) is hurt somewhat.
  - Blast Radius is hurt least: the cost is recorded test seconds plus CPU, and CPU is small for a selector.
- Blast Radius labels were made on `python:3.13-slim@sha256:e48f59…`. My sandbox runs 3.14, so outcome-level reproductions are indicative until rerun in that image.
