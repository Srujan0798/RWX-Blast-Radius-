# RWX Blast Radius — Input Contract

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. tests.json

### Location
`/data/tests.json`

### Schema
```json
{
  "tests": [
    {
      "number": 0,
      "id": "tests/test_parser.py::TestParser::test_union",
      "file": "tests/test_parser.py",
      "seconds": 0.031
    }
  ],
  "skipped": ["tests/test_skipped.py::test_name"]
}
```

### Field Definitions

| Field | Type | Description |
|---|---|---|
| `number` | integer | Unique test identifier, starting from 0, no gaps |
| `id` | string | Full pytest test identifier (file::class::method or file::function) |
| `file` | string | Path to test file relative to repository root |
| `seconds` | float | Recorded test duration in seconds, 3 decimal places |

### skipped Key
- `skipped` is a list of test identifiers (same format as `id`)
- These tests are skipped in the scoring environment
- They **cannot fail** and have **no number assigned**
- They should **not** appear in any worker assignment

### Key Properties
- Numbers run from 0 with **no gaps**
- The order in `tests.json` is the order tests are listed
- `seconds` is the recorded duration used for scoring (not dynamically measured at runtime)

---

## 2. Commit Patches

### Location
`/data/commits/<id>.patch`

### Format
- Unified diff format
- One file per commit
- Filename = `{commit_id}.patch`
- The commit ID is the filename without `.patch`

### Content
Each patch is a unified diff against sqlglot at the pinned commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`.

A unified diff contains:
- File headers (`--- a/path/to/file` and `+++ b/path/to/file`)
- Hunk headers (`@@ -start,count +start,count @@`)
- Context lines (unchanged)
- Removed lines (prefixed with `-`)
- Added lines (prefixed with `+`)

### What Can Be Extracted from a Patch
1. **Changed files:** Files that appear in the diff header
2. **Changed lines:** Line numbers in hunks (both removed and added)
3. **Edit type:** Add, modify, delete (from file headers and hunk context)
4. **Content changes:** The actual added/removed code (for deeper analysis)

### Commit Independence
"Each one stands alone." [VERIFIED FACT — SRC-002]
- No state carries between commits
- The order of commits does not matter
- Each patch is evaluated independently

---

## 3. Sample Answers (Starter Kit Only)

### Location
Inside `blast-radius-sample.tar.gz` only

### Schema
```json
{
  "commits": {
    "commit_id": {
      "failing": [12, 845],
      "kind": "code"
    }
  }
}
```

### Field Definitions

| Field | Type | Description |
|---|---|---|
| `failing` | list of integers | Test numbers that fail on this commit |
| `kind` | string | Category of change (e.g., "code", "comment") |

### Critical Restriction
**These answers are ONLY available in the sample/starter kit.** They are NOT available in practice or final evaluation. Using them as a lookup table for the actual competition is explicitly prohibited by the rules.

**However**, they are invaluable for:
- Local validation and benchmarking
- Understanding the distribution of commit types
- Training risk stratification models
- Evaluating selector recall

---

## 4. Unknowns Until Phase 2

The following require direct inspection of the starter kit:
- Exact number of tests in tests.json
- Exact test runtime distribution (mean, median, max, variance)
- Number of skipped tests
- Exact structure of the 30 sample commit patches
- Distribution of commit kinds (code, comment, etc.)
- How many tests typically fail per commit
- Whether failing tests cluster in specific modules
