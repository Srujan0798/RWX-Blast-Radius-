# 10 — Strategic opportunities (ranked)

Ranking is by (expected final-score impact × confidence) ÷ complexity, judged by me. The ranking is an opinion (INFERRED); each line names its evidence. No experiment below has been run in P03. All are Phase 2 proposals. Nothing here builds the product.

| Rank | ID | Opportunity |
| --- | --- | --- |
| 1 | O-1 | Zero-miss robustness on unseen change kinds (held-out mutation corpus as the main metric) |
| 2 | O-2 | Free-capacity insurance: fill non-busiest workers with likely-but-uncertain tests |
| 3 | O-3 | Targeted score-time dynamic verification only where the static map is unsure |
| 4 | O-4 | Read-site (symbol/attribute) maps for class-body and module-constant edits |
| 5 | O-5 | Early final pick to own the tie band |
| 6 | O-6 | Practice-submission plan as a measurement instrument, not a tuning loop |
| 7 | O-7 | Exact packing over all worker counts |
| 8 | O-8 | Heavy-test specialisation (`test_execute_tpcds`, `test_max_nodes`) |

---

### O-1 Zero-miss robustness on unseen change kinds
- **Principle:** the final contains change kinds not in practice. One miss (300 s) outweighs the whole top-10 practice spread (26.5 s).
- **Scoring mechanism:** removes +300 s events. At final scale, zero misses beats leader-like precision with one miss by ≈ 219 s (08 §4).
- **Potential:** largest of all opportunities. It decides whether a team is in contention at all.
- **Complexity:** medium (corpus generator + labeller via real tests; no shipped tables, D-08).
- **Evidence:** official "kinds of change not in practice" (VERIFIED); public sample→board failures (06 §4, PUBLICLY DOCUMENTED); rule of three (ARITHMETIC).
- **Unknowns:** the final kind mix; the labelling timeout (U-02).
- **Risk:** the corpus is not representative; over-conservatism costs seconds.
- **Phase 2 experiment E-P3-1:** generate ≥ 200 mutants across ≥ 12 change kinds, including the ones that are rare in the sample (rename, delete, test/conftest edits, multi-file, enum members, class constants). Label them by running the real suite at the pinned commit. Report misses and seconds per kind for each selector variant. Pass criterion: 0 misses on held-out kinds.

### O-2 Free-capacity insurance
- **Principle:** only the busiest worker is charged. Tests that fit in the idle capacity of the other workers cost 0 s.
- **Scoring mechanism:** lowers P(miss) at zero simulated cost.
- **Potential:** high per unit of effort. Converts uncertain inclusions into free ones.
- **Complexity:** low (packer post-pass; D-10).
- **Evidence:** SCORING.md formula (VERIFIED); `tools/sensitivity.py` (P02, reproducible); Hermes-25 describes the same idea (PUBLICLY DOCUMENTED).
- **Unknowns:** how often the uncertain tests are short enough to fit.
- **Risk:** none on score if the busiest load is kept unchanged. Stdout size and CPU are negligible.
- **Phase 2 experiment E-P3-2:** on the sample and the corpus, measure the extra tests packed for free and the misses avoided versus the plain packer.

### O-3 Targeted dynamic verification
- **Principle:** running tests while deciding is allowed, paid in CPU seconds. Run cheap probes only when the static evidence is weak, to remove heavy tests or confirm risky ones.
- **Scoring mechanism:** can remove a 21.5 s heavy test at a CPU cost of a few seconds, or catch a would-be miss.
- **Potential:** medium-high on hard commits. Unclear on average.
- **Complexity:** high (sandboxing, time budgets, 2-CPU limit, determinism).
- **Evidence:** official allowance (VERIFIED wording, S-004); Hermes-25 design (PUBLICLY DOCUMENTED; claims 106 s local).
- **Unknowns:** CPU and wall headroom on the scorer; timing variance across the 3 runs.
- **Risk:** conflicts with D-13 (no clock budgets). Nondeterminism moves the median. Timeouts.
- **Phase 2 experiment E-P3-3:** CPU-capped (≤ 10 s per batch) probe policy on corpus commits flagged "unsure". Measure net seconds and determinism over 5 runs under `--cpus 2`.

### O-4 Read-site maps
- **Principle:** a class-body or module-constant edit affects only code that reads that name. Coverage of the class body attributes it to every importer.
- **Scoring mechanism:** shrinks over-selection on hub files without adding misses.
- **Potential:** medium (public claim: 12.7 → 2.9 s on one commit).
- **Complexity:** medium (AST + build-time attribute-read tracing).
- **Evidence:** yuji128 and sophiayuanproj READMEs (PUBLICLY DOCUMENTED); P02 R-14 blind spots.
- **Unknowns:** dynamic `getattr` and dialect registry reads.
- **Risk:** a missed reader means a miss → requires O-1 validation.
- **Phase 2 experiment E-P3-4:** compare coverage-only vs coverage ∩ read-sites on class-attribute mutants. Count misses and seconds.

### O-5 Early final pick
- **Principle:** within 1 s the earliest submission wins.
- **Scoring mechanism:** tie-breaking, not score.
- **Potential:** decisive only in a near-tie. Free.
- **Complexity:** trivial (process).
- **Evidence:** official tie rule (VERIFIED). Chat shows others plan to submit at the deadline (PUBLICLY DOCUMENTED).
- **Unknowns:** whether "submission time" means the time of submission or of scoring (P02 U-list).
- **Risk:** submitting early forgoes later improvements. Mitigate with a frozen candidate by Sun ≈ 10:00 UTC (proposal; the orchestrator decides).
- **Phase 2 experiment:** none needed. It is a scheduling decision (D-12).

### O-6 Practice plan as measurement
- **Principle:** ≤ 29 more practice submissions. Each returns (seconds, CPU, misses). Use them to test hypotheses about generalisation, not to hill-climb the practice score.
- **Scoring mechanism:** indirect (better final choice).
- **Potential:** medium. **Complexity:** low.
- **Evidence:** 05 §5; F-3 (09).
- **Unknowns:** practice set size (≈40 ESTIMATE).
- **Risk:** temptation to overfit. Rejected runs waste the hour.
- **Phase 2 experiment:** pre-register each practice submission with the hypothesis and the expected (seconds, misses) before sending it.

### O-7 Exact packing
- **Principle:** LPT is within 4/3 of the optimum (Graham, S-022). The sets are small, so exact or near-exact packing is cheap.
- **Scoring mechanism:** a few seconds per batch. **Potential:** low-medium. **Complexity:** low.
- **Evidence:** S-022; 96 % of public entries already do something here (07). It is table stakes.
- **Unknowns:** none material. **Risk:** CPU time if done naively.
- **Phase 2 experiment E-P3-7:** LPT vs exhaustive/ILP on sample and corpus sets. Report the seconds saved and the CPU used.

### O-8 Heavy-test specialisation
- **Principle:** a few tests dominate (`test_execute_tpcds` ≈ 21.5 s, `test_max_nodes` 28.8 s). Deciding them precisely is worth more than everything else.
- **Scoring mechanism:** −20–30 s per commit when correctly excluded.
- **Potential:** medium. **Complexity:** medium.
- **Evidence:** P02 oracle breakdown (sample commits 2jrq/3utz need tpcds); public READMEs (yuji128, orbitautomation, AbhirajTiwari12) name the same tests (PUBLICLY DOCUMENTED).
- **Unknowns:** how often the final needs them.
- **Risk:** each heavy exclusion is a potential miss. Inclusion pays off when P > 7.2 % (08 §2).
- **Phase 2 experiment E-P3-8:** dedicated mutants touching the TPC executor/optimizer paths. Measure the precision of the heavy-test decision.

## Target scenarios (from 04 §3)

| Scenario | Target | Class |
| --- | --- | --- |
| Baseline-beating | < 1614.1 s practice | VERIFIED achievable |
| Competitive | ≤ 185.6 s practice (top 50) | VERIFIED achievable by others |
| Leader-matching | ≤ 131.5 s practice | VERIFIED achieved by one team; HYPOTHESIS for us |
| First-place-challenging | 0 final misses + near-leader precision + early pick | HYPOTHESIS |
| Exceptional | within ~1 s of the final oracle | HYPOTHESIS, likely infeasible |
