# Independent mutation validation — protocol 05

## Candidate and scope

- Candidate under test: a snapshot of repository-root `src/` and `maps/maps.json.z` copied into image `rwx-mutval-candidate` at validation start (map SHA-256 `3e2743bad44ddf38d7bf6db9b8b5bba5709943f0af68d437ee4fc8e89f77ec2e`). This root tree is still unpromoted relative to the accepted v17 state. The root changed again during validation (`src/ast_analyzer.py` and the test count moved from 88 to 90 after the image was built), so this verdict applies to the snapshotted image, not to whatever is currently at root.
- Outside truth: deterministic source-derived mutations of the pinned sqlglot checkout `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. No sample patch text, patch IDs, edit-kind outcomes, or `answers.json` data were used as input.
- Raw logs and patches: `experiments/runtime/mutation-validation/` (git-ignored). Machine-readable verdicts: `analysis.json`, `summary.json`, `partial_results.json` in that directory.

## Method

1. Reset the pinned checkout with `git checkout -- . && git clean -fd` before every mutation.
2. Apply one explicit, deterministic edit (unique anchor asserted) from a fixed 12-item catalog; derive a unified diff with `git diff --no-ext-diff` (`git add -N` for the added malformed file).
3. Run the real product (`python -m src.main`, `PYTHONHASHSEED=31337`) against that single patch plus the official `tests.json`, and record its selected test numbers.
4. Run the real full suite in the same constrained container: `python -m pytest -q --tb=no -rf -p no:cacheprovider` with `SKIP_INTEGRATION=0`, 4 CPUs, 8 GB, 256 pids, no network.
5. Parse `FAILED`, `ERROR`, and `SUBFAILED[...]` node IDs, map them to catalog numbers through `tests.json`, and subtract the selected set. A missing failing test is a miss.
6. Recompute all verdicts from raw logs with `analyze.py`; the driver's first pass undercounted subtest-only failures and was corrected before reporting.

## Execution census

| Metric | Value |
|---|---|
| Mutations executed | 12 / 12 |
| Invalid anchors | 0 |
| Killed / OOM (exit 137) runs | 0 |
| Collection-error runs | 1 (M06, 56 collection errors from removed import) |
| Real failing catalog tests observed | 2 (M01), 1 (M03), 27 (M04), 119 (M05), 1 (M11) |
| Misses | 0 |
| Max full-suite wall | 147.74 s |

Pytest's own `failed` count is higher for M01/M03/M04/M05 because it counts individual subtest failures; the numbers above count distinct catalog test IDs, which is the unit the selector must select.

## Per-mutation verdicts

| ID | Category | Changed path | Selected | Real failures | Misses | Verdict |
|---|---|---|---:|---:|---:|---|
| M01 | constant change (dialect) | `sqlglot/dialects/postgres.py` | 1620 | 2 | 0 | PASS |
| M02 | constant change (serde) | `sqlglot/serde.py` | 1620 | 0 | 0 | PASS |
| M03 | class/module assignment | `sqlglot/optimizer/scope.py` | 1620 | 1 | 0 | PASS |
| M04 | function body | `sqlglot/serde.py` | 1620 | 27 | 0 | PASS |
| M05 | condition flip | `sqlglot/optimizer/scope.py` | 1620 | 119 | 0 | PASS |
| M06 | import change | `sqlglot/optimizer/scope.py` | 1620 | 0 (collection errors) | 0 | PASS (fallback) |
| M07 | fixture change | `tests/fixtures/optimizer/optimizer.sql` | 95 | 0 | 0 | PASS |
| M08 | comment-only / AST no-op | `sqlglot/serde.py` | 95 | 0 | 0 | PASS |
| M09 | whitespace no-op | `sqlglot/dialects/postgres.py` | 95 | 0 | 0 | PASS |
| M10 | malformed unknown source | `sqlglot/zz_mutation_unknown.py` | 1620 | 0 | 0 | PASS (fallback) |
| M11 | test-file assertion | `tests/test_optimizer.py` | 1620 | 1 | 0 | PASS |
| M12 | test-ID rename | `tests/test_optimizer.py` | 1620 | 0 | 0 | PASS |

## Missed-failure analysis

No missed failing test in any of the 12 mutations. The smallest generic correction for a miss is therefore not applicable. The two uncertainty cases behaved correctly without product edits: M06 (broken import) and M10 (malformed unknown source) both widened to the full catalog rather than narrowing on unparseable evidence. M08/M09 confirm AST-identical and whitespace-only edits narrow to source readers only; M12 produced no failing tests, so it does not by itself prove renamed-node-ID safety.

## Verdict

**PASS for this finite, source-derived mutation set against the snapshotted candidate image.** This is not a claim about the current root tree after its concurrent edits, the hidden set, the accepted v17 baseline, or any future mutation. No root product code was edited; no push, submission, or promotion was performed.
