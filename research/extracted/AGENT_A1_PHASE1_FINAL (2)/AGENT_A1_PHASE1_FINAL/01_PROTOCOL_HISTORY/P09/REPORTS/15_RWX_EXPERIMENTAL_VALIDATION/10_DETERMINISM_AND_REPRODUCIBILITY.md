# Determinism and Reproducibility Plan

## Determinism checks

- Same bytes + same metadata + same image produce identical selected test IDs and worker assignments.
- All dictionary/set-derived output is explicitly sorted before serialization.
- Graph adjacency iteration order is stable.
- Worker scheduling uses explicit stable tie-breakers.
- JSON key shape and line ordering policy are fixed; line order may be arbitrary under scorer, but choose deterministic commit order.
- No dependence on filesystem traversal order, wall-clock timestamp, random seed or remote service.
- No runtime network calls.

## Repeated-run protocol

1. Pin source commit, dependency versions, base image digest, metadata file hashes and scorer version.
2. Run same image and inputs three times; preserve raw stdout/stderr and manifests.
3. Compare byte-level stdout (or normalized records if only line ordering intentionally differs) and selected sets.
4. Compare simulated score exactly in integer milliseconds.
5. Record CPU and wall variation separately. A score difference due only to CPU may still affect total ranking.
6. Rebuild from a clean clone and compare image digest where reproducible build permits; otherwise document nondeterministic layer sources.

## Randomness

The selection and scheduling algorithms should be deterministic and need no randomization. If a research experiment uses randomness, fix and record the seed; do not include stochastic runtime behavior unless it yields measured and stable score advantage.

## Reproducibility manifest

Record Git SHA, Dockerfile SHA, image digest, base image digest, sqlglot pinned SHA, package lock/pins, metadata checksums, input checksums, scorer version, command, environment caps, timestamp, run index, stdout/stderr hashes, CPU, wall, RSS, pids, simulated cost, misses and total.

## Acceptance

- Identical inputs yield identical selection/worker output across repeated runs.
- Scorer arithmetic matches official rule at millisecond precision.
- Three valid runs are available for final score comparison.
- Clean-room rebuild is documented and reproducible or differences are explained.
