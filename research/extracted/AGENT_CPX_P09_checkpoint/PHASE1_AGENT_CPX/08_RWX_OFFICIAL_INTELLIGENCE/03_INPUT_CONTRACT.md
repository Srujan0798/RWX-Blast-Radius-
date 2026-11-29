# 03 — Input Contract

## 3.1 `/data/tests.json` (VERIFIED FACT, S-003)
```json
{"tests": [{"number": 12, "id": "tests/test_parser.py::TestParser::test_union",
            "file": "tests/test_parser.py", "seconds": 0.031}, ...],
 "skipped": ["tests/dialects/test_sqlite.py::TestSQLite::test_variadic_iif_execution"]}
```
- `number`: 0…N−1, no gaps, in listed order. A parser should still index by `number` instead of assuming list position; it is cheap and rules out errors if the order ever differs.
- `seconds`: three decimals. `round(seconds*1000)` is an exact ms integer.
- `skipped`: ids without numbers. They can never be output or fail.

Observed in the sample `tests.json` (VERIFIED FACT, read-only inspection):
- 1620 tests in 58 files, 103.047 s in total, 1 skipped id.
- No parametrised (`[...]`) ids: every id is `file::Class::method`.
- Two test modules in the repo are **not** in tests.json: `tests/test_docs.py` (doctests) and `tests/test_integration_loader.py`. Doctest failures from docstring edits therefore cannot count as failures.

**UNRESOLVED (U-01):** whether the practice and final `tests.json` equal the sample one. **INFERENCE:** they should, since every patch targets the same pinned commit and durations are "the seconds it took us to run". The selector must still read the mounted file at run time, never a committed copy.

## 3.2 `/data/commits/<id>.patch` (VERIFIED FACT, S-003/S-004)
"One unified diff against the pinned sqlglot commit." Each one is independent of the others.

Observed in the 30 sample patches (VERIFIED FACT):

| Feature | Count |
| --- | --- |
| `diff --git` file sections | 35 (27 commits touch 1 file, 1 touches 2, 2 touch 3) |
| `index` lines | 35 |
| new / deleted / rename / mode change / binary | **0** |
| "\ No newline at end of file" | 0 |
| Files touched | tests/fixtures 11; sqlglot/parsers 5; generators 5; dialects 5; optimizer 3; typing 2; transforms, serde, expressions, executor 1 each |
| Edits to `tests/*.py` | 0 |

So the sample uses git-format diffs with only in-place modifications. The final explicitly includes "kinds of change not in practice" (RQ-30). **HYPOTHESIS:** these may include new files, deletions, renames, edits to test modules or `conftest`/`helpers.py`, `setup.py`/`pyproject` changes, non-Python files and multi-file refactors. The parser must not crash on any of them.

### Robust-parser requirements (engineering consequence)
| Case | Required handling |
| --- | --- |
| `rename from/to`, `similarity index` | treat both the old and new paths as touched; a pure rename can break imports |
| `new file mode` / `--- /dev/null` | new module: map via its importers (none at baseline), so fall back to a package/dir-level conservative selection |
| `deleted file mode` / `+++ /dev/null` | every importer of that module may fail to import → select all tests in files that import it, transitively |
| `old mode/new mode` only | normally harmless; still not "promised" harmless |
| `GIT binary patch` / `Binary files … differ` | no hunks; fall back to file-level mapping |
| No `diff --git` header (plain `---/+++`) | the parser must accept plain unified diffs as well |
| CRLF line endings, non-UTF-8 bytes, missing final newline | read bytes; decode with `surrogateescape`/`latin-1`; never raise |
| Empty patch file | valid commit with no change → safe answer is unclear (comment-only rule); select by policy, never crash |
| Hunk header `@@ -a,b +c,d @@` with b or d omitted (means 1) | handle per the GNU unified format |
| Edits to `tests/fixtures/**` | map by fixture-consumer map (fixture files are read by test code, not imported) |
| Edits to a `tests/*.py` file | at minimum all tests in that file (it may fail to import), plus importers of helpers |

A crash or exception in parsing one patch must never stop output: catch per commit, log to stderr and fall back to a conservative selection for that commit (05 §5.5 "safe zero vs unsafe omission").

## 3.3 What the program does not get
- No answers (only the sample ships `answers.json`; the program "never sees" it, even in `make sample`).
- No network at run time.
- No feedback about its practice output beyond (simulated, CPU, misses) per run.
