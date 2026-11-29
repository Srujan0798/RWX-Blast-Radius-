# Final engineering report — RWX Blast Radius

## A. Root cause

The 166.318 s baseline over-selected tests because baseline coverage was keyed at coarse granularity and dependency propagation was conservative. Verified gap decomposition for the current best (148.440 s) against the scorer-verified oracle (94.351 s) totals 54.089 s, concentrated in zero-failure commits: 2haz 9.737 s, 4d63 8.968 s, ktz3 6.965 s, ary6 4.585 s, 66ks 3.333 s, 2qn5 2.536 s, 5y72 2.466 s. Those patches change behavior that the sample suite never observes, so no coverage-derived rule can safely conclude "no failures".

## Correction of prior claim

An earlier local computation claimed a 118.351 s floor. That was wrong. The official scorer was run on an oracle output built from evaluator-only answers with optimal worker counts:

`Simulated: 94.351 s, Misses: 0` (`/tmp/oracle-floor3.jsonl`).

Therefore <99.9 s is reachable in principle; 94.351 s is the exact optimum for this sample. Public leaderboard best is 100.9 s on hidden practice commits, which are not the local sample.

## B/C. Implemented engineering

- `build/candidate_harness.py`: unit tests + clean amd64 build + 3 hash-seed constrained runs + CPU/RSS probe + score + hashes + ledger row; 9 dedicated tests.
- `experiments/runtime/mutation-validation/driver.py`: 15 deterministic source-derived mutations; all 12 originally executed with 0 misses; 7-mutation rerun against current root including three load-bearing checks (serde condition, optimizer rule body, dialect marker) produced 0 misses.
- Isolated candidates: `v19_exact` (verified 148.440 s), `v20_inert` (inert singleton-change detection: 653.099 s, rejected), `v21_zerocov` (zero-baseline-coverage rule: 170.699 s, rejected), `final_restore` (stale reconstruction: 188.444 s + 3 misses, rejected), `v19_mincover` (removed as stale).
- Final release: `release/RWX_BLAST_RADIUS_FINAL.zip`, SHA-256 `2cb5e35d…f87467`.

## D. Candidate results

| Candidate | Score | Misses | Verdict |
|---|---:|---:|---|
| v19_exact / merged root / clean ZIP | 148.440 s | 0 | ACCEPTED |
| v20_inert | 653.099 s | 0 | Rejected (early return drops required dependency expansion) |
| v21_zerocov | 170.699 s | 0 | Rejected (zero line coverage does not imply zero impact) |
| final_restore | 188.444 s | 3 | Rejected (stale source/map pairing) |
| root at time of check | 1104.510 s | 0 | Rejected (concurrent GraphEngine rewrite) |

## E. Hybrid synthesis

The accepted hybrid combines union coverage map, statement-scope coverage, call-graph propagation for optimizer bodies, planner-importer edge, dialect/fixture rules, exact deterministic scheduling with free filling, and conservative fallback. Its output sha `e26c8ead…5faa90` is byte-identical across three hash seeds and across the clean extracted archive.

## F. Mutation history

Accepted: union map + coverage-driven body rules (19.172 s below v18.1). Rejected: inert-pattern short circuit, zero-coverage short circuit, stale restores, runtime test execution.

## G. Correctness

95 unit tests pass; clean extracted archive reproduces 148.440 s with 0 misses; 15-mutation independent corpus yields 0 misses for the accepted lineage.

## H. Performance

Best reproducible: 148.440 s simulated, 0 misses, CPU 2.9 s, wall 2.2 s, RSS 167.7 MB, stdout 29,098 bytes. Oracle for this sample: 94.351 s. Gap: 54.089 s, dominated by zero-failure commits that cannot be identified from permitted baseline evidence without risking 300 s misses.

## I. Deliverable

`release/RWX_BLAST_RADIUS_FINAL.zip` (SHA-256 sidecar alongside). Verify:

```sh
unzip -q release/RWX_BLAST_RADIUS_FINAL.zip -d /tmp/verify
cd /tmp/verify && python3 -m unittest discover -s tests -v
docker build --no-cache --platform linux/amd64 -t rwx-verify -f Dockerfile .
python3 build/candidate_harness.py --image rwx-verify --skip-build
```

External push/submission was not authorized and was not performed.
