# 08 — COVERAGE-BASED TEST SELECTION (RESEARCH AREA F)

P05 FILE 08 | AGENT A1 | 2026-11-21 | Sources: R003, R006, R010, R011, R019, R022.

## 1. Coverage types and their selection semantics

| Coverage unit | Captured by | Selection trigger | Safety property | Precision property |
| --- | --- | --- | --- | --- |
| File | coverage.py file set per test [R022 DOCS] | changed file ∈ test's file set | Necessary-condition style: unexecuted code can still affect via import-time effects — needs static backstop | Weak on collapsed imports; strong vs pure import graphs |
| Line/statement | line_bits per context [R022 DOCS] | changed line covered | Same caveat; fine granularity escapes class-level gaps (~11 pp in DeFlaker's data [R011 FULL TEXT]) | High |
| Arc/branch | arc tables [R022 DOCS] | changed arc | Slightly stronger than line (order-aware) | High |
| Function/method | line ranges | changed body | Block-level: new code in unexecuted blocks invisible → static backstop required (Ekstazi's method-granularity argument [R006]) | Medium-high |
| Class | Ekstazi class deps | changed class | Ekstazi: class-level beats method-level end-to-end [R006 Fig. 8] | Medium |
| Block (testmon) | line ranges with holes | block checksum changed | coverage.py caveats inherited; comment edits trigger [R019 DOCS] | Medium-high |

The verified granularity evidence (Ekstazi Fig. 8/9; STARTS class-vs-method; DeFlaker 88% vs 77%; HyRTS abstract's "coarser may have lower overall testing time") converges: **finer buys precision, coarser wins end-to-end under real overheads; safe selection needs a superset behind any fine view.** No dedicated standalone "coverage granularity for RTS" study was found this cycle — marked UNVERIFIED as a literature gap (UQ-09); the four convergent sources above stand in.

## 2. Coverage matrix representation and build-time recipe

Representation: tests × units boolean matrix, stored compressed per test (bitsets / numbits). At sqlglot scale (1620 tests × ~180 files ≈ 291k cells; × lines ≈ millions) file-level is a few MB uncompressed, KB–MB compressed — non-binding against 20 MB.

Recipe (coverage.py official mechanics [R022 DOCS]): `dynamic_context = test_function` (per-test context), `parallel` + `combine` for process isolation, branch coverage on, SQLite schema v7 (tables `coverage_schema`, `meta` with has_arcs, `file`, `context`, `line_bits`, `arc`) → decode `numbits` via `register_sqlite_functions()` or the CoverageData API → per-test {file: lines/arcs} → derive: per-test file-hash set (Ekstazi identity), reverse file→test index, function-range refinement table.

RWX compliance: coverage collection happens at BUILD time on the pinned commit — explicitly sanctioned build work ("clone sqlglot, install it, RUN ITS TESTS to produce coverage/import maps", S002 L30). No runtime instrumentation is required by the product.

## 3. Baseline coverage supporting change-impact analysis

Rothermel & Harrold 1998 [R003 ABSTRACT]: coverage-based suites select better — the suite's design affects selection economy. RWX form: the per-test coverage map IS the baseline evidence that a change matters to a test; a patch that touches no covered line of a test, no imported-collapsed module reachable only via imports, and no shared state is (empirically) safe to skip — subject to the escape-rate caveat.

DeFlaker quantifies the caveat [R011 FULL TEXT]: even class-level changed-code coverage misses ~23% of real change-caused events (88% vs 77% detection at statement+class hybrid vs class). RWX form: coverage never stands alone; L2 static superset + expansion triggers behind it (file 05 §5).

## 4. Coarse vs fine comparison for RWX (arithmetic)

Selection savings are duration-weighted, not test-count-weighted: the suite's 103.047 s is concentrated (largest test 28.817 s = 28%; mean 63.6 ms vs median 3 ms). Consequences:
- Skipping many tiny tests saves little; skipping ONE large test saves a lot — but selection decisions should be driven by dependency truth, not duration; duration drives ASSIGNMENT (file 10).
- Fine-grained views (function/line) can skip parts of a file's tests while keeping others: useful when a patch touches one function of a huge test file. NameRTS's file-level SafeR vs our per-test penalty nuance: selecting a file but missing one test inside it is fine (the test ran); MISSING the file loses all its tests — so file-level safety is conservative in the right direction. The gap case: a failing test in a file we did NOT select = miss. Fine views reduce this only if their identity is complete; at 300 s/miss the conservative file-plus-name level is the right default, with function-level refinement as an experiment (E-06), not a default.

## 5. "High coverage does not demonstrate semantic dependency" (protocol warning)

Verified mechanisms where coverage and semantics diverge:
1. Import-time execution covers module bodies without semantic involvement (eager-import collapse [03 §1.2]).
2. Coverage of a changed line does not imply the test's OUTCOME depends on it (DeFlaker's flake logic exploits exactly this gap in reverse [R011]).
3. Uncovered-but-effective code: changed code executing via paths coverage missed (dynamic dispatch to unmeasured implementations; C extensions — sqlglot is pure Python, so this risk is small but audited at build [REPO]).
4. Fixture/parametrize coverage attribution (test context assignment must be exact, or identity leaks).

Each divergence has an RWX rule: (1) treat import-graph edges as additional (static superset); (2) never use coverage to DROP a selected test that static analysis flags; (3) audit the pin for non-Python execution surfaces at build; (4) verify context assignment in the build-time harness (one instrumented run, assert per-context files sum to suite behavior).

## 6. Hybrid static+coverage (the field-converged design)

Evidence chain: Ekstazi = dynamic files (safe, coarse) [R006]; STARTS = static (backstop, no instrumentation) [R008]; HyRTS = multi-granularity hybrid beats single granularity [R010 ABSTRACT]; NameRTS = name-graph + runtime evidence hybrid [R012]; testmon = coverage blocks (production) [R019]; DeFlaker = differential coverage triage [R011]. RWX synthesis = L1 coverage identity + L2 static name/import superset + L3 expansion triggers + no-impact gate (file 05 §5). The hybrid is not an innovation claim — it is the literature's consensus shape, specialized to our scoring contract.

## 7. Conclusion list

1. Coverage.py's context mechanism gives per-test identity in ONE build-time run; it is the artifact foundation. [R022 DOCS]
2. Coverage alone is empirically incomplete (~23% coarse-granularity escape); always layer the static superset. [R011]
3. Duration-weighted economics make file-level + name-level the correct default granularity; function-level is an experiment. [R006/R010/R012 + arithmetic]
4. Coverage never proves semantic dependency; the four divergence mechanisms each map to a concrete guard. [synthesis, all verified sources]
