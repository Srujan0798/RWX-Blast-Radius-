# 08 — Coverage-Based Selection (P05 v1.0)

## 1. Evidence (VERIFIED full texts / docs)
- **pytest-rts (B14)**
  - Mechanism: coverage.py map plus git diff.
  - PAPER-REPORTED: mutation-based evaluation on 3 projects; missed-fault rate 0–2% at file level and 16–24% at line level.
  - The authors attribute the high line-level miss rate partly to their basic mutation approach.
- **pytest-testmon (B15)**
  - Mechanism: block checksums over coverage.py data; "There is no heuristics involved".
  - Stated assumption: a "method body which is not reached/executed by a specific test cannot influence outcome of that test".
  - Its reliability is stated to equal coverage.py's limits. No published evaluation.
- **NameRTS (B12)** criticises coverage RTS for Python: import-time global code is executed once and is either attributed to everything (inflation) or to nothing.

## 2. Measured on sqlglot (E-P5-4, VERIFIED, coverage.py 7.17.4, `dynamic_context = test_function`)
| Quantity | Value |
| --- | --- |
| Test contexts | 1,615 (+1 empty) |
| Covered source lines | 53,579 in 184 files |
| Lines covered only in the empty (import/collection) context | **15,359 (28.7%)** |
| Tests per covered line: mean / median / p90 / max | 46.6 / 1 / 59 / 1,583 |
| Lines covered by > 50% / > 90% of tests | 1,037 / 373 |
| Files touched by > 50% / > 90% of tests | 9 / 7 |
| Mean fraction selected for one random changed covered line | 2.89% |
| Mean fraction selected for one random changed covered file (file-level) | 9.43% |

INFERENCE:
1. **sqlglot is not dominated by coverage inflation.** Line-level coverage is selective: 2.9% of tests for a random line. B12's critique ("inflated") is project-dependent. Here the bigger problem is the opposite one: **under-attribution**.
2. **Under-attribution is a safety hole.** 28.7% of covered lines belong to no test. A naive line-coverage selector selects nothing for edits to class bodies, table literals, decorators and module constants, yet these are exactly sqlglot's dialect tables. The safe completion needs one of:
   - (a) attribute import-time lines to every test that imports the module. That is safe but inflated, roughly the import closure, 27.7% of modules per test file.
   - (b) name-level reads of table entries (file 07 §4.1).
   - (c) a conservative fallback.
3. "High coverage ≠ semantic dependency" (P05 rule): a line covered by 1,583 tests (for example a parser entry point) is executed by nearly all tests, but most of them would not fail for most edits to it. Coverage gives an **over-approximation of modification-traversing tests** (B02), not of failing tests. The gap between them is where prediction would act (file 09).

## 3. Rule-compliance (from 08/06)
- A1 (line/branch coverage map from running the suite at eb11aec) is ALLOWED and named.
- Coverage keyed by code location → tests is not a patch-to-failure lookup.
- Turning coverage into "edit kind → tests" (for example "comment edits → none" learned from labels) is P3, PROHIBITED.
- Deriving "comment-only → no bytecode change → no test" from the **semantics of the change itself** (checksum equality) is a computation on the patch and code, A5. It is not learned from labels, so it is compliant (INFERENCE; flagged for the rule-reviewer in 17, U-P5-07).

## 4. Variants to evaluate (→ 15/16)
| Variant | Safety expectation | Precision expectation |
| --- | --- | --- |
| C0 line coverage, raw | unsafe (import-time lines) | high |
| C1 line coverage + import-time lines → tests importing the module | safe for executed code; unsafe for new dispatch | low for table edits |
| C2 function-level coverage + bytecode checksums (testmon/NameRTS-like) | as C1, if the empty context is handled | higher (formatting/comment no-ops dropped) |
| C3 C2 + NameRTS-style SharedVariable/registry handling | target candidate | target candidate |
