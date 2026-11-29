# IR-010 Blast Radius proof-of-work (carried forward) — EXPERIMENTALLY VALIDATED [sandbox-py3.14]

Environment: Linux sandbox, Python 3.14.8 (official labelling image is python:3.13-slim; outcomes indicative), sqlglot @ eb11aec, packages from requirements.lock where installable.

| Measurement | Result | Command / method |
| --- | --- | --- |
| Full suite, SKIP_INTEGRATION=0, under coverage | 1,621 passed, 25,454 subtests, 219 s | `coverage run -m pytest tests` with dynamic_context=test_function |
| Tests mapped by coverage | 1,614 / 1,620 | context → tests.json id |
| Sample oracle (perfect selection, best split for 1..8 workers) | 94.351 s / 30 commits | `poc/evalsel.py` cost() on answers.json |
| Full suite recorded seconds | 103.047 s, 1,620 tests | tests.json |
| Selector v0 (changed lines → covering tests) | 96.8 s simulated, **6 misses** (1,896.8 s total) | `poc/evalsel.py` |
| Selector v1 (+ class/module-level edits → all tests touching the file) | 167.7 s, **5 misses** | `poc/evalsel2.py` |
| Selector v2 (+ coverage rebuilt with test_optimizer's spawn process pool replaced in-process) | 170.2 s, **4 misses** (1,370.2 s) | `poc/evalsel3.py` |

Root causes (EXPERIMENTALLY VALIDATED by inspection of the missed cases):
1. `tests/test_optimizer.py` runs fixture checks in `ProcessPoolExecutor(mp_context=spawn)`, which is invisible to coverage.
2. Class-body and module-level lines execute at import time and are credited to the first importer (commit 535z: `TSQL.WEEK_OFFSET`).
3. Attribute and dict-key reads are not line events.
4. The fixture-to-test mapping by file name is too narrow (commit nwnx).

Open (TECHNICAL HYPOTHESIS): an attribute/dict-key access map plus a fixture-read map will remove the remaining 4 misses without any patch-specific logic. Not yet run.

Scripts: `04_INTELLIGENCE_RECORDS/IR-010_artifacts/`.
