# Council design: dynamic-first "trace, verify, emit only what broke" (council_dynamic_designer)

## Grounding (what I inspected)
- VERIFIED FACT: sample tests.json has 1620 tests summing 103.0 recorded s. The heavy ones: test_parser::test_max_nodes 28.8 s, test_executor::test_execute_tpcds 21.5 s, test_generator_memory 6.7 s, tpch 3.9 s / 3.5 s. Almost everything else is in the millisecond range. No test ids are parametrized, no test_docs entries exist (pytest ignores `load_tests` in tests/test_docs.py:9), and 1 test is skipped.
- VERIFIED FACT: all 30 sample patches are tiny mutations (3–11 +/- lines). About 40% touch `tests/fixtures/optimizer/*.sql` (e.g. 2vdj changes an expected line in pushdown_predicates.sql). The rest edit function bodies (2qn5 clickhouse.py:811 `<` to `<=`; 3utz serde.py:53 `and` to `or`) or class-body data (ktz3 expressions/ddl.py:82 changes `"constraint": False` to `True` in `TriggerProperties.arg_types`).
- VERIFIED FACT: Python 3.14 is present. Importing sqlglot plus the optimizer costs about 0.1 s CPU here. The sqlglot/ tree is 8.7 MB and tests/ is 15 MB.
- VERIFIED FACT, sources of dynamic uncertainty: dialects are loaded lazily through module `__getattr__` + importlib (sqlglot/dialects/__init__.py:120-127). Generator dispatch is by name, `getattr(self, f"{node.key}_sql")` (generator.py:4421). Fixtures are read through `open()` in tests/helpers.py:34-45. One test starts a subprocess (tests/dialects/test_dialect.py:234-237), so tracing can't see inside it.

## Technical idea
Cost is about the recorded seconds you emit plus 2 s per worker, and a 300 s miss outweighs everything else. The design has two parts. (1) At build time, record dynamic per-test evidence at the pinned commit. This gives a near-sound superset of the tests that could fail for any edit. (2) At decision time, apply the patch to an overlay and actually run the cheap candidates. Emit only the tests that were seen to fail, plus heavy candidates that were not run. A commit whose candidates all pass emits `[]` and costs 0 instead of at least 2 s. ARCHITECTURE HYPOTHESIS: for these mutations, "covered by the changed code" combined with "observed failing" gets close to the exact failing set.

Cost logic (TECHNICAL INFERENCE from SCORING.md): running a test costs its CPU time, and emitting it costs its recorded seconds in max-load. Per test those are about the same. Running wins in two ways: it removes the 2 s worker fee when nothing breaks, and it drops passing candidates. Blind emission across k workers wins when the candidate total T is large (cost ≈ max(T/k, largest test) + 2k). So the policy is to run cheap tests and emit heavy ones blindly.

## Components (inputs → outputs)
1. **Tracer (build, 4 cores, under 10 min).** The input is the pinned sqlglot plus tests.json ids. Each test runs once under `sys.monitoring` (PEP 669), one process per test file, sharded 4 ways. Per test it records:
   a. (file, code-object qualname, line) LINE hits, keeping function-body code separate from module/class-body code;
   b. PY_START per code object, so a "function was called" set exists for signature/default/decorator edits;
   c. Expression classes instantiated (wrapping `Expression.__init__`) and generator/parser dispatch keys reached;
   d. files opened (audit hook `open`), which covers fixtures and data files;
   e. modules imported per test file, which tells you which tests error if a module fails to import.
   It also records each test's measured CPU time.
   Output: test sets keyed by line, code object, class, file and module, deduplicated and stored as Python-int bitsets in one marshal file (TECHNICAL INFERENCE: a few MB, well under 20 MB).
2. **Patch mapper (runtime).** Reads the patch and maps old-file line numbers to AST statements of the old and new source.
   - Function-body edit: union of LINE sets over the enclosing statement's lines. A pure insertion uses the neighbouring statements plus the enclosing block.
   - `def` line, defaults or decorator: PY_START set of that code object.
   - Class-body or module-level data, such as dict entries in TRANSFORMS/FUNCTIONS or `arg_types` (ktz3): import old and new module in a child and diff class `__dict__` values recursively. Changed attributes of class K map to tests that ran any method of K or its subclasses (MRO computed live). `arg_types` and other Expression-class changes map to the tests that instantiated that class (trace c). A new `foo_sql`/`_parse_foo` method maps to tests that reached the `foo` key (handles the getattr dispatch).
   - Fixture or data file: tests that opened it (trace d). This could be refined to per-pair, but running settles it anyway.
   - Test-file edit: line coverage of the test code itself. Module level of a test file means the whole file.
   - SyntaxError or ImportError on compiling the new file: every test whose file imports the module, emitted directly.
3. **Overlay runner (runtime).** A per-commit symlink tree in /tmp (a few KB). Only the changed files are real, which respects the 64 MB limit and read-only disk. `sys.dont_write_bytecode` is set. A pre-forked zygote has unittest and stdlib imported but not sqlglot. Each commit runs in a forked child that runs the candidates through unittest directly, which avoids pytest import and collection cost. Two children run at once on the 2 cores. Each test has a timeout of max(2 s, 3× recorded). A timeout counts as a failure and the test is emitted, since the grader would time it out too.
4. **Planner/packer.** For each commit it splits the candidates into Run (recorded s ≤ τ, with τ about 1 s) and Emit (heavy tests: max_nodes, tpcds, memory). The output is Emit ∪ observed failures. These are packed by LPT for every k from 1 to 8, and the k with the lowest cost is chosen (for example, all 1620 tests packs best at k≈4, about 37 s). A global wall-clock governor allows about 150 s per 3-min batch. A conservative line (all candidates, packed) is precomputed for every commit and printed for any commit whose run did not finish.

## Worker assignment
There is no probability model. Emitted tests are certain failures or untested heavy candidates. If only failures are emitted, use 1 worker unless one test is heavy. Otherwise use the k-sweep over LPT bins.

## Build-time vs runtime split
Build: tracing, bitsets, per-test CPU calibration, and `.pyc` for the pinned tree. Runtime: parse the patch, map lines to candidates, run cheap candidates in forked overlays, pack, print. Runtime CPU is roughly Σ(run candidates) + 0.15 s per commit. TECHNICAL INFERENCE: this is small for local edits, since a dialect generator line is covered by tens of millisecond-scale tests.

## Fallback for unseen change kinds
- New file that nothing imports or opens: candidates are tests that import its package `__init__`, and those get run.
- Deleted or renamed module: import-closure tests are emitted.
- pyproject/setup.cfg pytest config: emit everything, packed.
- Docs/markdown/CHANGELOG with no opener in trace d: `[]`.
- Anything unclassifiable: take the union of tests touching the file (any trace). If cheap, run them. If not, or if the set is empty for a .py under sqlglot/, emit everything packed (about 37 s, which still beats 300).
- Comment-only edits are handled like any other edit: map, then run. A comment inside a SQL fixture or inside a SQL string can change behaviour, and running catches that.

## Main advantage
Soundness comes from what was observed, not from guessing the graph. Running the candidates then turns the superset into the exact failing set, and commits that break nothing cost 0.

## Main risk
Our runner's verdict disagrees with the grader's pytest verdict: environment differences, pytest-specific behaviour, warnings, timeouts, `tracemalloc` in test_generator_memory, or test-order or state leakage between tests in one process. Any false "pass" costs 300 s. Mitigations: run each test's class setUp fresh, use one child per commit, and treat memory or timing tests as Emit-only.

## Strongest counterargument against this design
Running only saves the 2 s fee and the passing candidates. If most commits break something and the candidate sets are already tight, a pure static/coverage selector without execution gets about the same simulated cost with no verdict-mismatch risk and less CPU. Also, class-body or base-module edits (Expression, Generator, tokens) produce candidate sets near 1620. For those, execution is unaffordable, and the design degrades to blind packing at about 37–45 s.

## Unknowns
- UNRESOLVED: what share of practice/final commits have empty failing sets, which is where the 0-cost gain comes from.
- UNRESOLVED: how grader CPU speed compares with recorded seconds.
- UNRESOLVED: whether the state isolation of unittest-in-a-fork matches pytest for all 1620 tests.
- UNRESOLVED: the subprocess test (test_dialect.py:234) is invisible to tracing. Treat it as covering everything imported.

## Phase 2 falsification experiment
In the build box, for all 30 sample patches, run the full 1620-test suite under the overlay unittest runner and compare the observed failing sets byte-for-byte with answers.json. Also check that the mapper's candidate set ⊇ the failing set. Any verdict mismatch or recall miss falsifies the "emit only observed failures" core. This takes about 30 × 103 s CPU / 4 cores, roughly 13 min, and can be cut by running only the traced candidates plus a random 10% control sample.

## Rejected alternative
A static import/call/name graph with per-kind risk scoring, emitting without execution. I rejected it because the lazy `__getattr__` dialect loading, getattr-name dispatch and class-body dicts merged through inheritance make static reach either huge or unsound. It also can't tell a breaking fixture edit from a harmless one, while running the single reading test does so cheaply. Static analysis is kept only as a tie-breaker for code that coverage never reached (new methods), and even there the trace-c dispatch keys usually do better.
