# 03 — Python Regression Test Selection (Tier 1) (P05 v1.0)

## 1. What exists for Python (coverage disclosed)
| Work | Type | Mechanism | Granularity | Evidence on safety | Read depth |
| --- | --- | --- | --- | --- | --- |
| NameRTS (B12) | original, accepted at ISSTA 2026 (arXiv preprint) | name-based bipartite element/name graph; dynamic accessed names; pruning | test file | PAPER-REPORTED: SafeR 99.6% (498/500 commits); re-aggregated from released files (E-P5-6) | full text + repo |
| BabelRTS (B13) | original, TSE 2025 | polyglot static file dependencies | test file | PAPER-REPORTED in B12: SafeR 76.6% (383/500); re-aggregated (E-P5-6) | metadata + third-party results |
| EkstaziP (in B12) | baseline re-implementation by the B12 authors | dynamic file dependencies (Ekstazi idea for Python) | test file | 500/500 safe in the B12 artefacts; TestR 7.42% | B12 text + artefact |
| pytest-rts (B14) | short paper, SANER 2021 | coverage.py line map + git diff | file or line | PAPER-REPORTED: missed-fault rate 0–2% at file level, 16–24% at line level (mutation-based, 3 projects) | full text (abstract + method) |
| pytest-testmon (B15) | implementation, no peer-reviewed evaluation | coverage.py + block checksums | block (function body / module with holes) | none published; "limits … same as limits of coverage.py" | doc page |

I did not find a peer-reviewed Python RTS evaluation larger than B12's 500 commits. That is a statement about my search, not proof that none exists (coverage gap U-P5-01 in file 17).

## 2. Why Python is harder than Java (VERIFIED in B12 §2; quantified for sqlglot here)
1. **Eager imports.**
   - PAPER-REPORTED (B12): on average 83.27% of source files are imported per test file, and 80.92% of files are imported by every test, in B12's 10 projects.
   - MEASURED for sqlglot @ eb11aec (E-P5-2, Python 3.14.8 sandbox): the dynamic import-time closure covers a mean of **27.7%** of the 184 source modules per test file (median 32.1%, max 42.9%).
   - The static all-imports closure covers 44.8%; the static top-level-only closure covers 22.2%. **No** source module is imported by every test file under any variant.
   - So sqlglot's import inflation is much lower than in B12's projects. A result driven by import inflation does not transfer one-to-one.
2. **Lazy/dynamic loading.**
   - sqlglot defines a module-level `__getattr__` in `sqlglot/dialects/__init__.py` and `sqlglot/optimizer/__init__.py` (E-P5-1). It loads dialect modules with `importlib.import_module(f"sqlglot.dialects.{module_name}")`.
   - E-P5-2b: for **38 of 60** test files the import-time module set contains modules that the static top-level import closure does not reach. For 35 of them, even the all-imports closure misses some. The most common misses are `sqlglot.dialects.bigquery`, `.hive`, `.snowflake`, `.spark2` and their generator/parser/typing modules.
   - **A purely static import map is unsafe on sqlglot** unless the dialect registry is modelled explicitly.
3. **Import-time code.**
   - MEASURED (E-P5-4, coverage.py 7.17.4 with test contexts): **28.7%** of covered source lines (15,359 of 53,579) are covered **only** under the empty context. That is code executed at import or collection time, attributed to no test.
   - These lines include class bodies and tables such as `Parser.FUNCTIONS` and `Generator.TRANSFORMS`.
   - A naive line-coverage selector would select **zero** tests for a change there. This is the concrete form of B12's "coverage-based RTS is inflated/insufficient for import-time global code".
4. **Name-based dispatch.**
   - E-P5-3: `arg_types` is defined by 779 source elements. `_parse_*` methods number 693. `Parser`, `Generator` and `Tokenizer` are each defined in 34–36 places (dialect subclasses).
   - Any name-keyed analysis must disambiguate these, or it degenerates.

## 3. Python-specific results that do NOT transfer automatically
| Claim | Source | Why it may not hold for RWX |
| --- | --- | --- |
| NameRTS TestR 69.90% | B12 (PAPER-REPORTED, reproduced from artefact) | file-level metric on 10 other projects; RWX scores test IDs and seconds; sqlglot import inflation is 27.7%, not 83% |
| Coverage RTS is safe at file level, 0–2% missed faults | B14 (PAPER-REPORTED) | mutation-based, 3 projects; sqlglot import-time lines would be attributed to no test |
| Static RTS ≈ dynamic RTS | B06 (Java) | Python reflection is pervasive (E-P5-1: 22 `getattr`, 5 `import_module`, 2 module `__getattr__`, 1 metaclass, 340 decorated defs in sqlglot/) |

## 4. RWX constraints that shape any Python technique (from 08, VERIFIED)
- The selector sees the baseline repository at eb11aec plus the patch. Allowed: coverage map (A1), import graph (A2), fixture map (A3), static maps (A4), joining the patch against the maps (A5), running tests at run time with CPU charged (A6), and globally tuned weights over code-map features (A7).
- Prohibited: patch-keyed or edit-kind-keyed answer tables (P1–P3). Mutation→test tables and ML trained on patch→failing pairs are UNRESOLVED, treated as prohibited for the product (P4, P5).
- Run box: no network, 2 cores, 4 GB, CPU time charged 1 s per s. Platform linux/amd64, python:3.13-slim.
- Consequence: B12's run-time instrumentation (monkey-patched `getattr`, xdist-isolated per-file runs) is a **dev-time / build-time** tool. It cannot run per commit at run time without paying the full test cost in CPU.

## 5. What is genuinely transferable (INFERENCE; tested in file 16)
1. The **element × name bipartite graph** as a static over-approximation that is cheap to ship: 1.87 MB JSON unpruned, 2.7 s to build in the sandbox (E-P5-3).
2. **Bytecode checksums that ignore line numbers** (B12 checksum; B05 "smart checksum") to drop formatting/comment-only edits.
   - Caveat: the checksum must be computed by the **target interpreter** (3.13). Bytecode differs between 3.13 and 3.14; E-P5-3 found 3,541 `__annotate__` code objects that exist only on 3.14+.
3. **Separate handling of import-time/shared state** (B12 key "*" and SharedVariable). On sqlglot this is the 28.7% empty-context coverage.
4. **Registry awareness** (B12 registry decorators) maps onto sqlglot's dialect registry (`_Dialect` metaclass, `MODULE_BY_ATTRIBUTE`).

Non-transferable: B12's history-dependent "critical function invoked in a prior run" probe needs the previous run's dynamic data. In RWX the only "previous run" is the baseline coverage run, which is allowed (A1). This adaptation is spelled out in file 04 §6.
