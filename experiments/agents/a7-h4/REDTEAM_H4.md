# A7 independent red-team report — H4 (`v24-m01-fix`) vs base v22

## Scope / constraints
- Read-only on repo root. Writes only under `/tmp/a7-validation/` and `experiments/agents/a7-h4/`.
- Pinned source `/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot` verified clean before and after: HEAD `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`, `git status --porcelain` = 0 lines.
- No Docker. Patches are staged only as `/data/commits`-style files; `CoverageSelector` reads the clean source root and reconstructs post-image ASTs in memory via `change_analysis.SourceApplicator.apply_hunks`.
- Real pytest probes for my own hypotheses ran on a disposable **copy** at `/tmp/a7-validation/probe-src`.

## Commands
```bash
mkdir -p /tmp/a7-validation /tmp/a7-validation/v22base experiments/agents/a7-h4
unzip -o -q "release/RWX_BLAST_RADIUS_FINAL.zip" -d /tmp/a7-validation/v22base
python3 -c 'import subprocess as s; r="/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot"; print(s.check_output(["git","-C",r,"rev-parse","HEAD"]).strip(), len(s.check_output(["git","-C",r,"status","--porcelain"]).splitlines()))'
python3 experiments/agents/a7-h4/a7_runner.py --phase all          # both candidates, known + own mutations
python3 experiments/agents/a7-h4/probe_pytest.py                   # targeted pytest on copied source
```
Runner: `experiments/agents/a7-h4/a7_runner.py`; raw output: `runner_results_all_v22_v24.json`; probe logs: `pytest/A7*.log`; own patches: `own_patches/A7C*.patch`.

Method detail: for each candidate I load its own `src` package and its own `maps/maps.json.z` (v22 = extracted release zip, v24 = candidate dir), build `TestMetadata` from repo-root `tests.json` (1620 tests; not shipped in the release zip), stage one patch at a time in `/tmp/a7-validation/a7_data/commits/`, call `patch_parser.parse_all_patches` → `changeset.build_all_changesets` → `CoverageSelector(tests, map_path, source_root=pinned).select_tests(cs)`. Failing node IDs come from the agent7 pytest logs, parsed with `^(FAILED|ERROR)\s+(\S+)\s*-` or greedy `^SUBFAILED\[.*\]\s+(\S+)`. The greedy form matters: `failing_ids.py` uses `[^\]]*`, which mis-parses nested labels like `SUBFAILED[SELECT col[1] -> presto] ...` and silently drops M01's #617.

## Known mutations (recorded real pytest logs)
| Mutation | real failing | v22 selected / hit / missed | v24 selected / hit / missed | fallback |
|---|---:|---:|---:|---|
| M01 postgres `INDEX_OFFSET` | 2 | 9 / 0 / **2** | 254 / 2 / **0** | none both |
| M03 scope `ROW_LEVEL_AGG_FUNCS` | 1 | 738 / 1 / 0 | 738 / 1 / 0 | none both |
| M04 serde `i = 0` | 27 | 37 / 27 / 0 | 37 / 27 / 0 | none both |
| M05 scope `_ensure_collected` | 120 | 582 / 120 / 0 | 582 / 120 / 0 | none both |
| M11 test assertion | 1 | 167 / 1 / 0 | 167 / 1 / 0 | none both |
| M13 serde comments gate | 3 | 37 / 3 / 0 | 37 / 3 / 0 | none both |
| M14 eliminate_joins `and`→`or` | 4 | 79 / 4 / 0 | 79 / 4 / 0 | none both |

v22 M01 missed test IDs (both also confirmed present in v24's `ast_dialect_tests`):
- `tests/dialects/test_postgres.py::TestPostgres::test_array_offset` (#563)
- `tests/dialects/test_presto.py::TestPresto::test_presto` (#617)

For M03–M14 the two selectors are byte-identical in selection set; only M01 changes.

## Own dialect class-constant probes (3 hypotheses)
Patches generated with `difflib.unified_diff` against the clean pinned source; apply verified (`apply_status=ok`, `ast_identical=false`, no parse/apply errors). Real pytest was run on the copy, not the pinned tree.

| ID | Mutation | Targeted pytest result on copy | v22 selected / hits | v24 selected / hits |
|---|---|---|---:|---:|
| A7C1 | `sqlglot/dialects/clickhouse.py` `INDEX_OFFSET 1→0` | `FAILED tests/dialects/test_clickhouse.py::TestClickhouse::test_array_offset` (#91); 5 failed (subtests), 1 passed; control clean = pass | 4 / **0** | 118 / **1** |
| A7C2 | `sqlglot/dialects/presto.py` `INDEX_OFFSET 1→0` | `FAILED .../test_postgres.py::TestPostgres::test_array_offset` (#563) + `FAILED tests/test_transpile.py::TestTranspile::test_index_offset` (#1601); 3 failed, 1 passed; control clean = pass | 5 / **0** | 156 / **2** |
| A7C3 | `sqlglot/dialects/mysql.py` `SAFE_DIVISION True→False` | 13 `SUBFAILED` subtests inside `tests/dialects/test_mysql.py::TestMySQL::test_safe_div` (#476); parent test reported passed; control clean = pass | 5 / **0** | 168 / **1** |

`test_presto` (#617) did **not** fail under A7C2's targeted run, so it is not claimed there. An earlier bigquery `WEEK_OFFSET` hypothesis produced no mutation-induced failures (only environment-related `test_lazy_load` failure also present on clean source) and was discarded, not reported as evidence.

Root cause seen in selections: for a class-level constant change in `sqlglot/dialects/*.py`, v22 selects only a handful of optimizer tests (the `files[...]` coverage of the dialect module itself does not contain the dialect test nodes); v24 additionally unions `ast_dialect_tests[stem]` (postgres 254, clickhouse 118, presto 155, mysql 168), which contains those nodes.

## Verdict
**H4 is safer than v22 on the evidence available.** It fixes the demonstrated M01 generalization defect (2 → 0 missed real failures) with no regression on the other six recorded mutations, and it covers all confirmed failing tests for three independently constructed dialect class-constant mutations where v22 misses 1–2 each. Cost observed in the supplied context: 153.002s vs 148.283s sample wall time; this replay is a selection-set analysis (no full H4 end-to-end pytest rerun), so the safety claim is about which real failing tests are selected, not a new timing measurement.

## Problems / limits
- Agent7's `failing_ids.py` non-greedy `SUBFAILED[...]` regex undercounts M01 by one (#617) and M05 by one; used greedy parser here.
- `ast_dialect_tests` is trusted from the v24 map; I verified membership of the failing nodes but did not independently rebuild all 1620 entries.
- Targeted probes prove the listed node IDs fail; they are not exhaustive full-suite failure listings for A7C1–A7C3.

## Next action
Promote H4's `ast_dialect_tests` union for structural dialect changes; run a full end-to-end H4 pytest validation (not just selection replay) before final ship.
