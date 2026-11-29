# Unresolved Questions for Phase 2 (`UNRESOLVED`)

1. Exact JSON schema of `/data/tests.json` (field names, skipped-test representation, subtest indexing).
2. Exact integer-millisecond rounding rule (`round()` vs `ceil()` vs `floor()`) in `SCORING.md`.
3. Exact behavior on duplicate/missing commit lines in `stdout`.
4. Exact count and structure of the 30 sample commits and starter selector in `blast-radius-sample.tar.gz`.
5. Whether `sqlglot[c]` (mypyc) is installed or pure-Python `sqlglot` is used by the scorer's `pytest` runner (`SRC-14` notes `sqlglot[c]` disables subclassing).
