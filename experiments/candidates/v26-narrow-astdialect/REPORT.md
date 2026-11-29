# v26 — Narrowing `ast_dialect_tests` (A2 / selection algorithm)

## TASK / ACTION

Find a **safe narrowing** of the v25 `ast_dialect_tests` union that keeps M01
(`#563`, `#617`) and all three A7 dialect class-constant probes, runs 95/95 unit
tests, and scores strictly below the verified v25 **129.178 s** with **0 sample
misses**. Consider at least 3 distinct hypotheses; reject any that misses.
Work only in `experiments/candidates/v26-narrow-astdialect/`.

**ACTION:** implemented and promoted **H3b** — a *trigger* narrowing that keeps
the full `ast_dialect_tests` sets but only unions them when the structural
dialect/parser/generator change is a **class-level literal-constant assignment**
(real AST diff), not a function-body/dict-with-calls change.

## SETUP (base snapshot)

- Candidate copied from `experiments/candidates/v25-root-plus-h4/` (certified v25
  snapshot: 129.178 s, 0 misses, 95 tests), not from live root: the documented
  concurrent writer had already drifted root `src/coverage_selector.py` (it
  removed the v25 `ast_dialect_tests` union) and root `src/graph_engine.py`
  during this session. Candidate map is byte-identical to root's certified map
  (`maps.json.z` sha256 `9280aaf4…34dc`).
- Pinned source verified clean: `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`,
  0 dirty lines, before and after all experiments.
- Baseline reproduced exactly: `129.178 s`, 0 misses.

## HYPOTHESES AND VERDICTS

All evaluated with `build/eval_hypotheses.py` (in this candidate dir). Mutation
check = does the selected set contain every required failing test ID from M01 /
A7C1 / A7C2 / A7C3.

| ID | Narrowing | Score (s) | Savings | M01 | A7C1 | A7C2 | A7C3 | Verdict |
|---|---|---:|---:|---|---|---|---|---|
| H0 | v25 baseline (no change) | 129.178 | 0 | OK | OK | OK | OK | baseline |
| H1 | keep only `tests/dialects/*` tests | 128.387 | 0.791 | OK | OK | **MISS #1601** | OK | **REJECT** |
| H1b | `tests/dialects/*` **+** `tests/test_transpile.py` | 128.396 | 0.782 | OK | OK | OK | OK | PASS (not promoted) |
| H2 | AST-literal `self.dialect("X")` contexts only, drop `# dialect:` fixture markers | 129.178 | 0 | OK | OK | OK | OK | **REJECT** (no gain) |
| H3 | any class-level assignment change (real AST) | 129.178 | 0 | OK | OK | OK | OK | **REJECT** (no gain) |
| **H3b** | **class-level *literal-constant* assignment change only** | **127.763** | **1.415** | **OK** | **OK** | **OK** | **OK** | **PROMOTED** |
| H4 | file basename `test_<stem>.py` or small shared-contract allowlist | 125.861 | 3.317 | **MISS #617** | OK | **MISS #563** | OK | **REJECT** |
| H1b+H2 | both test-set filters | 128.396 | 0.782 | OK | OK | OK | OK | PASS (not promoted) |
| H1b+H2+H3b | all three | 127.125 | 2.053 | OK | OK | OK | OK | PASS (not promoted) |

### Why rejected

- **H1** saves 0.791 s but drops `#1601`
  (`tests/test_transpile.py::TestTranspile::test_index_offset`) from the presto
  set, which A7C2 needs. The transpile contract test is not under
  `tests/dialects/`. H1b repairs this and passes.
- **H2** removes 2–9 fixture-marker-only tests per stem (e.g. postgres 254→248,
  presto 155→151), and all five required failing tests are in the literal part;
  but the same commits select those tests through other map paths, so the
  simulated score is unchanged. Safe but useless as a narrowing here.
- **H3** is too broad: it also fires on class-level dicts whose *values* contain
  lambdas/calls (`DremioParser.FUNCTIONS`, `SingleStoreParser.SHOW_PARSERS`), so
  it never suppresses the four sample dialect unions (0 s gain).
- **H4** is the biggest apparent gain (3.317 s) but is unsafe: for a postgres
  change, `#617` lives in `test_presto.py` (basename mismatch); for a presto
  change, `#563` lives in `test_postgres.py`. Two of four required tests are
  lost. This is the "naive narrowing causes misses" failure mode from HANDOFF §5.

### Why H3b over the higher-scoring H1b_H3b (127.125 s)

H3b is a **trigger** narrowing: it never deletes a test that the M01/A7 fix
needs; it only declines to fire the union for changes that do not match the
defect signature. H1b additionally deletes non-`tests/dialects` optimizer/
lineage/parser tests from the union (24 snowflake, 8 tsql, 1 dremio on the
sample). Those tests reference the dialect by string literal and could be
legitimate fallout of a class-constant change on hidden commits, so the extra
0.638 s is not worth the broader coverage reduction. H3b is the safest candidate
with a strict score improvement.

## H3b IMPLEMENTATION (candidate only)

- `src/coverage_selector.py:32-59` — `_is_literal_value()` and
  `_class_literal_constants()` (AST walk of class-level `Assign`/`AnnAssign`
  whose value contains no `Call`, `Lambda`, comprehensions, `Subscript`, etc.).
- `src/coverage_selector.py:245-246` — union `ast_dialect_tests[stem]` only when
  `self._class_literal_constant_changed(analysis)` is true.
- `src/coverage_selector.py:249-252` — compares pre/post class-literal-constant
  maps from the already-computed `FileAnalysis` (no new source reads, no extra
  I/O, no map change).

Effect on the four structural sample commits: 4d63 (snowflake `NUMERIC_ESCAPES`
literal) and 535z (tsql `WEEK_OFFSET`) still fire; 6ze8 (dremio lambda/call in
`FUNCTIONS`) and gbav (singlestore `_show_parser(...)` calls in
`SHOW_PARSERS`) no longer fire. Selected-test delta: −13 (6ze8), −12 (gbav).

## COMMANDS AND EVIDENCE

```bash
# baseline reproduction (candidate src + candidate map, pinned source)
python3 build/local_score.py --src-root experiments/candidates/v26-narrow-astdialect \
  --root experiments/candidates/v26-narrow-astdialect \
  --source-root /var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot --detail
# TOTAL simulated seconds: 129.178

# all hypotheses (in candidate dir)
python3 build/eval_hypotheses.py --json /tmp/v26-eval2.json

# final candidate checks (in candidate dir)
python3 -m unittest discover -s tests          # Ran 95 tests ... OK
python3 /Users/srujansai/Desktop/RWX\ -\ Blast\ Radius/build/local_score.py \
  --src-root . --root . --source-root /var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot
# TOTAL simulated seconds: 127.763

python3 /Users/srujansai/Desktop/RWX\ -\ Blast\ Radius/build/local_run.py \
  --src-root experiments/candidates/v26-narrow-astdialect \
  --root experiments/candidates/v26-narrow-astdialect \
  --source-root /var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot \
  --output /tmp/v26-out.jsonl
# Simulated: 127.763 s ; Misses: 0

# Docker harness from candidate dir
docker build --platform linux/amd64 -t rwx-v26 .
python3 build/candidate_harness.py --image rwx-v26 --skip-build --output-dir evidence \
  --benchmark-id V26-H3B --source-revision v26 \
  --architecture-version v25_plus_class_literal_gate \
  --mutation-evidence evidence/mutation_evidence.json
```

### Final verified results

- Unit tests: **95/95 OK**.
- Local sample: **127.763 s**, **0 misses** (vs 129.178 s baseline → **−1.415 s**).
- M01: selected 254, required `[563, 617]`, missing `[]` → OK.
- A7C1 (clickhouse `INDEX_OFFSET`): selected 118, required `[91]`, missing `[]` → OK.
- A7C2 (presto `INDEX_OFFSET`): selected 156, required `[563, 1601]`, missing `[]` → OK.
- A7C3 (mysql `SAFE_DIVISION`): selected 168, required `[476]`, missing `[]` → OK.
- Docker harness gates: `build`, `unit_tests`, `valid_output`, `zero_misses`,
  `byte_identical` (seeds 1/31337/90210), `stdout_under_2mb`, `probe_ok` —
  all **true** → `VERIFIED_ZERO_MISS`.
- Harness ledger row:
  `V26-H3B,v26,v25_plus_class_literal_gate,one_command_harness_constrained_amd64,sample_30_commits,adaptive,5809,0,127.763,127.763,1.267,1.393,178.7,VERIFIED_ZERO_MISS,sha256=bb7baf0a39ace9821fd63785cafd0a6de743c441ac7ee0b95d1de864eac5f894;tests=95;seeds=1-31337-90210;stdout_bytes=27116;mutation=provided`
- **stdout SHA-256: `bb7baf0a39ace9821fd63785cafd0a6de743c441ac7ee0b95d1de864eac5f894`**
- Candidate source hash: `src/coverage_selector.py` sha256
  `fc6d2043b273e31da12a36618ad3bcdabd48bc8e`; map unchanged
  `9280aaf4027afcd3bba169c172bc4c5ecd5d34dc`.
- Evidence files: `evidence/harness_result.json`,
  `evidence/mutation_evidence.json`.

## PROBLEM / LIMITS

- The candidate snapshot avoids the live-root concurrent writer; root was never
  edited. Live root `src/coverage_selector.py` currently lacks the v25 union
  (external drift) and must be re-verified before any future integration.
- H3b is validated against M01 + 3 A7 probes and the 30-commit sample; it has not
  been tested against an independent full-suite mutation battery beyond those.
- The gate requires a pre/post AST from change analysis; when `source_root` is
  unavailable the union is skipped. This matches the existing conservative
  design and does not affect the Docker path.
- Gain (1.415 s) is small relative to the 34.8 s gap to the local oracle
  (94.351 s); the remaining gap is dominated by zero-failure commits with no
  permitted baseline signal.

## NEXT ACTION

Do **not** integrate into root (explicitly out of scope). If a follow-up is
authorized: (1) build an independent mutation battery of additional dialect
class-literal changes and verify H3b still selects their failing tests;
(2) evaluate whether a *symbol-level* narrowing (union only dialect tests whose
AST literal maps to the changed constant) can safely recover more of the gap
than H1b-style test-set filtering; (3) re-verify root integrity before any
promotion.
