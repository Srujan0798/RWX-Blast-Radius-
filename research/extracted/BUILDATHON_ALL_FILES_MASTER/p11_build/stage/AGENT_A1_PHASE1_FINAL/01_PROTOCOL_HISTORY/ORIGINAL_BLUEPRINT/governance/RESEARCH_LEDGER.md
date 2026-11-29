# RESEARCH_LEDGER — RWX Blast Radius Sprint

Mode 3 format per entry: Problem / Technique / Benefit / Compatibility / Implementation cost / Validation method / Impact on official metric. Status: VERIFY (claimed but not yet validated here) → CONFIRMED (validated in our environment) → APPLIED (in the shipped selector).

## R-001 — Ekstazi-style coverage-based test selection

- **Status:** VERIFY
- **Problem:** Selecting a minimal regression test subset without missing failures.
- **Technique:** Per-test file/line coverage captured once; select tests whose coverage intersects changed elements. Associated with the Ekstazi line of work (Columbia University Programming Systems Lab, Gail Kaiser's group — verify exact citation in Phase 1).
- **Benefit:** Execution-verified precision; run-time cost is set intersection; maps are built once (matches the official build/run split).
- **Compatibility:** Direct fit — the rules explicitly allow running sqlglot tests during build to make maps.
- **Implementation cost:** Low-medium: tracer run at build + compact map encoding + diff-to-lines extraction.
- **Validation method:** E2 (build/size budget) + E3 (0 misses, ≤250 s on 30 ground-truthed commits).
- **Metric impact:** Directly reduces billed test seconds (the dominant score term) while keeping misses near zero.

## R-002 — STARTS-style hybrid static + dynamic selection

- **Status:** VERIFY
- **Problem:** Coverage-only selection misses import-time/global-state regressions.
- **Technique:** Combine static dependency analysis with dynamic coverage (STARTS line of work, UIUC / Darko Marinov's group — verify exact citation in Phase 1). Our T1 (coverage) + T2 (static closure) mirrors this.
- **Benefit:** Catches failures whose cause does not overlap changed lines at file level.
- **Compatibility:** Static side needs an import/symbol graph of sqlglot — buildable in the 10-minute build.
- **Implementation cost:** Medium: AST/import parsing + test-to-symbol mapping.
- **Validation method:** E4 synthetic commits that specifically attack import-time effects.
- **Metric impact:** Reduces 300-second miss penalties at the cost of a few extra test seconds (rational trade per blueprint Section 4).

## R-003 — Test prioritization under a budget

- **Status:** VERIFY
- **Problem:** When the wall budget binds, which tests to drop last?
- **Technique:** Rank selected tests by relevance score (coverage overlap density, tier origin, historical latency); trim from the bottom under the per-commit budget; LPT-balance across k* workers.
- **Benefit:** Converts the 3-minute batch limit from a hazard into a controlled knob.
- **Compatibility:** Pure run-time logic; no rule friction.
- **Implementation cost:** Low.
- **Validation method:** E5 wall-clock run + sensitivity sweep in Phase 4.
- **Metric impact:** Guarantees the batch completes (a timeout rejects the submission) while maximizing savings.

## R-004 — Mutation testing to synthesize "unseen" commits

- **Status:** VERIFY
- **Problem:** The final set includes change types not in practice; 30 practice commits are too few to tune safely.
- **Technique:** Generate synthetic commits with Python mutation tooling (e.g., mutmut / cosmic-ray — pick in P3) plus handcrafted structural edits (conftest, fixtures, docstrings, comment-only, import deletion); compute ground truth by running the full suite per mutant.
- **Benefit:** A legal, offline proxy for the unseen final set; doubles as the regression suite for tuning.
- **Compatibility:** Dev-time only; never ships in the submission (Mode 7 separation).
- **Implementation cost:** Medium: generation + ground-truth runs are compute-heavy; budget 2-3 h of Pod C time.
- **Validation method:** E4 acceptance: miss rate ≤5% at budget over ≥50 synthetic commits.
- **Metric impact:** The only reliable evidence that the selector generalizes before the final rescore.

## R-005 — sqlglot codebase structure

- **Status:** VERIFY
- **Problem:** Map quality depends on knowing the pinned sqlglot layout.
- **Technique:** Profile the repo: modules, dialects, parser/optimizer/token layers, test tree (dialect tests, identity tests, fixtures), parametrization style. sqlglot is a pure-Python SQL parser/transpiler (tobymao/sqlglot) — verify the pinned fork/commit from the starter kit in P0.
- **Benefit:** Feeds T2 graph construction and T3 safety-rule triggers (which files are load-bearing).
- **Compatibility:** Trivial — source ships with the track.
- **Implementation cost:** Low (comprehension task, "Understand Anything" skill).
- **Validation method:** Architecture note reviewed by TDM before T-2.2 starts.
- **Metric impact:** Indirect but broad: better maps → fewer misses and smaller selections.

## Council memos (Mode 1)

- Memo #1 (Gate G2, T0+22h): architecture robustness review — PENDING
- Memo #2 (Gate G3, T0+28h): freeze review + compliance audit response — PENDING

## Parked research leads (deliberately not pursued)

- Learned/ML selectors (30 labeled commits is insufficient signal; anti-memorization boundary risk) — rejected at D-0002.
- Decision-time test execution (legal but billed as CPU seconds) — disabled by design.
