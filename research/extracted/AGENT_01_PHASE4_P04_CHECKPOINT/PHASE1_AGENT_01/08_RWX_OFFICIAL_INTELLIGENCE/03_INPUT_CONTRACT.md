# 03 — INPUT CONTRACT

**Class: VERIFIED FACT** for the guarantees; **INFERENCE** where marked.

## 3.1 `/data/tests.json`

```json
{"tests": [{"number": 12, "id": "tests/test_parser.py::TestParser::test_union",
            "file": "tests/test_parser.py", "seconds": 0.031}],
 "skipped": ["tests/dialects/test_sqlite.py::TestSQLite::test_variadic_iif_execution"]}
```

| Property | Guarantee | Class |
|---|---|---|
| `number` | runs from 0 with **no gaps**, in the order listed | VERIFIED FACT (SCORING.md) |
| `id` | pytest node id | VERIFIED FACT |
| `file` | the test's file path | VERIFIED FACT |
| `seconds` | three decimal places | VERIFIED FACT |
| `skipped` | names tests the organisers' environment skips; **they cannot fail and have no number** | VERIFIED FACT |
| numbering ↔ node id | **not stated** — we derived it | INFERENCE |

**The numbering relationship — derived and then independently confirmed.**
The organisers' set is *our* pytest collection minus the skipped test:
`pytest --collect-only` on sqlglot @ `eb11aec` yields **1621 node ids in
byte-identical order** to `tests.json`'s 1620 entries plus the one skipped id.
That was checked two ways (collection identity, and the coverage build's
`1620 passed, 1 skipped` summary line) — **CROSS-VERIFIED**. The practical
consequence: **a coverage map measured in our environment aligns 1:1 with the
organisers' test numbers**, which is what makes a committed map usable at all.

## 3.2 `/data/commits/<id>.patch`

| Property | Guarantee | Class |
|---|---|---|
| Format | one unified diff per commit | VERIFIED FACT |
| Base | sqlglot at `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` | VERIFIED FACT |
| Independence | "Each one stands alone: none builds on another." | VERIFIED FACT (README) |
| Identifier | the file name without `.patch` | VERIFIED FACT |
| Content | changed files, and within them the added / removed / modified lines | VERIFIED FACT |
| Renames, new files, deletions | **not stated** — we must handle them defensively | INFERENCE |

**What is guaranteed about the *contents* is thinner than it looks.** The
rules guarantee the diff *applies to the pinned base*; they do not say the
patches will be single-file, will touch only Python, will be syntactically
valid, or will avoid test files. The 30 sample commits are single-file
mutations in four kinds (`code` 16, `fixture` 8, `multi` 3, `comment` 3) —
but the final has "kinds of change not in practice", so the input contract
must be treated as **open-ended**.

## 3.3 The sample patches, measured

| Kind | n | Typical shape | Failing-set size |
|---|---|---|---|
| `code` | 16 | one line in `sqlglot/**.py` | 0 (10 of them) or 1–37 |
| `fixture` | 8 | one line in `tests/fixtures/optimizer/*.sql` | exactly 1 |
| `multi` | 3 | 2–3 files at once | 1–3 |
| `comment` | 3 | a comment added | 0 in all three samples |

**12 of 30 break nothing** — the correct answer for those is `"workers": []`,
cost 0. The failing-count histogram is `{0: 12, 1: 13, 2: 1, 3: 1, 8: 1, 10: 1,
37: 1}`.

## 3.4 What we must not assume, and what we must assume

**Must assume (safe):**
- the diff applies to the pinned base;
- the file paths in the diff are repo-relative and use forward slashes;
- the test numbers are the ones in `tests.json`.

**Must NOT assume (defensive handling required):**
- that a patch touches one file, or one language;
- that a patch is syntactically valid Python — **a patch that breaks a module's
  syntax is an import error, and then every test in the files that import it
  fails**;
- that a patch never touches a test file — a test file that cannot be
  imported fails *all* of its tests;
- that a patch never adds a file — a new module may be imported by an existing
  test;
- that a patch never deletes or renames.
