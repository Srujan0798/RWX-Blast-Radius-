# 05 — Failure Semantics

Official definition (CROSS-VERIFIED, S-002 + S-004): a test fails on a commit when pytest reports **a failure, an error, or a timeout** for it, or when **its file cannot be imported**. "A test with subtests is one test, and one failing subtest fails it." "A change that only adds a comment is not promised to be harmless."

## 5.1 Failure modes and their consequences for selection

| Mode | What it means in pytest (sources) | Blast radius | Selection consequence | Class |
| --- | --- | --- | --- | --- |
| Assertion failure | test body raises (`F`) | that test | normal coverage/semantic mapping | VERIFIED FACT (definition) |
| Error | exception in setup/teardown or fixture (`E`) | every test that uses the fixture or `setUp`/`setUpClass` | map class-level and module-level setup code to **all tests in the class/module** | VERIFIED FACT (definition); INFERENCE (blast radius) |
| Import failure | collection error for the file | **every test in that file** | any edit that can break module import (syntax error, removed name, circular import, import-time exception) touches all tests of every importing test file | VERIFIED FACT (definition); INFERENCE (radius) |
| Timeout | pytest-timeout fires | the test that ran over | performance regressions (exponential parse, infinite loop) in code reached by the test; the heavy tests (`test_max_nodes` 28.8 s, `test_execute_tpcds` 21.5 s, `test_generator_memory` 6.7 s) are the most exposed | VERIFIED FACT (definition) |
| Subtest failure | pytest ≥ 9 core subtests; the parent is reported as failed ("contains N failed subtests"), and the README warns that pytest 9 prints `PASSED` next to `SUBFAILED` | the whole parent test | treat the parent test id as the unit; never parse PASSED lines to decide | VERIFIED FACT (S-004; https://docs.pytest.org/en/stable/how-to/subtests.html) |
| Skipped | in `skipped`; no number | none | never select | VERIFIED FACT |

## 5.2 Timeout — what is and is not known
- `requirements.lock` pins `pytest-timeout==2.4.0` (VERIFIED FACT, kit).
- pytest-timeout's default method on POSIX is `signal` (SIGALRM, then `pytest.fail` for that test only). The `thread` method dumps stacks and kills the whole process (VERIFIED FACT, https://github.com/pytest-dev/pytest-timeout).
- sqlglot's `pyproject.toml` at eb11aec has **no** `[tool.pytest]` section, and `setup.cfg`/Makefile set no timeout (VERIFIED FACT, read-only inspection of the clone of https://github.com/tobymao/sqlglot at eb11aec).
- **UNRESOLVED (U-02):** the timeout value and method the organisers used for labelling. A per-test timeout means a slowdown-only regression (no wrong output) can still count as a failure. Without the value, a "timeout class" of failures cannot be predicted exactly.

## 5.3 Comment-only changes (RQ-15)
**VERIFIED FACT (sample `answers.json`):** kinds are code 16, fixture 8, multi 3, comment 3. All 3 comment commits (`9u5k` sqlglot/generators/sqlite.py, `bap8` sqlglot/transforms.py, `f4xa` sqlglot/generators/drill.py) break **nothing**. 9 of the 16 code commits also break nothing. Breaking nothing is therefore 12/30 overall.
**Caution:** 3 of 3 harmless in the sample is not evidence that comments are harmless in the final. The official text explicitly withholds that promise, and the final includes "kinds of change not in practice". Building a rule "kind=comment → empty" from these labels would also be a table from a kind of edit to its tests, which RQ-25 prohibits (see 06).
**INFERENCE — mechanisms by which a comment can break a test in sqlglot:**
1. Line-number shifts: tests that assert on tracebacks or `inspect` source lines.
2. Code that reads source or docstrings (`__doc__`, `inspect.getsource`), and generators that rely on docstrings.
3. A "comment" inside a SQL fixture file (`tests/fixtures/*.sql`): sqlglot parses SQL comments and round-trips them, so a `--` comment in a fixture changes expected output. This is a plausible mechanism (HYPOTHESIS, untested): 11 of 35 sample file diffs are under tests/fixtures, though none of the sample's `comment` commits is a fixture edit.
4. A `#` that turns code into a comment (e.g. commenting out a line) is classified as an edit to code, not harmless.
5. Encoding/tokeniser comments (`# type:`, `# noqa`, `# fmt`) affect mypy/linters — mypy is in the lock file, so **UNRESOLVED** whether any test runs mypy (test_sqlglotc builds with mypyc).
**Consequence:** "comment-only → empty selection" is not safe as a blanket rule. The decision needs per-location reasoning (Python comment vs SQL-fixture comment).

## 5.4 Environment-dependent failures
- Executor tests depend on `SKIP_INTEGRATION=0` (duckdb, pandas). They were labelled with it set, so they can fail (VERIFIED FACT, S-004).
- `tests/leakcheck.py` sets `SKIP_INTEGRATION` to "1" by default unless pre-exported (VERIFIED FACT, clone). A local reproduction must export `SKIP_INTEGRATION=0` or executor-test failures will be missed.
- `test_sqlglotc.py` (3 tests) exercises building/installing the C overlay (mypyc, setuptools).

## 5.5 Safe zero vs unsafe omission (INFERENCE from the formula)
- **Safe zero:** `workers: []` for a commit with \(F_c=\varnothing\) costs 0, and is optimal.
- **Unsafe omission:** leaving out a failing test costs 300 s, the same as ≈ 8 commits of "run everything" (36.8 s each).
- **Decision rule:** select an extra set E only if \(P(\text{E contains a failure not otherwise selected}) \cdot 300 > \Delta\text{cost}(E)\). Δcost is 0 for 0-ms tests and for tests that fit under the max load on existing workers, 2 s for a new worker, and the load increase otherwise.
- **Fallback hierarchy for the unknown:** parse failure or unmapped file → package/directory-level selection → full suite (never empty).
