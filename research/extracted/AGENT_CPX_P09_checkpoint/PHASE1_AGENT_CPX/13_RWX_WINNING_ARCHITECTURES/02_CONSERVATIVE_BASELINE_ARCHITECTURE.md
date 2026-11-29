# 02 — Architecture A: Conservative File-Level Baseline (P07 v1.0)

Role: the **floor and the fallback**. It is not a contender for first place (TI, file 01 §4). Every other architecture falls back to A's run-all branch or to A itself when it cannot decide.

## 1. Idea (AH)
Use file-level dependency closure, then run every test in every test file that can reach a changed file.
- A changed `sqlglot/X.py` reaches test files whose import closure contains X. The closure includes the dialect registry edges (`MODULE_BY_ATTRIBUTE` lazy loading) and `__init__` parents.
- A changed fixture path reaches test files that open that path, using a build-time open-trace.
- Any other changed file (non-Python outside `tests/fixtures`, setup files, unknown paths) leads to run-all.

## 2. Components and interfaces
| Component | Input | Output |
| --- | --- | --- |
| Patch header parser | unified diff bytes | set of changed paths (+ renames, deletions) |
| Path classifier | path | {source module, test file, fixture, other} |
| File-dependency map (precomputed) | — | `module → {test files}`, `fixture path/prefix → {test files}` |
| Selector | changed paths + map | set of test numbers (whole files), or RUN_ALL |
| Packer (= F) | test set + durations | workers (list of lists) |
| Emitter | workers | one JSON line per commit |

## 3. Data structures and complexity
- Map: dict of str → sorted int array. 58 test files, ≈110 source modules. Size ≈ tens of KB (TI).
- Header parsing is O(patch bytes). Lookup is O(changed paths × fan-out). Packing: see F.
- Memory: O(map).

## 4. Training / calibration / precomputed / runtime
- Training or calibration: none.
- Precomputed (build, allowed A1/A4): import closure per test file, obtained by *importing each test module under an import hook* in the build container. This is dynamic and therefore includes lazy dialect loads triggered at import. Plus the open-trace for fixtures.
- Runtime information used: patch headers + `tests.json` durations only.

## 5. Correctness assumptions
1. Every test that can fail imports (transitively) a changed module, or opens a changed fixture.
2. The registry edges collected at test import are complete. This is false for dialects loaded *inside* test bodies, so the open/import trace must run the test bodies, not just import them. That makes A depend on a full test run at build, as D does.
3. Tests are deterministic.

## 6. Failure modes
- Test-body-only lazy imports are missed if only module import is traced (static imports miss modules for 38/60 test files, E-P5-2b, VF).
- A fixture read through a computed path (`os.path.join(FIXTURES_DIR, name)`) is not visible statically. The open-trace solves it.
- Flaky tests (R-38, `test_generator_memory`).
- Edits to `tests/` helpers (`tests/helpers.py`), which every test file imports. These lead to run-all, which is correct but costly.

## 7. Relevance to the score (TI, E-P7-1 numbers)
- Whole-file granularity is decisive only for 4 files: the parser file costs 31.14 s, the executor 25.45 s, the optimizer 12.61 s and the generator 8.75 s. The other 54 files cost ≤ 3.82 s each.
- A core-module edit reaches most files → close to run-all (36.817 s).
- A never answers `[]` (it cannot prove harmlessness). Even with perfect file selection, harmless commits cost ≥ 2 s + file load.

## 8. Generalization risk
Low risk of misses for unseen change kinds, provided the traced closure is complete. Very high cost.

## 9. Fallback behaviour
A is the fallback. Its own fallback is RUN_ALL, packed by F at the best k (k = 4, 36.817 s).

## 10. Phase 2 experiment
X-05 (file 15): measure A's selection on the 30 samples + the synthetic corpus as the *control* row for every other architecture.
