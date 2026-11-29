# INTEL-001 — Three-track comparison

**Class:** VERIFIED FACT (rules, limits, tie rules) + EXPERIMENTALLY VALIDATED (the Track A and Track B measurements)
**Seats:** AGENT_01 (author) · supporting: AGENT_03 (Track B PoW), AGENT_06 (Track C PoW)
**Sources:** SRC-002, SRC-003, SRC-004, SRC-006, SRC-008, SRC-014

## The three problems in one line each

| | Problem | Metric | Runtime | Correctness |
|---|---|---|---|---|
| **A** | For each patch to sqlglot @ `eb11aec`, choose the tests to run | simulated CI seconds, **+300 s per missed commit** | 2 CPU / 4 GB / 3 min / no network | a *miss* is per commit — binary and tunable |
| **B** | 60 M messy clickstream events → exactly two daily Parquet tables | container wall-clock, lower is better | 8 vCPU / 24 GB / 3 min / no network | **exact** — a wrong table scores zero |
| **C** | An autonomous mech in a 16-mech battle royale | mean of (16 − place) | 1 CPU / 512 MB / **50 ms per observation** | none — a worse mean |

## The decisive asymmetry: how the risk is shaped

| | Track A | Track B | Track C |
|---|---|---|---|
| Failure mode | one missed commit → **+300 s** on a ~200 s score | one wrong row → **no score** | no cliff |
| **Is the risk tunable?** | **Yes** — spend extra test seconds to buy down uncertainty | **No** — right or wrong | n/a |
| Can we measure it locally, exactly? | **Yes** — official scorer, 30 labelled commits, and we reproduced their test collection byte-for-byte | Partly — 36 fixtures + one 1 M answer; other seeds only against our own reference | **No** — the practice metric is ≈ your kill count |
| Where our seven modes land | **Mode 6 (graph) *is* the product** | Mode 6 contributes one component | Mode 5 is blocked by a metric mismatch |

## Track A — the numbers that decide it

- 1620 numbered tests in 58 files; **103.047 s** of recorded test time; the
  slowest single test is **28.817 s**.
- **The practice set is 40 commits, not the 30 in the starter kit.**
  1614.1 ÷ 40.349 = **40.003** (INTEL-002). The final has ≈60.
- **The oracle floor is 94.351 s** on 30 commits (≈125.8 s scaled to 40),
  against a current leader of **149.7 s**. The winner is **16–19 % above a
  perfect oracle** — the whole contest lives in that gap.
- 12 of the 30 sample commits break nothing (the right answer is `"workers":[]`,
  cost 0); 18 break something.

## Track B — the numbers that decide it

- **The correctness cliff is solvable, and we solved it**: 36/36 fixtures,
  dev answer byte-exact, 8/8 unseen seeds agreeing with a reference
  implementation, 28/28 hand-computed probes (INTEL-004).
- **The runtime is not ours to win with an off-the-shelf engine.** 20 M events
  is 1.85 GB of CSV; the board's 0.63 s means **2.9 GB/s end-to-end**, and
  DuckDB's CSV reader *alone* needs 2.5 s on that file. **The leaders are
  running native Rust or C++.**
- 0.4 % of people share a "kiosk" ID, so at 60 M ≈8 000 people merge into
  3–6 giant persons of ~1 600 IDs each — the structural fact the identity
  resolution must handle.

## Track C — the numbers that decide it

- **The practice metric is approximately your kill count**: `16 − place` is the
  number of mechs that died before you, and the house squad never kills
  itself, so only your kills are dead before you. In the final free-for-all
  it becomes *your kills + third-party kills*.
- **Measured in a simulator we wrote** (500 lines, 10.1 matches/min): in a
  16-way FFA, **9.44 of 9.77 points — 97 % — are third-party kills** our bot
  does not control (INTEL-005).
- The board's entire spread is **1.29 points** across 168 teams, against a
  48-match standard error of ≈0.58 points. **Most of the published ranking is
  noise.**

## Verdict

**A is primary, B is the backup, C is not selected.** The reason is not that B
and C are harder — it is that A is the only track where the *feedback loop
is exact and instant*, the *risk is tunable*, and our modes land **on the
product** rather than on the process around it. On B, the remaining gap is an
order-of-magnitude rewrite in Rust with zero tolerance for error; on C, the
deciding quantity is mostly outside our control.
