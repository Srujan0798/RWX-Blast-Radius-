# 04 — OUTPUT CONTRACT AND STRICT VALIDATION

**Class: VERIFIED FACT** (the rules and their order are from `SCORING.md`).

## 4.1 The required output

One line per commit, on stdout, UTF-8, `\n`-separated:

```json
{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}
```

- `commit` — a string, and **the id of a commit in `/data/commits`**.
- `workers` — a list of lists of **whole** test numbers.
- A trailing newline's empty piece is ignored; empty stdout has no lines.
- **A BOM is not removed** — a line starting with one is not JSON.

## 4.2 The validation checklist — the server checks these **in order**, and the
## first rule a line breaks rejects the whole run

| # | Rule | Code | Our guard |
|---|---|---|---|
| 1 | the line is standard JSON (`NaN`/`Infinity` are not) | `not_json` | `json.dumps` of `int`/`str`/`list` only |
| 2 | an object with **exactly** two keys, `commit` (str) and `workers` (list) | `wrong_shape` | we build the dict with exactly those two keys |
| 3 | `commit` is a known commit id | `unknown_commit` | we iterate `/data/commits/*.patch` itself |
| 4 | no earlier line has the same `commit` | `repeated_commit` | one line per file, emitted once |
| 5 | every worker is a list, every item a **whole number** (`3.0` counts; `true`, `"3"`, `3.5` do not) | `wrong_shape` | we emit `int` test numbers |
| 6 | every number is in `tests.json` | `unknown_test` | our numbers come from the map, which is keyed by `tests.json` |
| 7 | no number twice in the line, in one worker or across workers | `repeated_test` | we select into a `set` |
| 8 | after empty workers are dropped, ≤ 8 workers remain | `too_many_workers` | the partitioner never exceeds 8 |
| 9 | stdout is UTF-8 | `not_utf8` | we write ASCII-only JSON |
| 10 | every commit in `/data/commits` has a line | `missing_commit` | we emit one line per patch file, always |

## 4.3 The run-level rejections

| Cause | Consequence |
|---|---|
| crash | the run is rejected; **never changes your best score** |
| timeout | rejected (3 min practice / 4.5 min final) |
| memory-limit overrun | rejected (4 GB) |
| stdout > 2 MB | rejected |
| build failure | rejected |
| broken rule | rejected, with the rule name and the line number — **never the line's content** |

**The rejection message names the rule and the line number but never the
content** — so a rejected run tells you *where*, not *what*. Our local
reproduction of the same checks is therefore not optional.

## 4.4 Submission-level rules

| Rule | Source | Our compliance |
|---|---|---|
| public GitHub repository, Dockerfile at the **top** | track page | `product/Dockerfile` |
| ≤ 20 MB, no submodules, no LFS | track page | 5.1 MB, plain files |
| every submitted commit retained in the repo's history | track page | we never force-push or rewrite history after submitting |
| no duplicate repository/commit/archive with another team | track page | our repo and every artefact is ours |
| 1 submission per hour | track page | the submit/no-submit decision is recorded in the benchmark ledger |

## 4.5 The checklist we actually run before every submission

1. `python3 harness/golden.py` → **zero misses**, and the official scorer
   agrees to 0.001 s.
2. A local run of the **product** under the scorer's exact flags
   (`--network none --cpus 2 --memory 4096m --pids-limit 256 --read-only
   --tmpfs /tmp:rw,size=64m --user 65534 --env HOME=/tmp`) → exit 0, one line
   per commit, stdout < 2 MB.
3. A dry-run of the organisers' own `score.py` on that output → no rejection code.
4. `du -sb repo` ≤ 20 MB; `git ls-files` contains no submodule or LFS pointer.
5. The commit exists in the repo's history and the repo is public.
