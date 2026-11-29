# CPU, memory and runtime failure analysis

## Verified resource constraints from the current official materials

The runtime environment specifies 2 CPUs, 4 GB RAM, no network, read-only filesystem, `nobody`, `HOME=/tmp`, empty 64 MB `/tmp`, at most 256 processes, 3 minutes for practice and 4.5 minutes for final evaluation. Build environment: 4 CPUs, 8 GB RAM and 10 minutes. Repository limit: 20 MB. These are hard constraints, not measured performance.

## Failure mechanisms (not reproduced)

- Python interpreter / import startup repeated across subprocesses.
- Parsing every source file on every invocation rather than reusing build-time metadata.
- Duplicated AST, symbol and graph objects increasing peak RSS.
- Large coverage structures decoded into high-overhead Python objects.
- Full transitive closure materialization when query-time traversal would suffice.
- Repeated JSON parsing, path normalization and patch-tokenization.
- Multiprocessing startup and IPC charged as selector CPU.
- Excessive graph traversal from broad dependency edges.
- Serialization and output formatting dominating a small selection job.
- Cache invalidation bugs or stale metadata after patch path changes.

## Proposed gates (targets, not measured facts)

| Resource | Target | Why |
|---|---:|---|
| Runtime wall | <=108 s practice; <=162 s final | 60% of stated cap for variance headroom |
| Peak RSS | <=2 GB | retain margin below 4 GB limit |
| Repo | <=16 MB | headroom below 20 MB limit |
| `/tmp` | <=8 MB | headroom below 64 MB limit |
| Processes | one selector process; no worker subprocesses | avoid startup/CPU/process overhead |
| stdout | <=1 MB | headroom below 2 MB cap |

These are provisional engineering gates from P08/P09, not measured results or official limits.

## Required measurement

Collect cgroup/container user CPU and system CPU, wall time, peak RSS, process count, output bytes, `/tmp` bytes and official simulated cost on the exact runtime image. Repeat at least three times and retain raw outputs. Separate build phase from runtime; official build CPU is not charged. A wall-time pass cannot substitute for charged CPU.

## Simplification order

1. Remove optional AST/name enrichment if it fails to improve total score or violates permission.
2. Prefer compact integer IDs and sorted adjacency arrays to Python object-heavy graph nodes.
3. Parse patches once; use deterministic path and symbol indexes.
4. Avoid materialized transitive closure unless profiling justifies it.
5. Avoid subprocesses, LLM calls, network services and runtime package installation.
6. If metadata is malformed or unavailable, use safe broad selection, not partial silent output.
