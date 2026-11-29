# Output Contract & Validation Checklist (`SRC-02`)

## Format (`VERIFIED FACT`)
- Print **one UTF-8 JSON line per commit** to `stdout`:
  - Valid non-empty: `{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}`
  - Valid empty: `{"commit": "k7q2", "workers": []}`
- Logs must go to `stderr` only.

## Rejection Conditions (`VERIFIED FACT`)
- Any non-JSONL output on `stdout`, or `stdout > 2 MB`.
- `> 8` nonempty workers in a commit.
- Duplicate test number within a commit, or test number not in `/data/tests.json`.
- Crash, timeout (`> 3 min` practice / `> 4.5 min` final), OOM (`> 4 GB`), or failed build.
- Exact handling of duplicate/unknown commit IDs or line ordering: `UNRESOLVED` (`SRC-06`).
