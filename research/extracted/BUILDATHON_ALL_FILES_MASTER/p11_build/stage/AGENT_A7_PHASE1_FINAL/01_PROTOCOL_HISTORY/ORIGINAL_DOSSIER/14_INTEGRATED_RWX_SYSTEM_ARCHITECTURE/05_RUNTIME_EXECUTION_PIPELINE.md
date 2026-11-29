# 05 — RUNTIME EXECUTION PIPELINE

P08 FILE 05 | AGENT A1 | 2026-11-21 | Protocol §3 Layer B: the per-batch and per-commit execution
sequence with timing classes (TECHNICAL INFERENCE until E-16 measures; budget basis in 12_).

## 1. Batch sequence (one process, one pass)

```
startup (once):
  M1  load tests.json {tests, skipped}            [~10-30 ms]
  M1  enumerate /data/commits/*.patch             [~1 ms]
  M1  load + integrity-check A1..A8               [<= 1.5 s target]
      integrity FAIL -> DEFENSIVE MODE (full-suite plans for all commits) [AD-12]
  build runtime indexes from artifacts            [~100-300 ms]

per commit (in /data/commits order — sorted for determinism):
  M10 open guard
  M2  parse patch -> ChangeSet                    [~1-3 ms]
  M3  classify files; checksum diff (A6); ast.parse changed .py;
      structural delta; flags{structural, risky}  [~2-8 ms]
  M5  evidence accumulation via M4 queries        [~1-10 ms]
  M6  tier union + dedupe -> S                    [<1 ms]
  M7  R-rules; trigger expansion; gate -> plan    [<1 ms]
  M8  exact W=1..8 scheduling                     [~1-3 ms]
  M9  serialize line -> buffer                    [<1 ms]
  M10 close guard (exception -> full-suite plan for this commit)
finalize:
  M9  single buffered stdout write, newline-terminated, UTF-8   [~10 ms]
```

Aggregate estimate: ≤ 2–4 CPU s for a ~60-commit batch — inside the 10 s target with ≥ 2× margin.
E-16 measures the real number; E-19 verifies wall-clock (≤ 3.6 min practice with margin).

## 2. Per-module runtime behaviour (contract cross-ref: 07_)

| Module | Dominant cost | Optimizations (AD-refs) |
| --- | --- | --- |
| M1 | artifact load | columnar format, mmap-friendly, one-pass (AD-05) |
| M2 | diff tokenization | single tokenizer pass, no regex backtracking (AD-06) |
| M3 | ast.parse of changed files only | checksum prefilter (A6) — unchanged files never parsed |
| M4 | BFS over reverse indexes | int arrays + bitsets (AD-07); no object graph |
| M5 | set unions | bitset OR (AD-07) |
| M6 | tier classification | precomputed tier masks |
| M7 | rule table lookups | R-rules as ordered decision list |
| M8 | 8× LPT | integer ops only (AD-08) |
| M9 | string building | single buffer, `separators=(",",":")` |
| M10 | try/except overhead | negligible; per-commit scope |

## 3. Determinism architecture (middle-of-3 requires byte-identical valid runs)

1. Sorted iteration everywhere (commits by id, tests by number, durations desc with number tie-break).
2. No wall-clock, no randomness, no dict-order dependence (13_ §4 checklist).
3. Integer arithmetic in ms (official rule — "no rounding error can separate two teams").
4. Stable tie-breaks in M8 (fewer workers; lowest index).
5. Fail-safe paths are themselves deterministic (full-suite plan = LPT over the whole suite).
6. Startup does not depend on /data read order beyond documented sorts.

## 4. Multiprocessing strategy (protocol §8)

NONE. One process, zero subprocesses. Rationale: (a) CPU is charged for every process — parallelism
buys wall-clock only, and the wall budget (3–4.5 min) is not binding at ≤ 4 CPU s; (b) the 256-process
ceiling and `nobody` permissions add failure modes for zero score benefit; (c) determinism is trivially
guaranteed single-threaded. This is a DECISION, revisited only if E-19 shows wall-clock pressure —
which E-16/E-19 arithmetic makes unlikely.

## 5. Interaction with the scoring function (protocol §7 preview; detail in 12_)

Selection layers (M5–M7) trade selected-test seconds against miss risk; M8 minimizes
`makespan + 2 s × W` exactly per commit; M10 keeps CPU inside the cap so the savings survive to the
total. The cross-module trade-off matrix is in 12_ §5.
