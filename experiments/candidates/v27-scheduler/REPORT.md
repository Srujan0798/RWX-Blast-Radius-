# A5 — Scheduler / Worker Optimization — REPORT

**Verdict: NO WINNER. No change promoted.** The baseline scheduler in this candidate
is provably optimal for its selected test sets, so no deterministic scheduling
change can lower simulated seconds while keeping selection identical. The candidate
directory is left byte-identical (in behavior and output) to verified v26.

---

## 0. Environment / integrity notes

- Working dir: `experiments/candidates/v27-scheduler/` only. Root `src/`, `tests/`,
  `maps/`, `Dockerfile`, `release/`, and ledgers were never edited.
- The root `src/coverage_selector.py` is currently CORRUPTED by the known
  concurrent-writer defect (`AttributeError: 'CoverageSelector' object has no
  attribute '_is_same_dialect_or_agnostic'`). It cannot reproduce 127.763 s.
  I therefore seeded the candidate from the clean, certified v26 snapshot at
  `experiments/candidates/v26-narrow-astdialect/`, which reproduces 127.763 s exactly.
- `build/local_score.py` and `build/local_run.py` were invoked from the root as
  read-only tools; `--src-root` set to the candidate root (parent of `src/`),
  `--root` set to the candidate root, and `--source-root` set to the pinned sqlglot
  checkout at
  `/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot`.

## 1. Baseline (seed = verified v26, unmodified scheduler)

```
python3 build/local_score.py --src-root experiments/candidates/v27-scheduler \
  --root experiments/candidates/v27-scheduler \
  --source-root /var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot --detail
python3 build/local_run.py --src-root experiments/candidates/v27-scheduler \
  --root experiments/candidates/v27-scheduler \
  --source-root /var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot \
  --output /tmp/v27_baseline.jsonl
python3 -m unittest discover -s experiments/candidates/v27-scheduler/tests -q
```

| Metric | Value |
| --- | --- |
| Simulated seconds | **127.763** |
| Misses | **0** |
| Selected tests | ~5809 (30 commits, 25 non-empty) |
| Unit tests | **95 / 95 OK** |
| Output SHA-256 | `bb7baf0a39ace9821fd63785cafd0a6de743c441ac7ee0b95d1de864eac5f894` |

The output SHA matches the certified v26 stdout SHA recorded in `HANDOFF.md`,
confirming the candidate seed is byte-identical to verified v26.

## 2. Optimality proof (decisive evidence)

`evidence/check_selected_opt.py` computes, for every commit and every k=1..8, the
theoretical lower bound on official cost for **any** partition of the selected set:

```
LB(k) = max( ceil(sum(selected_durations)/k), max_single_selected_duration ) + 2000*k
```

Result: for all 25 non-empty commits, `baseline_cost == min_k LB(k)`, delta = 0 ms
everywhere (`ANY_GAIN_POSSIBLE = False`). Highlights:

| commit | sel | base k | base cost | best LB cost | delta |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2jrq | 79 | 2 | 25454 | 25454 | 0 |
| 3utz | 37 | 2 | 25454 | 25454 | 0 |
| 4d63 | 347 | 2 | 9477 | 9477 | 0 |
| 535z | 140 | 2 | 7790 | 7790 | 0 |
| ktz3 | 128 | 2 | 6965 | 6965 | 0 |
| rszg | 4 | 1 | 5775 | 5775 | 0 |

`evidence/analyze.py` independently shows that after free-fill the final multiset is
also perfectly balanced: `M0 == LB` for every commit (gap 0 ms), so re-partitioning
the final assigned set cannot reduce `max_load` either.

Consequence: the 25.454 s bottleneck commits (2jrq/3utz) are bounded below by a single
21454 ms test and by `ceil(sum/2)`, so no re-partition helps; each additional worker
costs 2000 ms, so k>2 only adds cost. The score floor given these selected sets has
already been reached.

## 3. Approaches implemented, measured, and rejected

For each: restore pristine scheduler → implement variant → run 95 unit tests → run
`local_run` (score + misses) → compare output to baseline with
`evidence/compare_outputs.py` (exact bytes + per-commit test multiset) → run
`local_score`. Saved outputs are in `evidence/output.<approach>.jsonl`.

| # | Approach | Unit tests | Sim. s | Misses | Output vs baseline | Verdict |
| --- | --- | --- | ---: | ---: | --- | --- |
| 1 | Exact DP subset-sum for k=2,3 (agent2-style, on v26) | 95/95 OK | 127.763 | 0 | byte-identical | **REJECT** — 0 gain, extra CPU |
| 2 | LPT + local-search imbalance correction (better packing for skew) | 95/95 OK | 127.763 | 0 | multiset identical, byte order differs | **REJECT** — 0 gain, extra CPU |
| 3 | Reversed nonzero free-fill (descending, best-fit) | 95/95 OK | 127.763 | 0 | multiset differs on 2jrq, 3utz | **REJECT** — changes selection, 0 gain |
| 4 | Remove nonzero free-fill (zero-ms only) | **94/95** (1 failure: `test_free_fill_uses_actual_excluded_catalog_slack`) | 127.763 | 0 | multiset differs on 2jrq, 3utz | **REJECT** — test failure + selection change |
| 5 | Hybrid: post-free-fill re-partition of exact final multiset | 95/95 OK | 127.763 | 0 | byte-identical | **REJECT** — 0 gain, extra CPU |

Every approach preserved zero misses and 127.763 s simulated. None produced a
strictly lower simulated score, so all are rejected by the task's decision rule.
Approaches 3–4 additionally violate the "selection must remain identical"
invariant; approaches 1–2 and 5 add CPU time (the scored total is simulated + CPU),
making them strictly worse even at equal simulated seconds.

## 4. Final state (baseline restored)

```
cp evidence/worker_scheduler.baseline.py src/worker_scheduler.py
python3 -m unittest discover -s tests -q                      # 95/95 OK
python3 ../../../build/local_run.py --src-root . --root . \
  --source-root /var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot \
  --output /tmp/v27_final.jsonl                                # 127.763 s, 0 misses
python3 evidence/compare_outputs.py /tmp/v27_baseline.jsonl /tmp/v27_final.jsonl
```

- `src/worker_scheduler.py` SHA-256: `fa909b5c7ae94695ebfe419f124cac427c479541cd70f2d1de609d6495669bc5`
- Final output SHA-256: `bb7baf0a39ace9821fd63785cafd0a6de743c441ac7ee0b95d1de864eac5f894`
- Byte-identical to baseline; 95/95 tests OK; 127.763 s; 0 misses.

## 5. Docker harness

Not run: the harness step is conditional on a strictly better winner, and no winner
exists. Reference only (from `HANDOFF.md`, not re-measured here): certified v26 ZIP
SHA-256 `d751765155ca59a8054cfafc1502233d737689c5d33554d894fd24cf978630a9`,
stdout SHA `bb7baf...` — matching this candidate's output SHA.

## 6. Commands used (fast tools)

```
python3 build/local_score.py --src-root <cand> --root <cand> --source-root <sqlglot> --detail
python3 build/local_run.py   --src-root <cand> --root <cand> --source-root <sqlglot> --output /tmp/v27_<x>.jsonl
python3 -m unittest discover -s <cand>/tests -q
python3 <cand>/evidence/compare_outputs.py /tmp/v27_baseline.jsonl /tmp/v27_<x>.jsonl
python3 <cand>/evidence/check_selected_opt.py
python3 <cand>/evidence/analyze.py
```

## 7. PROBLEM / NEXT ACTION

- **PROBLEM:** No score improvement is possible from scheduling alone. The baseline
  equals the theoretical cost lower bound on every commit; the two large commits are
  bounded by a single ~21.45 s test, and free-fill already balances the assigned
  multiset perfectly. Any attempt to change free-fill either changes selection or
  leaves cost unchanged while adding CPU.
- **NEXT ACTION:** Do not integrate anything from this candidate. Further score
  reduction requires changing the *selector* (fewer/correct selected tests), not the
  scheduler — e.g. safe narrowing of `ast_dialect_tests` / equivalence and type-index
  mechanisms while preserving zero misses, which belongs to a different agent track.
  Separately, root `src/coverage_selector.py` must be restored from the certified v26
  snapshot before any root-level work; the concurrent writer must be stopped.
