# Agent 2 — Scheduler experiment report

## Decision: REJECTED

The exact/near-exact multi-way partition scheduler did not beat the LPT baseline.
Simulated cost is **identical** and CPU time is **higher**, so the scored total is worse.

## Measured results (candidate `rwx-agent2`, 3 seeds: 1, 31337, 90210)

| Metric | Candidate | Baseline (v19_exact / `rwx-v19-union-map`) | Delta |
| --- | --- | --- | --- |
| Simulated seconds | 148.440 | 148.440 | 0.000 |
| Misses | 0 | 0 | 0 |
| Total seconds (simulated + CPU) | 149.733837 | 149.329590 | +0.404247 (worse) |
| CPU seconds | 1.293837 | 0.889590 | +0.404247 (worse) |
| stdout sha256 | `e26c8ead00de136039d7986e2b3ba4e686d7e3e36b013c33b8b4d56b875faa90` | `e26c8ead00de136039d7986e2b3ba4e686d7e3e36b013c33b8b4d56b875faa90` | identical |
| Byte-identical across 3 seeds | yes | yes | — |
| Selected test count | 6192 | 6192 | 0 |
| stdout bytes | 29098 | 29098 | 0 |
| Peak RSS (probe) | 167.9 MB | — | — |
| Median wall (harness) | 1.800 s | — | — |

Harness status: `VERIFIED_ZERO_MISS`; all gates passed (build, valid output, zero
misses, byte-identical, stdout < 2 MB, probe, 95 unit tests OK). The harness
`VERIFIED_ZERO_MISS` status means validity, not improvement: the decision rule is
"accept only if score is lower with zero misses", which is not met.

## Implementation tested

`src/worker_scheduler.py` (copied from `v19_exact`, then modified):

- Tries k = 1..min(8, n) and keeps the official cost `max_load_ms + 2000 * worker_count`,
  with the existing `(cost, worker_count)` deterministic tie-break.
- k=2: exact subset-sum via big-integer bitset DP over achievable sums up to
  `total // 2`, with checkpointed backtracking to recover the subset; workers
  ordered and items sorted by test number.
- k=3: near-exact sequential subset-sum (choose one worker near `total // 3`,
  then exact 2-way partition of the remainder), same deterministic tie-break.
- k=1 and k=4..8: unchanged LPT.
- An exact candidate replaces LPT for its k only on a strictly lower cost.
- `_free_fill`, selection, maps, and output serialization are unchanged.

## Why there was no gain

Offline analysis of the 30 sample commits (pre-fill selections extracted from the
baseline image) shows LPT is already cost-optimal for every commit:

- Every selected k=2 partition has `max_load == ceil(total / 2)`, so exact k=2
  cannot reduce the largest load.
- For the two large commits (2jrq, 3utz) a single 21454 ms test bounds `max_load`
  at 21454 ms for any k, so k=3..8 only add 2000 ms per worker.
- For all smaller commits the 2000 ms per-worker overhead exceeds any possible
  load reduction from a third worker.
- All failing tests are in the pre-fill selected sets, so the tighter exact
  max-load did not introduce misses; the final output is byte-identical to baseline.

The extra subset-sum work therefore added CPU time without reducing simulated cost.

## Artifacts

- Candidate: `experiments/candidates/agent2-scheduler/`
- Modified scheduler: `experiments/candidates/agent2-scheduler/src/worker_scheduler.py`
- Dockerfile: `experiments/candidates/agent2-scheduler/Dockerfile` (root Dockerfile with
  `COPY tests.json /app/tests.json` removed; `maps/type_index.json.z` copied because the
  current root Dockerfile also requires it)
- Maps: `experiments/candidates/agent2-scheduler/maps/`
- Harness summary: `experiments/candidates/agent2-scheduler/evidence/harness_result.json`
- Per-seed outputs: `experiments/candidates/agent2-scheduler/evidence/output.seed{1,31337,90210}.jsonl`
- Baseline reference: `experiments/runtime/harness-v19-union-map/harness_result.json`

Nothing outside `experiments/candidates/agent2-scheduler/` was modified.
