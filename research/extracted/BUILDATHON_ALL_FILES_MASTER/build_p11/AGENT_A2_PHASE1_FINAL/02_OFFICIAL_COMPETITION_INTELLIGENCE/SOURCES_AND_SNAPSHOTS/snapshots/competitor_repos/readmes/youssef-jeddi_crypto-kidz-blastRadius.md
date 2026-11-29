# crypto-kidz — Blast Radius

Our entry for the RWX *Blast Radius* track of the Builders Buildathon 2026: given a
patch to sqlglot (pinned at `eb11aec`), pick the tests that can catch it and split
them across up to 8 workers.

## How it works

### 1. Maps built once from the pinned commit (`tools/`, committed as `brmap/`)
- **Line coverage per test.** Every sqlglot test runs in its own forked process under
  `sys.monitoring` (LINE and PY_START events, so one-line lambdas count too). Python
  subprocesses a test spawns (process pools, `python -c`) are traced as well
  (`tools/sitecustomize.py`).
- **Files** each test opens (fixtures) and directories it really lists.
- **Classes** each test instantiates (dialects, parsers, generators, tokenizers,
  expressions), with a dialect's tokenizer/parser/generator counted as used by the
  dialect's users.
- **Imports** each test requests at run time, and, per test file, the modules its import
  really loads (sqlglot loads dialects lazily, so the static import graph is not enough).
- **Import time.** Which lines and functions run while modules are imported (templates
  are parsed at import), and which classes get instances then.
- **Def-use for constants.** For class and module level assignments, the tests that read
  the assigned names at run time, unless they are read at import or class-creation
  time (then a wider fallback applies).
- **Per-subtest coverage** for three heavy tests, used by the run-time probes below.

All maps describe the pinned commit only; nothing is derived from patches.

### 2. Selector at run time (`brsel.py`)
For each patch:
- Python edits are mapped to the smallest enclosing statement; we select the tests that
  executed it. Edits that replace lines are located where the old lines were.
- Signature, class-level, module-level, import-line and file add/remove/rename edits
  each have their own, wider rules; anything that can break an import selects every
  user of the affected modules.
- Edits that leave the code unchanged (comments, docstring text, formatting: same syntax
  tree) and `is`/`==` swaps that cannot differ (`None`, identity-compared enums) select
  nothing beyond tests that read the source file.
- Fixture and data files select the tests that opened them; pytest configuration
  selects everything.

### 3. Run-time probes (`brprobe.py`)
Three heavy tests are checked by running part of them against the patched sqlglot
(an overlay in `/tmp`), only when the probe is expected to pay for its CPU time:
- `test_generator_memory`: only the dialects whose subtests run the edited code.
- `test_execute_tpcds`: only the affected queries; or, when the edited code runs only
  while queries are prepared, re-prepare them (parse, optimize, plan, DuckDB SQL) and
  compare with hashes recorded on the pinned commit.
- `test_max_nodes`: a scaled-down replica that runs a superset of the real test's
  sqlglot lines.
A probe can only drop its own test, and only when it passes; any error keeps the test.

### 4. Packing
Longest-first greedy onto the worker count (1–8) that minimises busiest worker + 2 s
per worker.

## Validation
`tools/mutants.py` generates synthetic patches (operator flips, constants, deletions,
renames, imports, decorators, defaults, swaps, string edits, fixtures, file adds and
deletes, multi-file). `tools/label.py` labels them by running the full suite in the
labeling image (it reproduces all 30 sample answers exactly). These labels are used
only to measure misses; they are not shipped and the selector never reads them.

## Running it

```sh
tools/fetch.sh                 # starter kit + sqlglot checkout
tools/run_map.sh               # rebuild brmap/ (needs kit/requirements.lock installed)
tools/eval.sh docker           # score on the 30 sample commits, also in Docker
```

## Reused code and licenses

- The track's starter kit (base image digest in `Dockerfile`; `score.py` used in
  `tools/eval.sh`, fetched at evaluation time, not vendored).
- [sqlglot](https://github.com/tobymao/sqlglot) (MIT), downloaded at the pinned commit
  during the image build and during map building. The probes run parts of sqlglot's own
  tests (`tests/test_generator.py`, `tests/test_executor.py`, `tests/test_parser.py`).
- duckdb, numpy, pandas, python-dateutil, pytz, tzdata at the starter kit's locked
  versions (needed by those tests); pytest and the rest of the kit's
  `requirements.lock` for map building only.

MIT licensed, see `LICENSE`.
