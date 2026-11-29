# INTEL-004 — Track B proof of work: a correct pipeline, and a runtime gap

**Class:** EXPERIMENTALLY VALIDATED
**Seats:** AGENT_03 (Data Engineering) — authored and measured · AGENT_01 (systems) — reviewed and incorporated
**Sources:** SRC-008, SRC-009, SRC-010, SRC-011

## What was built

| Artefact | What it is |
|---|---|
| `ss_work/pipeline/reference.py` | the oracle — plain Python, no engine in the logic path |
| `ss_work/pipeline/fast.py` | the fast implementation, DuckDB 2.0.1 |
| `ss_work/pipeline/fast_polars.py` | the same pipeline in Polars 2.1.0, for the engine comparison |
| `ss_work/scripts/run_fixtures.py` | runs an implementation on the 36 fixtures and diffs both tables |
| `ss_work/scripts/differential.py` | runs reference and fast on one dataset and diffs the tables exactly |
| `ss_work/scripts/probes.py` | 14 hand-computed micro-probes |
| `ss_work/scripts/dialect_probe.py` | the exact CSV-dialect behaviour of DuckDB and Polars |
| `ss_work/scripts/engine_compare.py` | DuckDB vs Polars: time, peak RSS, phase breakdown |

## Results

| Check | Result |
|---|---|
| 36 edge-case fixtures | **36/36 pass**, all three implementations |
| `dev-answer/` (seed 1, 1 M events) | **0 differing rows** in `user_daily` (117 038 rows) and `campaign_daily` (27 400 rows) |
| Differential vs the reference, seeds 2–8 | **8/8 seeds identical**, `EXCEPT ALL` in both directions so duplicated keys are caught too |
| Hand-computed micro-probes | **28/28** (14 rules × 2 implementations) |
| Engine verdict | **DuckDB + a hand-written dialect layer.** Polars is ~2× faster at the CSV stage but its reader **silently pads ragged rows and eats CR**, and its import alone costs 0.57 s |

Two probes initially disagreed with the *hand-written expectation* and not
with the implementations: the session-gap probe (a gap of exactly 30 min
keeps two events in one session, so the third event at +1 ms is still in that
session) and the credit probe (a campaign whose click is 1 ms **after** the
session start gets **no row at all**, not a row of zeros). Both
implementations agreed with each other and with `rules.md`; the expectations
were corrected. **This is why the probes exist.**

## The finding that keeps Track B a backup

20 M events is **1.85 GB of CSV**. The leader's board number is **0.63 s**,
which is **2.9 GB/s end-to-end**. DuckDB's CSV reader **alone**, with no
processing at all, needs **2.5 s** on that file in this sandbox.

> **The leaders are running native Rust or C++.** Our verified-correct DuckDB
> pipeline runs the 1 M dev set in 15.9 s on a contended 2-CPU sandbox;
> extrapolated to 60 M it lands around 50–90 s, against a leader whose 60 M
> number is plausibly 2–4 s.

So Track B's remaining gap is **not** "use a faster engine" — it is a
**native rewrite**, with zero tolerance for a single wrong row.

## Residual risks, named

1. **The 60 M final was never executed** — the generator OOMs in a 3 GB
   sandbox at 60 M. The extrapolation assumes linearity, which holds for the
   parse, the dedup and the aggregations but **not** for the sessioniser's
   O(n log n) sort, and not for memory (a 64.7 M-row sort at 60 M, which is why
   the pipeline sets a memory limit and a `temp_directory` to spill to
   `/scratch`).
2. **The whale-person attribution** is computed in session-rank space (the
   naive join explodes to ~10⁹ pairs for a whale with 25 k–75 k clicks) and is
   the least-directly-tested piece.
3. **The `\r` fallback** takes a different code path (an exact reader) from
   files without CR; only fixture E20 exercises it.

## Incorporation into the selection

Track B's *correctness* objection is **resolved** — so the scorecard's
criterion-1 and criterion-3 scores for Track B rose (6.5 → 6.0 and 6.0 →
6.5 respectively: criterion 1 fell because the *runtime* is now the
obstruction, criterion 3 rose because the differential method is proven). The
conclusion is unchanged: **Track B is the backup, and switching to it means
committing to a Rust rewrite, not to a faster SQL dialect.**
