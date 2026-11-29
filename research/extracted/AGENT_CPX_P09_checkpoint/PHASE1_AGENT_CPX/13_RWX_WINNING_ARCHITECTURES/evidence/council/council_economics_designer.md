# Economics-first design: "Cheap-ring coverage + priced heavy tests"
Author: council_economics_designer

## 1. Score economics (the lens everything follows from)
- VERIFIED FACT (sample tests.json): 1620 tests, 103.0 s in total. Three tests make up 57 s of that: `test_parser::test_max_nodes` 28.817 s (tests/test_parser.py:1567), `test_executor::test_execute_tpcds` 21.454 s (test_executor.py:190, which uses a ProcessPoolExecutor, line 176), and `test_generator::test_generator_memory` 6.686 s (test_generator.py:19, which loops over every dialect). After those come tpch 3.9/3.5, test_scope 2.5, optimizer tpcds 2.2, and so on. The median test takes 0.003 s. 1288 tests take 10 ms or less, and together they add up to 3.82 s.
- VERIFIED FACT (my LPT script): running everything, best k, costs 36.8 s/commit. Dropping max_nodes gives 29.5. Dropping both of the two biggest gives 20.6.
- TECHNICAL INFERENCE, from these numbers:
  1. A miss costs 300 s, which is about 90 commits at the leader's average of ~3.3 s/commit. Including a test of duration d that raises the busiest worker is worth it when P(that test is the only one that catches the fault) > d/300. That works out to ~1e-5 for a 3 ms test, 2.2% for generator_memory, 7% for tpcds and 9.6% for max_nodes. So cheap tests should be included generously and heavy tests should be priced one at a time.
  2. The 2 s worker charge dominates small selections. With load L and k workers the cost is ≈ L/k + 2k. For L ≤ 4 s, k = 1 is optimal, so nearly every commit should get 1 worker and ~0.3–1.5 s of load.
  3. Free slack: once a heavy test H sets the busiest worker, the other open workers can each take up to H seconds at no extra cost. A second worker costs only 2 s and gives H seconds of free capacity.
  4. Over-inclusion is still not free at this level. The cheap tail as a whole (3.8 s per commit × 60 ≈ 230 s) is bigger than the leader's entire score. So per-file selection (for example the whole 1.39 s snowflake file every time) is too coarse. We need roughly per-function precision, but only that much.
  5. `[]` saves only 2 + L ≈ 2.3 s and is a 300 s gamble. It is worth it only when P(any failure) < ~0.75%.

## 2. Technical idea
Build per-test maps at the pinned commit (allowed: maps built from the pinned commit). At runtime, turn each changed hunk into a "precise set" and a wider "cheap ring" of tests. Include the precise set, plus the cheap-ring tests whose duration is small. Heavy tests get in only through precise evidence or free slack. Pack with an exact small search over k = 1..8.

## 3. Components (inputs → outputs)
B1 Coverage build (build time). Run pytest twice with coverage dynamic contexts per test (`--cov-context=test`), on 4 cores via xdist. The second run uses a reversed or shuffled test order, and subprocess coverage is on (COVERAGE_PROCESS_START plus a .pth file), because test_executor.py:176 and test_optimizer.py:111 spawn worker processes. Output: line → test-ids.
B2 Order-dependence flag. Lines whose test set differs between the two orders are executed once per process: import-time code, `_DISPATCH_CACHE` (generator.py:71–89), and lazy dialect loading (dialect.py:245, 288). Mark them "once-lines".
B3 Module-user map. module → every test that ran any line in it, plus every test in a test file that imports it at collection time.
B4 Fixture/IO map. Wrap `builtins.open` during the build run to record file → tests (load_sql_fixtures, tests/helpers.py:34). This covers tests/fixtures/optimizer/*.sql and the tpc-h/tpc-ds dirs. Record `os.listdir`/Path.iterdir targets too, because test_typing.py:56 lists files in the `sqlglot/typing` package.
B5 Span index. For every .py file, an AST pass records function spans, class spans and the module-level/class-body regions. Output: line → (scope kind, enclosing function/class).
All of this goes into one compact artifact (test bitsets as ints / msgpack-or-JSON, well under 20 MB). The runtime does not import sqlglot.

R1 Patch parser. Unified diff → file, old-line ranges, added lines (insertions anchor to neighbouring old lines).
R2 Semantic no-op check (.py only). Rebuild the old and new text of each touched file from pinned-commit sources shipped in the image, then compare `compile()` code objects recursively with line numbers removed (co_code, consts, names). This catches docstring changes because docstrings are consts. VERIFIED FACT: the sample includes comment-only Python edits (9u5k, bap8, f4xa, and parts of 986c, bvw2, rszg).
R3 Hunk → sets:
- Line inside a function body: precise = union of coverage of the changed/adjacent old lines and the function's other lines. The cheap ring = module users of that function's class.
- Class-body or module-level line (VERIFIED examples: `WEEK_OFFSET = -1` in 535z, `NUMERIC_ESCAPES` in 4d63, `"constraint": True` in arg_types in ktz3, the `_show_parser` dict entry in gbav), or a once-line: precise = module users of that class/module. These values are consumed by name-based dispatch, as in `_build_dispatch` using `dir(cls)` and `EXPR_CLASSES` (generator.py:74–89) and `subclasses()` registries (expressions/__init__.py:49–51, generators/python.py:104). Line coverage cannot see who reads them.
- A `def` line, decorator or signature: same as a body edit, plus the class's module users if a `*_sql` name changes, since dispatch goes by name.
- Fixture file: the tests that opened it (B4).
- A tests/*.py file: the tests whose function spans contain the change. setUpClass, class-level and module-level edits → the whole file. tests/helpers.py and conftest → every importer.
R4 Heavy pricing. A test with duration > τ (≈0.5 s, so ~20 tests) is included only if it is in the precise set. Otherwise it may fill free slack.
R5 Packer. Take the mandatory set M (precise ∪ the cheap ring below τ). For k = 1..8, run LPT and choose the k with the lowest max + 2k. Then fill slack in the non-busiest workers with the remaining cheap-ring and module-user tests, most coverage-overlapping first. Those extra tests cost nothing.
R6 Emit JSON lines. CPU target is under 0.05 s per commit: one Python process, artifact loaded once, no sqlglot import.

## 4. Fallbacks (unseen change kinds)
- New, deleted or renamed files, edits to `sqlglot/__init__.py`, tokens.py `TokenType`, expressions core class bodies, `helper.subclasses`, parser/generator metaclasses, pyproject/setup.cfg/pytest config, an unparseable patch, a post-patch SyntaxError/IndentationError (the file cannot be imported, so all its importers fail), or a file missing from the maps: the result is the module-user union. If that union is large or unknown → run everything at 36.8 s. That is the cheapest safe envelope, and I don't try to trim max_nodes from it: when nothing is known, 7.3 s < 300 × P.
- A file in the typing package being added or removed → also test_typing (B4 listdir).
- `[]` only when R2 proves the change is bytecode-identical AND it contains no magic comments (`coding`, `type:`, `noqa`, `pragma`, `fmt:`), AND it touches no .sql/fixture/data file (in fixtures, `# title:`/`# execute:` lines are metadata, test_optimizer.py:253). Docs/markdown that no test reads (B4) → `[]`. Otherwise the floor is 1 worker plus the precise set.

## 5. Mapping uncertainty: Python dynamics in sqlglot
- Lazy dialect import via importlib plus the metaclass registry `_Dialect` (dialect.py:214–309): the first test that touches a dialect gets its import-time coverage. B2 and B3 handle this.
- Dispatch caches and name-based dispatch (generator.py:71–89, 1202; `getattr(self, f"{node.key}_sql")` at 4421).
- `subclasses()` / `inspect.getmembers` registries (helper.py:153): any new or edited Expr class changes ALL_FUNCTIONS and EXPR_CLASSES for every dialect. Treat it as module-users of expressions → usually run-all.
- `inspect.getfullargspec` on optimizer rules (optimizer.py:111): signature edits change behaviour. Covered by the def-line rule.
- Expression `__doc__` is set by a metaclass (expressions/core.py:112). R2 treats a docstring change as a real change.
- UNRESOLVED: timeouts. A perf regression in a hot path covered by max_nodes is handled, because it is in the precise set. A timeout in a test that never ran the changed line is not.

## 6. Build/runtime split
Build: install the pinned source, run the two coverage passes plus the open/listdir trace, then the AST span index. ARCHITECTURE HYPOTHESIS: this fits in 10 min. The bottleneck is max_nodes at 28.8 s × coverage overhead on a single xdist worker. If it doesn't fit, the second pass can skip tests under 1 ms and the three heavy tests. Runtime: pure lookup plus the packer.

## 7. Main advantage
Precision is spent only where the score pays for it: on the ~20 tests above τ and on the 2 s worker decision. Everything else is a deliberately generous ring. The rules are few and auditable, and none of them is a patch→tests table.

## 8. Main risk
Under-attribution in coverage: order-dependent once-lines that both passes miss, subprocess coverage gaps in the spawn pools (the tpcds/tpch and optimizer pools), or a class-body constant read only by a test that never touched the class's methods. Any one of these is a 300 s miss.

## 9. Strongest counterargument against my own design
The leader's ~3.3 s/commit leaves almost no room. My generous "module users" ring for class-body edits (common in the sample: 4 of 30 patches) might cost 1–3 s each, or force a second worker. A purely test-level design with value-flow analysis (which tests read `WEEK_OFFSET`) would beat it. My answer: that analysis is exactly where unseen kinds turn into 300 s misses. Until Phase 2 shows the ring is expensive, keep it coarse.

## 10. Alternative rejected
Per-file reachability (import graph plus dialect name → test file) with run-everything for core modules. It is simple and robust, but by §1.4 it costs ~1–4 s/commit of extra tail load, plus run-all at 36.8 s on every core edit. That is far behind ~130 s / 40 commits.

## 11. Unknowns
- UNRESOLVED: what fraction of hidden commits are true no-ops (this sets the value of `[]`).
- UNRESOLVED: the build-time coverage overhead on 4 cores.
- UNRESOLVED: whether test_generator_memory fails on generator class-body edits (priced at the 2.2% threshold).
- UNRESOLVED: the hidden "kinds not seen in practice".

## 12. Phase 2 falsification experiment
Build B1–B3 once. For the 30 sample patches, compute the selection and score it locally with the kit's scorer logic (re-implemented, not executed) against answers.json. Report three things: (a) any miss, (b) the size of the precise set vs the cheap ring per commit, (c) the cost compared with ~3.3 s/commit. If any miss comes from a once-line or a spawn-pool gap, or the average is above ~5 s/commit, the design is falsified as stated.
