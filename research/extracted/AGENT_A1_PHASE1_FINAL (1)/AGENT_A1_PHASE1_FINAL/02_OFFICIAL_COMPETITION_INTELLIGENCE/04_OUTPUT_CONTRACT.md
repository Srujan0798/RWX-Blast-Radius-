# RWX Blast Radius — Output Contract and Validation

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. Required Output Format

One JSON line per commit to stdout.

### Per-Commit Object
```json
{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}
```

### Field Definitions

| Field | Type | Constraints |
|---|---|---|
| `commit` | string | Must be a valid commit ID from `/data/commits` |
| `workers` | list of lists | Each inner list contains test numbers (integers) |

### Worker Representation
- Each inner list = one worker's assigned tests
- `"workers": []` = run nothing for this commit
- Empty inner lists are **dropped** before validation
- Example: `[[1, 2], []]` is treated as one worker with tests [1, 2]

---

## 2. Validation Rules (Checked in Order)

The scorer checks each line in this order. The **first** rule a line breaks rejects the run.

| Order | Rule | Code | Description |
|---|---|---|---|
| 1 | Standard JSON | `not_json` | Must be valid JSON. `NaN` and `Infinity` are not allowed |
| 2 | Object shape | `wrong_shape` | Exactly two keys: `commit` (string) and `workers` (list) |
| 3 | Valid commit ID | `unknown_commit` | `commit` must be an ID from `/data/commits` |
| 4 | No duplicate commits | `repeated_commit` | No earlier line may have the same `commit` |
| 5 | Whole numbers | `wrong_shape` | Every item in `workers` is a list; every item of those is a whole number. `3.0` counts as 3. `true`, `"3"`, `3.5` do not |
| 6 | Known test numbers | `unknown_test` | Every number must be a test number in `tests.json` |
| 7 | No duplicates | `repeated_test` | No number appears twice in the line (within or across workers) |
| 8 | Max 8 workers | `too_many_workers` | After dropping empty workers, at most 8 workers remain |

### Post-Line Checks
- **Missing commits:** Every commit in `/data/commits` must have a line (`missing_commit`)
- **UTF-8 validity:** Stdout must be valid UTF-8 (`not_utf8`)
- **Byte order mark:** Not removed; a BOM at line start makes it invalid JSON

---

## 3. Critical Validation Details

### Rule 5: Whole Numbers
- `3.0` counts as the integer 3 (JSON numbers that are mathematically integers)
- `true` (boolean) does NOT count
- `"3"` (string) does NOT count
- `3.5` (non-integer float) does NOT count

### Rule 7: No Duplicate Tests
This applies **within a commit line only**. The same test number can appear for different commits.

### Empty Workers
`[[1, 2], []]` is treated as one worker (the empty inner list is dropped).
`[[], [], [3]]` is treated as one worker.
`[]` is treated as zero workers (run nothing).

### Line Order
Lines may come in any order. The scorer does not require commits to be in a specific sequence.

### Stdout Restrictions
- Send logs to **stderr only**
- Any non-JSON output on stdout fails validation
- Total stdout must not exceed **2 MB**
- Stdout must be valid UTF-8

---

## 4. Valid Examples

### Example 1: Run specific tests on two workers
```json
{"commit": "abc1", "workers": [[1, 2, 3], [4, 5]]}
```
Valid: 2 workers, tests 1–5 assigned, no duplicates, all requirements met.

### Example 2: Run nothing
```json
{"commit": "abc2", "workers": []}
```
Valid: 0 workers, cost = 0 for this commit (unless it has failing tests).

### Example 3: Single worker
```json
{"commit": "abc3", "workers": [[10]]}
```
Valid: 1 worker with test 10.

### Example 4: Empty inner list (dropped)
```json
{"commit": "abc4", "workers": [[1, 2], []]}
```
Valid: Treated as `[[1, 2]]` — one worker.

---

## 5. Invalid Examples

### Example 1: Not JSON
```
commit abc1 workers 1 2 3
```
Invalid: `not_json`

### Example 2: Wrong shape
```json
{"commit": "abc1", "tests": [1, 2, 3]}
```
Invalid: `wrong_shape` (key is `tests`, not `workers`)

### Example 3: Unknown commit
```json
{"commit": "xyz9", "workers": [[1]]}
```
Invalid: `unknown_commit`

### Example 4: Repeated commit
```json
{"commit": "abc1", "workers": [[1]]}
{"commit": "abc1", "workers": [[2]]}
```
Invalid: Second line gets `repeated_commit`

### Example 5: String test number
```json
{"commit": "abc1", "workers": [["1"]]}
```
Invalid: `wrong_shape`

### Example 6: Unknown test number
```json
{"commit": "abc1", "workers": [[99999]]}
```
Invalid: `unknown_test`

### Example 7: Duplicate test
```json
{"commit": "abc1", "workers": [[1, 2], [2, 3]]}
```
Invalid: `repeated_test` (test 2 appears twice)

### Example 8: Too many workers
```json
{"commit": "abc1", "workers": [[1], [2], [3], [4], [5], [6], [7], [8], [9]]}
```
Invalid: `too_many_workers` (9 nonempty workers after dropping empty ones)

---

## 6. Complete Submission Validation Checklist

Before submitting, verify:

- [ ] Dockerfile at repository root
- [ ] Repository is public on GitHub
- [ ] Repository size <= 20 MB
- [ ] No Git submodules or LFS files
- [ ] All commits to be submitted still exist in the repository
- [ ] Output is one JSON line per commit
- [ ] Each line has exactly `commit` and `workers` keys
- [ ] Each `commit` value is a string and matches a commit ID
- [ ] No duplicate commit IDs across lines
- [ ] Each `workers` value is a list of lists
- [ ] Every test number is an integer (or integer-valued float like 3.0)
- [ ] Every test number exists in tests.json
- [ ] No test number appears twice in the same commit line
- [ ] At most 8 nonempty workers per commit
- [ ] Every commit in /data/commits has a line
- [ ] Stdout is valid UTF-8
- [ ] No non-JSON output on stdout
- [ ] Stdout size <= 2 MB
- [ ] Logs go to stderr only
- [ ] Image builds successfully within 10 minutes
- [ ] Image runs within runtime constraints (2 CPU, 4 GB, 3 minutes)
