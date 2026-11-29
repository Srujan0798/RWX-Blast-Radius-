# Council design: static designer (AST diff, symbol reach, equivalence proofs)

Lens: start from pure static analysis and assume there is no coverage data. Coverage is added in only one narrow place, where I can show that static analysis gives no useful answer (see "Where static fails").

## Facts that shape the design
- VERIFIED FACT: the 1,620 tests total 103.0 s. Three tests account for 57 s: `test_parser.py::test_max_nodes` 28.8 s, `test_executor.py::test_execute_tpcds` 21.5 s and `test_generator.py::test_generator_memory` 6.7 s. Next come tpch at 3.9 and 3.5 s, and about 20 optimizer, serde and schema tests between 0.4 and 2.5 s. Each dialect test file costs 1.4 s or less (sample tests.json).
- TECHNICAL INFERENCE: the practice leader averages about 3.3 s per commit. So the game is (a) giving `[]` to harmless commits, (b) one worker, about 2 s plus cheap tests, for local edits, and (c) never paying for the ~25 expensive tests unless they are actually reachable. One miss (300 s) costs as much as about 90 commits at leader quality.
- VERIFIED FACT: all 30 sample patches are tiny mutants. Examples: `is` → `==` (2haz `dialects/dialect.py:1280`, 66ks `executor/context.py:53`), `and` → `or` (3utz serde), a constant change (4d63 snowflake `NUMERIC_ESCAPES` 16→17), `False` → `True` (ktz3 `expressions/ddl.py`), an inserted comment (9u5k, bap8, f4xa, 986c, bvw2), and fixture text corruption (2vdj, egys, mthh, nwnx, st8f, ...).
- VERIFIED FACT: comparing `ast.dump` of old and new files (my script over all 30 patches) gives SAME for every Python file in 9u5k, bap8, f4xa, 986c, bvw2 and rszg's scope.py. In bap8 the comment sits before a docstring, but the docstring stays the first statement. Every other Python edit gives DIFF.

## Technical idea
Treat each patch as a mutant of a fixed program. Then:
1. Prove it is a no-op where possible.
2. Otherwise locate the changed symbol and compute which tests can statically reach it, using the dialect class hierarchy, the expression-key dispatch convention, fixture-name string constants and the import graph.
3. Pack the selected tests into workers to minimise max load + 2k.

## Components
1. **Vendored tree plus old-AST cache** (build). Input: the pinned sqlglot plus `tests/**/*.py` and `tests/fixtures/**/*.sql` (source is 3.5 MB; I would exclude the large CSV data). Output: pickled per-file normalised AST dumps, and a symbol table that maps (file, line span) → qualified name, e.g. `SQLiteGenerator.jsonextractscalar_sql`.
2. **Static reach index** (build). Output: symbol → set of test numbers, built from these rules.
   - **Dialect hierarchy.** Resolve class bases through imports, e.g. Databricks←Spark←Spark2←Hive, Redshift/Materialize/RisingWave←Postgres, Doris/StarRocks/SingleStore←MySQL, Athena/Dune←Trino←Presto, Fabric←TSQL. A symbol in `dialects/X`, `parsers/X`, `generators/X` or `typing/X` reaches the tests in `test_X.py`, the test files of its descendants, any test whose body (plus setUp/setUpClass and intra-file helpers it calls) contains the string constant `"x"` (as in `read=`/`write=`/`validate_all` dicts), and optimizer fixtures with a `# dialect: x` meta line.
   - **Generic all-dialect tests.** `test_generator_memory` loops over `Dialects` and calls `dialect.generator()` (`tests/test_generator.py:19-38`). It is reached only by `Generator.__init__`, its static callees, and class-level attributes read there. It is not reached by `*_sql` methods. `test_docs` uses `pkgutil.walk_packages` plus a doctest per module (`tests/test_docs.py:15-27`), so it is reached by docstring changes and by import-time errors.
   - **Expression-key dispatch.** `cls.key = cls.__name__.lower()` (`expressions/core.py:109`). Generator dispatch goes through `self._dispatch`/`TRANSFORMS` (`generator.py:1202, 4100`) and `getattr(self, f"{node.key}_sql")` (`generator.py:4421`). Parser `FUNCTIONS` is built from `exp.FUNCTION_BY_NAME` (`parser.py:401-402`). So `foo_sql` maps to `exp.Foo`, which maps to its SQL names. A test reaches it if its string constants or fixture text contain those names (lexical match, case-insensitive).
   - **Fixtures.** For each test function, record the literal fixture names passed to `check_file("pushdown_predicates", …)` / `load_sql_fixture_pairs(f"optimizer/{file}.sql")` (`tests/test_optimizer.py:214-226, 2585, 3668, 3956`). Also record the `execute=True` flags, which pull in executor paths.
   - **Import graph.** Use static imports plus the known dynamic import sites: `dialects/__init__.py:120-125` (`__getattr__` lazy import), `Dialect._try_load` (`dialect.py:239-250`), and `test_typing` `iter_modules` (`tests/test_typing.py:56-64`).
3. **Runtime patch engine.** Input: the patch and the cache. A pure-Python unified-diff applier works in memory (no subprocess and no disk writes, which matters with a read-only disk and 64 MB /tmp). It parses only the new versions of touched files, from bytes so coding cookies and BOMs count. Measured: `parser.py` (11k lines) parses and dumps in 0.21 s CPU. Output: a change record per file.
4. **Equivalence prover.** It has a small whitelist of rewrite rules, each with a static side condition:
   - The AST is identical (covers comments and whitespace).
   - `x is None` ↔ `x == None` when x's annotated type has no `__eq__`. In 66ks, `Table` defines `__len__` but no `__eq__` (`executor/table.py:10-98`).
   - `is` ↔ `==` between members of an Enum whose values are distinct and whose class does not override `__eq__`. In 2haz, `normalization_strategy` is always assigned an enum member (`dialect.py:1171-1173`).
   - Anything not on the whitelist is not proven.
5. **Selector and packer.** It takes the union of reach sets over the changed symbols, then tries k = 1..8 with LPT (longest-first) packing and keeps the lowest max load + 2k. For a full-suite fallback this gives about 36.8 s with 4 workers (28.8 alone, 21.5 alone, ~26.5 + 26.5).

## Mapping changed lines to tests
- **Python file, AST equal:** contributes ∅.
- **SyntaxError or import-time change:** this covers module-level statements, class bodies and metaclass-processed attributes. Select every test whose file (transitively) imports the module at load time, every test that lazily loads it via a dialect name, and `test_docs`.
- **Changed statement inside a def:** use the innermost enclosing symbol's reach set.
- **Class attribute such as `NUMERIC_ESCAPES` or `arg_types`:** reach = the class plus its subclasses. For dialect-local attributes, use the dialect reach. For an `Expression` subclass, use key-name reach; `arg_types` changes also reach serde and `test_expressions`.
- **Fixture `.sql`:** the test functions that name that fixture.
- **Test `.py`:** test functions whose AST changed. A change at module level selects the whole file.
- **Docstring change:** add `test_docs`.

## Where static fails, and the one addition
UNRESOLVED and the main weakness: when the edit is in a core module (`parser.py`, `generator.py`, `tokens.py`, base `Dialect`, `expressions/core.py`, `optimizer/scope.py`), static reach reaches the whole suite. The lexical key match gives no anchor for control-flow helpers such as `_parse_bitwise`. So static analysis cannot say whether `test_max_nodes` (28.8 s) or `test_execute_tpcds` (21.5 s) executes the mutated line.

ARCHITECTURE HYPOTHESIS: only for the 25 tests over 0.3 s, collect build-time line coverage of the pinned commit (allowed under "maps built from the pinned commit"). It is used only as an exclusion filter: an expensive test is dropped when it does not cover the changed line, or the line immediately before or after it for inserted lines, in the old file. Cheap tests stay purely static and over-inclusive. In this design, coverage cannot add tests; it can only remove expensive ones.

## Build vs runtime
- **Build (uncharged):** AST cache, symbol table, reach index, fixture map, and expensive-test coverage, serialised as one compact pickle (<5 MB).
- **Runtime:** a single Python process that reads all patches, applies them in memory, diffs ASTs, takes the set union and packs. Expected CPU is well under 5 s for 60 commits (TECHNICAL INFERENCE from 0.21 s for the largest file).

## Fallback for unseen change kinds
- **New `sqlglot/*.py` module:** `test_docs`, plus the dialect reach if it is under `dialects/`.
- **Deleted or renamed module:** its importers, at file granularity.
- **`pyproject.toml`, `setup.cfg`, `conftest.py` or `tests/helpers.py`:** these can change pytest behaviour or every import, so select every test file that imports the changed helper, or the full suite packed (about 36.8 s).
- **README, posts or benchmarks:** ∅, since nothing in `tests/` reads them (VERIFIED: grep for `open(`/`read_text` in tests finds only helpers, leakcheck, executor, jsonpath, typing and gen_fixtures).
- **Anything unparseable:** the full suite. The rule is to never emit ∅ without a proof.

## Main advantage
It is explainable and generalises by construction. Each rule comes from sqlglot's own conventions (key dispatch, class hierarchy, fixture names), not from patch kinds, so new mutation kinds land on the same reach machinery. The equivalence prover alone turns 6 of 30 sample commits into a cost of 0, and potentially 2 more (2haz, 66ks).

## Main risk
Lexical key matching under-approximates dynamic dispatch, e.g. `TRANSFORMS` lambdas, `_dispatch`, inherited `*_sql` used by subclasses, and parser tables keyed by token. A single miss costs about 90 good commits.

## Strongest counterargument
Coverage-first designs get the core-module cases directly, and there static reach is close to "everything". The static rules are where bugs hide (alias imports, `getattr` strings). Coverage plus a small static layer may dominate this design.

## Unknowns
- Whether the recorded failures include order-dependent or cache-leak effects (`leakcheck.py`).
- Whether hidden "unseen kinds" include non-Python files that pytest reads.
- Soundness of rule 4 under subclass overrides of `NORMALIZATION_STRATEGY`.

## Phase 2 falsification experiment
Run the static selector on the 30 sample patches and score them against answers.json, without tuning. If any commit misses, or the equivalence prover outputs ∅ for a commit that has failing tests, the static reach or prover rules are unsound and the design falls back to coverage-first.

## Rejected alternative
I rejected running the candidate tests at runtime to confirm failures. Executing a test costs about its own seconds in CPU, which is the same as simply including it, and for large sets it risks the 3-minute limit. So it cannot beat selection, except to avoid a miss, and over-inclusion already does that more cheaply.
