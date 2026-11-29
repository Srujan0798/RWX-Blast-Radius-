# v28 — AST-dialect precision for class-constant changes (A3/A4)

## TASK / ACTION

Determine whether the v26 `ast_dialect_tests` union (fired by the real-AST
class-level literal-constant gate) can be narrowed with **finer source-derived
evidence** while keeping **ALL known failing tests selected**. Work only in
`experiments/candidates/v28-dialect-precision/`; never edit root `src/`,
`tests/`, `maps/`, `Dockerfile`, `release/`, or ledgers.

**ACTION:** implemented 8 hypotheses (H0 + 7 genuinely distinct narrowings),
scored each, and ran M01 + A7 probes plus the full recorded mutation battery.
Promoted **HG** (adaptive symbol-reference / name-token narrowing):
**124.757 s vs v26 127.763 s (−3.006 s), 0 sample misses, 95/95 tests,
byte-identical 3-seed Docker output, all known failing tests selected.**

## SETUP / BASE VERIFICATION

- Base snapshot copied from `experiments/candidates/v26-narrow-astdialect/`
  (certified v26: 127.763 s, 0 misses, 95/95). The task said "current root =
  certified v26", but live root `src/coverage_selector.py` had drifted (the
  concurrent writer removed the v26 `ast_dialect_tests` union; root selector
  sha `31daba65…` vs certified `d8dfab40…`). The certified v26 candidate map is
  byte-identical to root's (`0c93aadf…`), so the certified v26 *candidate* was
  used, not the drifted root. Root was never written.
- Pinned source verified before and after every step:
  `HEAD=eb11aec4be8cb2122afe713a4816662c3f0fb2fa`, `git status --porcelain`
  = 0 lines.
- Baseline reproduced exactly with the root fast tool:
  `python3 build/local_score.py --src-root <cand> --root <cand> --source-root <pinned> --detail`
  → `TOTAL simulated seconds: 127.763`.

## HYPOTHESES (all distinct evidence sources)

| ID | Evidence used to narrow `ast_dialect_tests[stem]` |
|---|---|
| H0 | v26 baseline: full set when class-literal gate fires (control) |
| HA | **Execution-union intersection**: keep only tests that execute any line of the dialect module (union of `files[sqlglot/{dialects,parsers,generators}/<stem>.py].file`) |
| HB | **Fixture dialect markers only**: keep only tests accessing a fixture file carrying `# dialect: <stem>` |
| HC | **Class-attribute name semantics**: tokenize the changed constant name (e.g. `INDEX_OFFSET`→{index, offset}, `NUMERIC_ESCAPES`→{numeric, escape}); keep tests whose own function source contains any token |
| HD | **Call-graph / symbol references from pinned source**: keep tests that execute a source line that *reads* the changed constant (`ast.Load` of `Attribute`/`Name`), via `line_maps` |
| HE | **AST attribute reference in test files**: keep tests whose function AST contains an `Attribute` or string `Constant` equal to the exact constant name |
| HF | Union of HC and HD signals (multi-signal, conservative) |
| HG | **Adaptive**: use HD when its hit set is discriminating (≤50% of the full set); when HD is degenerate (e.g. `NUMERIC_ESCAPES` passes through `tokens.py:606`, covering 1564 tests), fall back to HC |

Evidence is **precomputed from the pinned source** into three extra map fields
(`evidence_token_vocab`, `evidence_func_tokens`, `evidence_constant_refs`) by
`build/build_dialect_evidence.py`; product code does zero runtime source
parsing, so CPU stays at baseline (~0.69 s in-process, 1.445 s in-container).

## COMMANDS

```bash
CAND="experiments/candidates/v28-dialect-precision"
SRC="/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot"

# base + all hypotheses (score + M01/A7 checks, per-commit costs)
python3 build/local_score.py --src-root "$CAND" --root "$CAND" --source-root "$SRC" --detail
(cd "$CAND" && python3 build/build_dialect_evidence.py && python3 build/eval_v28.py --json /tmp/v28-eval-final.json)

# promoted candidate gates
(cd "$CAND" && python3 -m unittest discover -s tests)
python3 build/local_score.py --src-root "$CAND" --root "$CAND" --source-root "$SRC"
python3 build/local_run.py --src-root "$CAND" --root "$CAND" --source-root "$SRC" --output /tmp/v28-out.jsonl
(cd "$CAND" && python3 build/check_full_mutations.py)

# Docker harness (OUTPUT DIR MUST BE ABSOLUTE — see PROBLEM)
docker build --platform linux/amd64 -t rwx-v28-hg "$CAND"
python3 build/candidate_harness.py --image rwx-v28-hg --skip-build \
  --output-dir "$PWD/$CAND/evidence" --benchmark-id V28-HG --source-revision v28 \
  --architecture-version v26_plus_adaptive_dialect_evidence \
  --mutation-evidence "$PWD/$CAND/evidence/mutation_evidence.json"
```

## SCORES AND MISS CHECKS

All scores are the exact simulated seconds (root `score.py`), 30-commit sample.
Mutation check = every required real-failing test present in the selection.
Full JSON: `/tmp/v28-eval-final.json`.

| ID | Score (s) | Savings | 4d63 (snowflake) | 535z (tsql) | M01 | A7C1 | A7C2 | A7C3 | Verdict |
|---|---:|---:|---:|---:|---|---|---|---|---|
| H0 | 127.763 | 0 | 9.477 (437) | 7.790 (234) | OK | OK | OK | OK | control |
| HA | 127.731 | 0.032 | 9.454 (428) | 7.781 (232) | OK | OK | OK | OK | PASS, no useful gain |
| HB | 124.459 | 3.304 | 8.968 (323) | 4.995 (97) | **MISS #563,#617** | **MISS #91** | **MISS #563,#1601** | **MISS #476** | **REJECT** |
| HC | 126.225 | 1.538 | 9.007 (330) | 6.722 (133) | OK | OK | OK | OK | PASS |
| HD | 125.227 | 2.536 | 9.477 (437) | 5.254 (103) | OK | OK | OK | OK | PASS |
| HE | 124.459 | 3.304 | 8.968 (323) | 4.995 (97) | **MISS #563,#617** | **MISS #91** | **MISS #563,#1601** | **MISS #476** | **REJECT** |
| HF | 126.695 | 1.068 | 9.477 (437) | 6.722 (133) | OK | OK | OK | OK | PASS |
| **HG** | **124.757** | **3.006** | **9.007 (330)** | **5.254 (103)** | **OK** | **OK** | **OK** | **OK** | **PROMOTED** |

Parenthetical numbers are selected-test counts. The theoretical floor with the
entire AST dialect union removed is 124.459 s, so HG recovers 3.006 of the
possible 3.304 s (0.298 s from the floor).

### Why the rejects

- **HB** (fixture markers) and **HE** (exact attribute-name AST reference) both
  give the largest apparent gain but drop every one of the five required
  offset/div probes. `#563`, `#91`, `#1601` reference the string "offset" in
  their log assertions, not the literal `INDEX_OFFSET`; `#617` is an e2e test;
  `#476` is `test_safe_div`. Neither signal reaches them.
- **HA** barely narrows the two expensive stems (snowflake 313→300, tsql
  140→138): most ast-dialect tests also execute lines of the dialect module,
  so the exec union is almost the full set.
- **HC** is safe but keeps 35 tsql tests (HD keeps 7); **HD** is safe but its
  snowflake evidence is degenerate (a generic pass-through line covers 1564
  tests). **HG** takes HD where it discriminates and HC where it does not.

## PROMOTED CANDIDATE (HG) — EVIDENCE

- Unit tests: **95/95 OK** (candidate tests, and in-container harness).
- Local sample: **124.757 s, 0 misses** (`local_score` + `local_run` with the
  root tools, explicit `--source-root`).
- M01 selected 21, required `[563, 617]`, missing `[]` → OK (this is the
  previously missed `test_array_offset` / `test_presto` pair).
- A7C1 (clickhouse `INDEX_OFFSET`) selected 12, required `[91]`, missing `[]`.
- A7C2 (presto `INDEX_OFFSET`) selected 22, required `[563, 1601]`, missing `[]`.
- A7C3 (mysql `SAFE_DIVISION`) selected 31, required `[476]`, missing `[]`.
- Full recorded battery (`evidence/known_mutation_check.json`): M01, M03, M04,
  M05, M11, M13, M14 and A7C1–C3 all `missing=[]`, `ALL_OK True`.
- Docker harness gates: build, unit_tests, valid_output, zero_misses,
  byte_identical (seeds 1/31337/90210), stdout_under_2mb, probe_ok — all true →
  `VERIFIED_ZERO_MISS`. Selected test count 5571; in-container CPU 1.445 s;
  peak RSS 180.4 MB; median wall 1.432 s.
- Harness ledger row:
  `V28-HG,v28,v26_plus_adaptive_dialect_evidence,one_command_harness_constrained_amd64,sample_30_commits,adaptive,5571,0,124.757,124.757,1.445,1.432,180.4,VERIFIED_ZERO_MISS,sha256=be88faa595a52bd48222dbc7322fce1a37f0b515f6a6f684d15b20739a1032d8;tests=95;seeds=1-31337-90210;stdout_bytes=26121;mutation=provided`
- **Docker stdout SHA-256:** `be88faa595a52bd48222dbc7322fce1a37f0b515f6a6f684d15b20739a1032d8`
- **Release ZIP SHA-256:** `c1e06437a1a1cdf34e0d04a22b848890e2625b0e6664703730f2045461a2a438`
  (`RWX_BLAST_RADIUS_V28.zip`, sidecar `RWX_BLAST_RADIUS_V28.SHA256.txt`).
  Clean-extract check: 95/95 tests, 124.757 s, 0 misses.
- Candidate hashes: `src/coverage_selector.py` sha256
  `f10a5680255a14ae5c9ae70cbb129248983c69bf55a143920386266983ed2d2b`;
  `maps/maps.json.z` sha256 `6be0af43c5de6600a86f657d1429be8d5090d33aa5edd38ea74915d1fdf3d8e4`.
- Evidence files: `evidence/harness_result.json`,
  `evidence/mutation_evidence.json`, `evidence/known_mutation_check.json`,
  `evidence/output.seed{1,31337,90210}.jsonl`.

## PROBLEM / LIMITS

- Live root `src/coverage_selector.py` is drifted (v26 union removed by the
  documented concurrent writer). The certified v26 candidate was used as base;
  root was not edited and must be re-verified before any integration.
- `build/candidate_harness.py` crashes with `TypeError: unsupported format
  string passed to NoneType.__format__` if `--output-dir` is a **relative**
  path: it passes that relative path to `score.py` while `run_command` uses
  `cwd=ROOT`, so scoring silently fails and `base_seconds` is None. Use an
  absolute `--output-dir`. This is a harness bug, not a candidate defect.
- HG is validated against the 30-commit sample, M01, A7C1–C3 and the recorded
  M03–M14 failing IDs. It has not been tested against a fresh independent
  mutation battery beyond those. The keyword fallback (HC) is text-derived and
  could in principle miss a hidden test that neither references the constant
  name tokens nor executes a reading line; the gate only fires on class-level
  literal-constant dialect changes, and the conservative full set is kept when
  evidence fields are absent.
- Remaining gap to the local oracle (94.351 s) is dominated by zero-failure
  commits with no permitted baseline signal.

## NEXT ACTION

Do **not** integrate into root (explicitly out of scope). If authorized:
(1) re-verify root integrity, then port HG + the evidence map fields;
(2) run an independent dialect class-constant mutation battery (new constants,
new dialects) against HG before promotion;
(3) consider whether the same evidence fields can tighten non-dialect
structural selections without new misses.
