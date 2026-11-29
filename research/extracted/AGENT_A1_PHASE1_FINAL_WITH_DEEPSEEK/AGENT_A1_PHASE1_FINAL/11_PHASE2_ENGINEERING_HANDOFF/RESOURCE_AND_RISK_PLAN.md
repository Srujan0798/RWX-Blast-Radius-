# Phase 2 — resource and risk plan

## Local machine

MacBook Pro M4 Pro, 24 GB unified memory, 512 GB SSD, Apple Silicon. Allocate local resources to IDE, lightweight test fixtures, source browsing and container-based Linux/amd64 validation. Keep at least 100 GB free as an operational target for Docker images, caches and experiment logs; this is a proposed housekeeping budget, not an official limit. Do not use local CUDA assumptions.

## Cloud/model allocation

Use remote high-tier models for architecture/compliance challenges and independent code review where needed; use lower-cost coding models for bounded implementation tasks. Do not run all council models for every edit. Avoid paid model calls for deterministic parsing, tests, scoring arithmetic and lint that local tools can verify. Keep credentials in environment/secret manager, never in repository or archive.

## Agent concurrency

Keep seven workstreams; parallelize only independent modules after interface freeze. One owner per module; one integrator; one independent reviewer. Limit concurrent code-writing agents to the number of isolated modules and integration capacity. Bounded retries/delegation and immutable experiment artifacts prevent recursive loops.

## Verified constraints vs proposed budgets

| Resource | Verified official limit | Proposed engineering budget |
|---|---:|---:|
| Build CPUs / RAM / time | 4 / 8 GB / 10 min | target build completion <7 min |
| Runtime CPUs / RAM | 2 / 4 GB | target peak RSS <=2 GB |
| Runtime practice / final | 180 / 270 sec | target wall <=108 / 162 sec |
| Repo | 20 MB | target <=16 MB |
| stdout | 2 MB | target <=1 MB |
| `/tmp` | empty 64 MB | target <=8 MB |
| Processes | 256 | target one selector process |
| Runtime network | none | zero external calls |
| Mac local storage | 512 GB physical SSD | target retain >=100 GB free |

Proposed margins are not official requirements and must be revisited after B0 measurement.

## Performance budget

Record official simulated cost, user CPU, system CPU, wall time, peak RSS, process count and output bytes separately. The optimization objective is the full official total, not wall time or simulated cost alone. Use three image runs for release evaluation and follow official aggregation.

## Licensing, compliance and technical risks

Highest risks: omitted failing tests (+300 sec/commit); unpermitted metadata; stale baseline maps; output-contract violation; dynamic Python dependency miss; runtime CPU/memory/time overrun; hidden answer leakage; dependency license conflict; mismatch between local Apple Silicon and official runtime; agent integration drift. Owners and mitigations are in `13_DECISIONS_AND_RISKS/RISKS.md` and the FMEA.
