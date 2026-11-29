# Agent 7 — Independent Red-Team Validation Report

Target: `experiments/candidates/v19_exact/` ("verified best candidate")
Date: 2026-11-22
Scope: read-only outside `experiments/agents/agent7/`. No root `src/`, `maps/`,
`Dockerfile`, `Makefile`, `tests/`, `release/`, or `experiments/candidates/` files were modified.

## 1. What was run (commands)

All paths below are relative to the repo root `/Users/srujansai/Desktop/RWX - Blast Radius`.
`AG = experiments/agents/agent7`.

Fresh artifacts dir (`AG/artifacts/`) populated with:
- `driver.py` (copy of `experiments/runtime/mutation-validation/driver.py`)
- `analyze.py` (copy of `experiments/runtime/mutation-validation/analyze.py`)
- `tests.json` (copy of `evaluation/sample/tests.json`; sha256
  `21257a93c58f4b0646c5122586d2141b4b340ad85b2f0bb251af3746de3f0dc2`, identical to
  the candidate's `tests.json`)

Build image (context = candidate snapshot, Dockerfile under agent dir):

```
docker build --platform linux/amd64 \
  -f "$AG/Dockerfile" \
  -t rwx-agent7-mutval:latest \
  experiments/candidates/v19_exact
```

`AG/Dockerfile`:
```
FROM rwx-v18-validation:latest
COPY src/ /app/src/
COPY maps/ /app/maps/
```
Built image ID `bf5336705e00` (978 MB). Verified `/app/src/main.py` sha256
`acb5cb32ab4665ce62ae80a09eeeb5607fc4d1f2c15b61d684c8d0eb10e83e77` matches the
candidate; `/app/maps/maps.json.z` = 908344 bytes; `/app/sqlglot` clean at `eb11aec4b`.

Driver run (7 assigned mutations, constrained container, fresh output dir):

```
docker run --rm --platform linux/amd64 --network none --cpus 4 \
  --memory 8g --memory-swap 8g \
  --volume "$AG/artifacts:/artifacts" \
  rwx-agent7-mutval:latest \
  python /artifacts/driver.py M01 M03 M04 M05 M11 M13 M14
```

Recompute verdicts from raw logs:

```
docker run --rm --platform linux/amd64 --network none \
  --volume "$AG/artifacts:/artifacts" \
  rwx-agent7-mutval:latest python /artifacts/analyze.py
```

## 2. Evidence paths (all under `AG/artifacts/`)

- `driver_run.log`, `analyze_run.log` — stdout of the two runs
- `summary.json` — raw driver result records
- `analysis.json` — recomputed verdicts from `analyze.py`
- `patches/M{01,03,04,05,11,13,14}.patch` — applied source-derived patches
- `selection/M*.jsonl` — selector output per mutation
- `pytest/M*.log` — raw pytest output (incl. `SUBFAILED` subtest lines)
- `failing_ids.py` / `failing_ids.txt` — catalogued failing test IDs
- `debug_select.py` / `debug_select.txt` — selector decision with **clean** source
- `debug_select_mutated.txt` — selector decision with **mutated** source (driver condition)
- `realistic_check.py` / `realistic_check.txt` — selector outcome under scorer conditions
- `realistic_check_nohash.py` / `realistic_check_nohash.txt` — same without `PYTHONHASHSEED`

## 3. Driver results (as executed)

| Mutant | Status | Killed (failing tests) | Selected | Misses | Driver verdict | Corrected verdict |
|---|---|---|---|---|---|---|
| M01 | EXECUTED | yes (2) | 1620/1620 | 0 | PASS | PASS |
| M03 | EXECUTED | yes (1) | 1620/1620 | 0 | PASS | PASS |
| M04 | EXECUTED | yes (27) | 1620/1620 | 0 | PASS | PASS |
| M05 | EXECUTED | yes (119) | 1620/1620 | 0 | PASS | PASS |
| M11 | EXECUTED | yes (1) | 1620/1620 | 0 | PASS | PASS |
| M13 | EXECUTED | yes (3) | 1620/1620 | 0 | PASS | PASS |
| M14 | EXECUTED | yes (4) | 1620/1620 | 0 | PASS | PASS |

- **Executed: 7/7.** **Invalid anchors / INVALID_ANCHOR: 0.** All 7 patches applied
  uniquely and each produced ≥1 catalogued failing test (mutants killed).
- `analyze.py` agreed with `summary.json` verdicts on all 7, with one correction: for
  M01 the driver's stricter `SUBFAILED\[[^\]]*\]` regex missed subtests whose label
  contains `]` (e.g. `col[1]`), reporting 1 failure; the corrected regex reports 2.
- Catalog total is 1620 tests; every mutation selected all 1620.

Real failing test IDs (from raw logs, corrected parsing):
- M01: `tests/dialects/test_postgres.py::TestPostgres::test_array_offset`,
  `tests/dialects/test_presto.py::TestPresto::test_presto`
- M03: `tests/test_optimizer.py::TestOptimizer::test_pushdown_projection`
- M04: 27 tests (databricks/dialect, executor TPC-DS/TPC-H, expressions, 18 optimizer
  tests, 4 serde tests) — full list in `failing_ids.txt`
- M05: 119 tests (executor, lineage, optimizer, bigquery/spark/snowflake/athena/duckdb/
  exasol/oracle dialects, schema, transforms) — full list in `failing_ids.txt`
- M11: `tests/test_optimizer.py::TestOptimizer::test_optimize`
- M13: `tests/test_optimizer.py::TestOptimizer::{test_normalize_identifiers,test_qualify_columns}`,
  `tests/test_serde.py::TestSerde::test_serde`
- M14: `tests/test_executor.py::TestExecutor::{test_execute_subqueries,test_execute_tpcds}`,
  `tests/test_optimizer.py::TestOptimizer::{test_eliminate_joins,test_optimize}`

Note: M11 mutates the test file's own assertion (`"x = 2"` → `"x = 3"`), so its kill is
self-referential rather than evidence about source-code blast radius.

## 4. Critical finding: the 0-miss result is a harness artifact

The driver applies each mutation **directly to `/app/sqlglot`** before invoking the
selector. The scorer does not: per `Makefile` `RUN_FLAGS`, `/app/sqlglot` stays clean and
patches are only mounted as files at `/data/commits`.

Reproduction (`debug_select.txt` vs `debug_select_mutated.txt`, M01 patch):

- Clean source: `analysis_status=coverage_hybrid`, `fallback_level=NONE`, selected **9**.
- Source with M01 applied: `analysis_status=change_analysis_uncertainty`,
  `fallback_level=FULL`, selected **1620** (all tests).

Because `CoverageSelector._full()` selects the entire suite on
`change_analysis_uncertainty`, the driver's mutated-source setup forces a FULL fallback
for every code mutation. Selecting 100% of tests guarantees 0 misses trivially; the
reported PASS values do **not** demonstrate blast-radius localization.

### Re-check under scorer conditions (clean source, patch files only)

`realistic_check.py` replays all 7 patches against a clean `/app/sqlglot`, runs
`python -m src.main` with cwd `/app`, and compares the selection to the real failing
test numbers parsed from the raw pytest logs:

| Mutant | Selected | Failing | Misses |
|---|---|---|---|
| M01 | 142 | 2 | **2** |
| M03 | 1613 | 1 | 0 |
| M04 | 1529 | 27 | 0 |
| M05 | 1613 | 119 | 0 |
| M11 | 260 | 1 | 0 |
| M13 | 1529 | 3 | 0 |
| M14 | 1438 | 4 | 0 |

M01 missed:
- `tests/dialects/test_postgres.py::TestPostgres::test_array_offset` (number 563)
- `tests/dialects/test_presto.py::TestPresto::test_presto` (number 617)

Both appear as real failures in `pytest/M01.log` (`FAILED ...test_array_offset` plus
`SUBFAILED[SELECT col[1] -> ...]` and `SUBFAILED[SELECT ELEMENT_AT(ARRAY[1,2,3],4) ->
postgres] ...test_presto`; pytest summary `6 failed`). Under `SCORING.md`, each miss
costs 300 s, so this mutation would incur a **600 s miss penalty**. Result is identical
with and without `PYTHONHASHSEED=31337` (`realistic_check.txt`,
`realistic_check_nohash.txt`).

Likely root cause: the dialect-constant change `INDEX_OFFSET = 1 -> 0` in
`sqlglot/dialects/postgres.py` is not mapped by `maps.json.z` to the postgres/presto
array-offset tests, so the localized selection omits them. The FULL fallback in the
driver masks this gap.

## 5. Release recommendation

**DO NOT release v19_exact on the strength of this mutation run.** The driver-scale
result (7/7 executed, 7/7 killed, 0 invalid, 0 recorded misses) is formally green but
is not valid evidence: the harness mutates the live source tree, which drives the
candidate into a full-suite fallback and makes "0 misses" unavoidable.

Before release:
1. Fix the mutation-validation harness to keep `/app/sqlglot` clean and supply each
   mutation only as a patch file in `/data/commits`, matching the scorer, then re-run.
2. Close the M01 coverage gap (dialect constant/line mapping for postgres
   `INDEX_OFFSET` and its cross-dialect presto reader); otherwise a 600 s penalty is
   expected for that class of change.
3. Treat the M11 "kill" as non-informative (test-file assertion edit) and exclude it
   from kill-rate claims, or replace it with a source-level equivalent.

If a decision is required solely from the driver run as specified: it passes, but with
the explicit caveat that the pass is vacuous and the realistic re-check found a real
miss.
