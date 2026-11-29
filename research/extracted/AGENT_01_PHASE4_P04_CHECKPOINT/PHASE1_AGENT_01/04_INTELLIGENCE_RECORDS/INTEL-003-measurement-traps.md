# INTEL-003 — The three measurement traps, and what they cost

**Class:** EXPERIMENTALLY VALIDATED
**Seats:** AGENT_01 (author)
**Sources:** SRC-006, SRC-016, SRC-017, SRC-018

These three findings are the most valuable content in this dossier. Each one
produced a *plausible-looking* map that was quietly wrong, and each would
have cost us the competition.

## Trap 1 — the spawned process pool hides the code that breaks the tests

**The mechanism.** `tests/test_optimizer.py:111` creates
`ProcessPoolExecutor(mp_context=get_context("spawn"))` and `check_file`
submits `parse_and_optimize` to it. The **result is pickled back** to the
parent, and `Expression.__reduce__` (`sqlglot/expressions/core.py:890`) calls
`sqlglot.serde.dump` to do it. So for every fixture test, `serde.py` executes
**in a child process**, where the parent's coverage cannot see it.

**The measurement.** The `3utz` sample commit changes one line of
`sqlglot/serde.py`. The official answer says it breaks **37** tests, 24 of
which are optimizer fixture tests. Our first map attributed `serde.py` to 13
tests, so the selector missed all 24 — **+300 s on that one commit**.

**The second-order trap, and it is the nasty one.** To get *per-test*
attribution at all, we built the first map with the pool replaced by an
in-process thread pool. That **removes the pickling** — and therefore
changes the tests' semantics. Measured directly: with the real spawned pool,
`test_simplify` fails with **651 failing subtests** on `3utz`; with the
in-process pool it **passes**. A measurement harness that changes the
behaviour under measurement is worse than no harness.

**The fix** (`brkit/poolfix.py`): identify the pool-using tests from the AST
(24 today — the `check_file` fixture tests and the executor's `_mp_execute`
tests) and union the pickling path's lines into their coverage. The in-process
build is used *only* for the per-test map; the pool effect is re-injected
explicitly and the reasoning is recorded so no one mistakes the two.

## Trap 2 — coverage.py records a statement's first line, not the line you changed

**The mechanism.** For a wrapped boolean condition, Python attributes the whole
`if` to its first line, so coverage records that line and **not** the
continuation lines. A change on a continuation line is therefore invisible to
the map.

**The measurement.** The `rszg` commit changes `typing/snowflake.py:101`
(`and` → `or` inside a four-line condition). The map did not attribute that
line to `test_optimize` — which really does fail.

**The fix** (`stmt_start` in `brkit/build_symbols.py`): an AST index mapping
every line to the first line of its enclosing statement, applied before every
coverage lookup. It converted a silent miss into a hit, and it is also what
lets the statement-level refinement work at all.

## Trap 3 — module import belongs to no test

**The mechanism.** Class-body and module-level lines execute at **import**
time, so coverage attributes them to the empty context `''`, which belongs to
no test.

**The measurement.** `tsql.py:17` (`WEEK_OFFSET = -1`) looked like it was
covered by exactly one test — and the test that actually breaks on that line
(`test_simplify`) was nowhere in it.

**The fix.** Widen every import-time line to every test that touches the file
or a direct importer of it (18 501 lines widened).

## The trap that never bit us, because we checked it

The map is only valid if our environment matches the organiser's. Verified
three ways: our `pytest --collect-only` yields **1621 node IDs in
byte-identical order** to `tests.json`; the coverage build reports
**`1620 passed, 1 skipped`**; and our durations were joined against
`tests.json` to catch any systematic divergence. Had we skipped that third
check, a divergence would have silently invalidated every timing in this
dossier.

## The generalisable lesson

> **Coverage-based impact analysis is only as good as the measurement
> environment.** Before believing any map, ask: *does my environment execute
> the same code my map claims it does?* In this codebase the answer was "no"
> in three separate ways, and each one looked fine until a miss was traced.
