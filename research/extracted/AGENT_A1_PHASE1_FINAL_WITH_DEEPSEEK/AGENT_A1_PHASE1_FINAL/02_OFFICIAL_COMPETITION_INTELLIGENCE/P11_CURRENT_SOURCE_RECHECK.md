# P11 current official source recheck — 2026-11-21

Sources reviewed:
- Official RWX challenge: https://www.joinbuilders.org/buildathon/tracks/blast-radius
- Official scoring: https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1

## Competition identity and baseline

The track asks entrants to select appropriate regression tests for each patch and assign selected tests to up to eight workers. The pinned sqlglot base revision is `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. The challenge page documents a starter `make sample` flow, Docker-based environment and Python 3.9+ requirement. It lists a baseline of 1,614.1 simulated seconds for running all tests across three workers. This is simulated cost; it must not be represented as including selector CPU.

## Score equation

For commit `i`, each test duration is rounded to integer milliseconds: `d_t = round(seconds_t * 1000)`. Worker load is the sum of durations assigned to that worker. With `k_i` non-empty workers:

- `cost_i = 0` if no workers;
- otherwise `cost_i = max_j(load_ij)/1000 + 2*k_i` seconds;
- `miss_i = 1` if at least one known failing test is omitted, else 0;
- `simulated = sum_i(cost_i) + 300*sum_i(miss_i)`;
- `total = simulated + container_user_CPU_seconds + container_system_CPU_seconds`.

All three image runs must be valid. The middle total is rounded to one decimal using the specified half-up procedure. Build CPU is excluded; selector CPU during runtime is included. `make sample` does not measure CPU.

## Input/output contract (as read from scoring specification)

`/data/tests.json` contains tests with sequential numbered IDs starting at zero and no gaps; entries have ID/path/seconds. A skipped list contains tests with no test number; these cannot fail. Every commit patch is independent against the pinned base. Sample answers provide failing IDs and kind; they must remain external to the product.

Stdout consists of one JSON object per line with exactly keys `commit` and `workers`. Commit IDs must be known and unique; every commit needs one line; line order may vary. `workers` is a list of lists of whole-number test IDs; IDs must be valid and not duplicated within or across workers. Empty workers are dropped before counting; maximum eight non-empty workers. UTF-8 required, ≤2 MB, BOM not stripped. A trailing newline is accepted; `NaN`/`Infinity` are invalid JSON.

## Runtime/build envelope

| Constraint | Official specification |
|---|---:|
| Build | 4 CPUs, 8 GB RAM, 10 min |
| Runtime | 2 CPUs, 4 GB RAM |
| Practice / final runtime | 3 min / 4.5 min |
| Network at runtime | None |
| User / HOME | `nobody` / `/tmp` |
| Filesystem | Read-only; empty 64 MB `/tmp` |
| Process cap | 256 |
| Repository / stdout | 20 MB / 2 MB |

## Compliance interpretation

The challenge page expressly allows baseline-derived coverage, import and fixture maps, and running sqlglot tests at build time. It does not explicitly list every AST, accessed-name, symbol, bytecode or runtime-instrumentation artifact. A1 therefore treats those additional structures as unresolved pending organizer clarification; they are not in the initial candidate. No answer-derived mapping, hidden-label lookup, runtime network call or external service belongs in the product.

## Competitive snapshot reconciliation

The older P03 snapshot recorded 218 teams; a later page capture used during the P11 recheck showed 264 teams. These are timestamped observations from a volatile board, not contradictory static facts. Preserve each date and do not treat either as current after its capture.

## Verification boundary

These are source-derived facts, not local execution results. The official starter archive, Docker image, evaluator binary and actual runtime measurements remain to be inspected and reproduced in Phase 2.
