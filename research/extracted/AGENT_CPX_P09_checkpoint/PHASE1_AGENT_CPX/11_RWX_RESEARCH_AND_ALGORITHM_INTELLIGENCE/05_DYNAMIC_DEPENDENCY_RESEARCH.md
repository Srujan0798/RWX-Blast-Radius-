# 05 — Dynamic Dependency Research (Tier 2) (P05 v1.0)

## 1. Dynamic file dependencies: Ekstazi (B05, VERIFIED full text)
- **Mechanism**
  - For each test entity, record the files it depends on (executable code and external resources) while it runs.
  - On a new revision, rerun the test only if a dependent file's checksum changed.
  - "Smart checksums" ignore debug information.
- **Safety**
  - Argued from the proven safety of class-dependency RTS and of file-dependency partial builds ("no formal proof").
- **Key lesson** (VERIFIED, §2)
  - Method-level intersection is unsafe without tracking added overriding methods and accessed fields.
  - Coarser granularity wins end to end because collection and analysis are cheap.
  - PAPER-REPORTED, Java: −32% average and −54% for long suites, over 615 revisions of 32 projects.
- **Python analogue: EkstaziP** (implemented by the NameRTS authors, B12 artefact)
  - Safe on 500/500 commits, but TestR only 7.42% (E-P5-6 re-aggregation).
  - Under eager imports, file dependencies make almost every test depend on almost every file.

## 2. Dynamic analysis infrastructure for Python
| Tool | Mechanism | Overhead | RWX use |
| --- | --- | --- | --- |
| coverage.py (used in P02/P04) | `sys.settrace`/`sys.monitoring` line events, per-test dynamic contexts | full suite under coverage: 219 s in sandbox vs ≈103 s plain (IR-010, sandbox, not the official image) | build-time map (A1); never per commit |
| DynaPyt (B17) | source instrumentation with selective hooks ("pay-per-use") | PAPER-REPORTED 1.2×–16× | dev-time research only |
| NameRTS runtime (B12) | monkey-patched `getattr`/introspection plus CF entry probes | PAPER-REPORTED 4.45% of RunAll for runtime collection | build-time AN[t] collection |
| `sys.modules` snapshot (E-P5-2) | import the test module in a fresh interpreter | 60 files in ≈19 s in total (including static analysis) | build-time import-time closure |

## 3. Measured dynamic facts on sqlglot @ eb11aec (VERIFIED, reproducible)
- **E-P5-2, import-time closure:**
  - A mean of 27.7% of the 184 source modules is loaded per test file (max 42.9%).
  - `import sqlglot` alone loads 36 modules.
  - 2 test files (`test_integration_loader`, `test_sqlglotc`) load no sqlglot module at import time.
- **E-P5-2b, dynamic vs static:**
  - In 38/60 test files the import-time set includes modules that the static top-level closure misses.
  - Cause: string-keyed lazy dialect loading through module `__getattr__` + `importlib.import_module`.
- **E-P5-4, coverage contexts:**
  - 1,615 test contexts.
  - 28.7% of covered source lines are covered only during import/collection (empty context).
  - The mean number of tests per covered line is 46.6 (p90 59, max 1,583).
  - For a uniformly random single covered line, line-level coverage would select 2.89% of tests on average.
  - File-level coverage would select 9.43% of tests for a random covered file.

## 4. What this means (INFERENCE)
1. On sqlglot, dynamic data is **required for safety** (lazy dialect loading) and **cheap to obtain at build time**. Coverage of the full suite fits the 10-minute, 4-core build limit per P02.
2. A raw dynamic map has two failure modes that the literature names:
   - (a) **Shared/import-time state** attributed to no test (B12 "*" key; E-P5-4 28.7%).
   - (b) **Changes that alter dispatch without touching executed code**: added overriding methods, new registry entries, changed class tables (B05 §2; B12 CF exceptions).
   Both need a static complement (file 06).
3. Function-level checksums (B12, B15 blocks) on top of the per-test function coverage give method-level precision. B05 and B06 warn that method level is unsafe unless (2b) is handled.
4. Dynamic data from a different interpreter (3.14 sandbox vs 3.13 target) is a validity threat. Build-time maps must be recorded in the target image (R-32).
