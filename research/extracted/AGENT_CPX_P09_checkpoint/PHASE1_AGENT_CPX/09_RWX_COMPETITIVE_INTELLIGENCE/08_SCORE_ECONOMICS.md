# 08 — Score economics

Rules are from the official SCORING.md (S-003) and the [track page](https://www.joinbuilders.org/buildathon/tracks/blast-radius). Per-commit cost = busiest worker's recorded seconds + 2 s × workers used + 300 s if any failing test is left out. The board adds the container's CPU seconds and takes the median of 3 runs. P02 tools reproduce every formula (`08_RWX_OFFICIAL_INTELLIGENCE/tools/`).

## 1. Unit prices (VERIFIED arithmetic)

| Event | Cost |
| --- | --- |
| One miss | +300 s |
| One extra worker | +2 s |
| One extra second on the busiest worker | +1 s |
| One CPU second of selector work | +1 s |
| Run-all floor (4 workers, longest test 28.817 s) | 36.817 s per commit |
| Starter (all tests, 3 workers) | 40.349 s per commit |
| Sample oracle | 3.145 s per commit (94.351 / 30) |

## 2. Break-even trade-offs

- A miss costs as much as **150 extra workers** or 300 s of extra selected runtime on the busiest worker.
- Including one heavy `test_execute_tpcds` (≈21.5 s) "just in case" pays off whenever P(it is needed) > 21.5 / 300 ≈ **7.2 %**.
- The general rule: include a test of marginal busiest-worker cost Δ when P(fail) > Δ / 300. If the test fits in free capacity on a non-busiest worker, Δ = 0 and inclusion is free (D-10).
- Run-all on an unknown change costs ≈ 36.8 s versus an expected 300·p for empty. Run-all wins when p > 12.3 %.

## 3. Practice leader in per-commit terms (ESTIMATE, ÷40)

| Team | Score | Per commit | Over sample oracle per commit |
| --- | --- | --- | --- |
| #1 67 | 131.5 | 3.29 | +0.14 |
| #2 1212 | 136.1 | 3.40 | +0.26 |
| #10 Steve WK | 158.0 | 3.95 | +0.80 |
| #50 | 185.6 | 4.64 | +1.50 |
| median | 224.4 | 5.61 | +2.47 |

These rows compare against the **sample** oracle. The practice oracle is unknown (04 §2).

## 4. Final-round projection (ESTIMATE; final ≈ 60 commits, "about 1.5×")

| Profile | Practice | Final, no miss (×1.5) | Final, one miss |
| --- | --- | --- | --- |
| Leader-like precision | 131.5 | ≈ 197 | ≈ 497 |
| Top-10-like | 158.0 | ≈ 237 | ≈ 537 |
| Top-50-like | 185.6 | ≈ 278 | ≈ 578 |

This assumes the per-commit cost is unchanged. "Kinds of change not in practice" make that unlikely. The final oracle (≈189 s from P02, ESTIMATE) could be higher or lower.

**Key economic fact:** at final scale, a top-50-like selector with zero misses beats a leader-like selector with one miss by ≈ 219 s. Robustness beats precision by an order of magnitude.

## 5. Tie band economics (VERIFIED rule, ESTIMATE magnitudes)

- In the final, scores within **1 s** of the best are equal and rank by submission time, earliest first. The remaining entries are ranked the same way, starting from the best of them.
- At ≈ 197 s, 1 s = 0.5 % of the total, or half a worker over the batch, or ≈ 0.017 s per commit.
- Practical meaning: once two teams are within ~1 s, submission time decides. Shaving the last second is worth less than submitting the final pick early (D-12).
- The 5-run idle-machine rescoring of the top ≥ 5 (P02) reduces CPU noise but not tie-band effects.

## 6. CPU as a budget

CPU seconds are added 1:1. A 0.4 s selector (reported by several public entries) is negligible. A dynamic-verification selector that spends 20–40 s of CPU must save more than that in selected test seconds or misses. On the 2-CPU limit, wall time and CPU interact (P02 07). Spending CPU is rational only for the commits where static maps are unsure (HYPOTHESIS to test in Phase 2, see 10 O-3).

## 7. Why more workers do not automatically help (VERIFIED arithmetic)

Per-commit cost with m workers is \( \max_j L_j + 2m \). Adding a worker lowers the busiest load only if the load can actually be split. Two limits:
1. **Indivisible tests.** A test runs whole on one worker. If the selected set contains `test_execute_tpcds` (≈21.5 s), the busiest load is at least 21.5 s whatever m is. Every worker beyond the point where the longest test sets the maximum adds +2 s for nothing.
2. **The +2 s per worker is linear.** For a total selected time T, a perfect split gives \( T/m + 2m \), minimised at \( m^\* = \sqrt{T/2} \). For T = 10 s that is m ≈ 2. For T = 50 s m ≈ 5. Eight workers are optimal only when T ≳ 128 s and nothing dominates. Run-all (T ≈ 1104 s on the sample catalogue) is limited by the 28.817 s test, so 4 workers give the 36.817 s floor (P02, matched independently in [JuanQuenga's README](https://github.com/JuanQuenga/buildathon-blast-radius) and [tfeng12753's README](https://github.com/tfeng12753/shrapnel), PUBLICLY DOCUMENTED).
3. For a commit that needs nothing, the right answer is `[]` (0 workers, 0 s). One worker running a 0-ms test still costs 2 s.

## 8. Why "select fewer tests" can be disastrous

A missed failing test adds 300 s to that commit. On the sample, a failing commit's oracle cost ranges from ≈ 4 s to ≈ 27 s (busiest load 2.0–25.5 s plus workers; `oracle_output.txt`). Dropping a needed test to save Δ seconds is worth it only if P(needed) < Δ/300. For a 1 s test, that means P(needed) < 0.33 %, a precision no static map has shown on unseen kinds (06 §4: public entries clean on the sample later missed on practice). The 146 teams under 300 s all had zero practice misses (deduction, 06 §4). That shows the board is selected on zero misses first.

## 9. Ranking, ties and final procedure — checklist (P03 §11)

| Item | Rule | Class / source |
| --- | --- | --- |
| Equal practice scores | the earlier submission ranks first | VERIFIED (track-page tie rule, embedded JSON 10:20:27) |
| Submission timestamp priority | earliest first inside a tie | VERIFIED |
| Final 1-second grouping | a score at most 1 s behind the best counts as equal to it | VERIFIED |
| Ordering within tie groups | by submission time, earliest first; "the rest are ranked the same way, starting from the best of them" | VERIFIED |
| Top-five additional evaluation | at least the top 5 rescored: 5 runs instead of 3, one at a time on one idle machine | VERIFIED (P02 8.1, S-002) |
| Final score replacement | the middle of the 5 runs replaces the first score | VERIFIED |
| Selected-commit requirement | the final scores the commit you pick; otherwise your best practice commit | VERIFIED (homepage + track page) |
| Repository persistence | the repo must stay public with every submitted commit; an entry that cannot be fetched or restored scores nothing | VERIFIED (P02 8.1) |
| Final rebuild | images rebuilt from nothing after the cutoff | VERIFIED (P02 8.1) |
| Which timestamp counts ("when each was submitted") | submission vs scoring time is not specified | UNKNOWN |

**Score advantage vs tie advantage.** A score advantage is a lower total. A tie advantage is an earlier submission inside the 1 s band. They are different. Early submission helps **only** when the final totals are within 1 s. It never helps a team that is more than 1 s behind. A later, more than 1 s better entry still wins. So the policy is to freeze a strong candidate early and replace it only with a commit that is expected to be more than 1 s better and at least as safe (D-12, D-16).

The practice board also shows the "best score stays" rule. Previous best scores are preserved, not replaced by worse later runs (VERIFIED, homepage). The platform shows **no per-team score history**, only the current best and, for the top 50, its time (VERIFIED by inspection of SN-3/SN-4).
