# RWX Blast Radius — Unresolved Research Questions

**Protocol:** P05
**Date:** 2026-11-21

---

## 1. Questions That Must Be Answered in Phase 2

These questions are blocking or high-impact for the winning submission. Each has an assigned experiment from the Phase 2 Experiment Queue.

---

### Q1: Can the Full sqlglot Test Suite Be Executed with Coverage Recording Within the 10-Minute Build Limit?

**Impact:** CRITICAL — Without coverage data, we lose our most precise analysis layer. This could drop us from first-place contention to competitive tier.
**Assigned Experiment:** E1 (Build-Time Coverage Recording Feasibility)
**Current Knowledge:** pytest-xdist with 4 workers should significantly speed up test execution. Coverage recording adds 20–50% overhead. sqlglot's test suite is large (many dialect tests) but may complete within 10 minutes with parallelization.
**Resolution Path:**
1. Run `pytest --cov=sqlglot --cov-context=test -n 4` locally
2. Measure total execution time
3. If > 10 minutes: try function-level coverage, selective test modules, or pre-build locally
**Confidence in Resolution:** HIGH — Even if full coverage fails, function-level coverage or import+name-only fallback still achieves competitive performance.

---

### Q2: What Is the Actual Test Duration Distribution for sqlglot?

**Impact:** HIGH — Determines optimal worker scheduling strategy. If most tests are < 100ms, 1 worker is almost always optimal. If some tests are > 1000ms, parallelism may help with fewer selected tests.
**Assigned Experiment:** E7 (Dynamic Worker Selection vs Fixed Strategy)
**Current Knowledge:** Python tests typically range from 50–500ms. sqlglot's dialect tests may be longer (parsing complex SQL). The tests.json file in the starter kit will provide exact durations.
**Resolution Path:**
1. Download starter kit
2. Inspect tests.json for duration distribution
3. Compute break-even thresholds for worker count selection
**Confidence in Resolution:** HIGH — tests.json provides exact data; no estimation needed.

---

### Q3: How Much Does NameRTS-Style Pruning Degrade Without Multi-Revision Execution Traces?

**Impact:** HIGH — NameRTS achieves 99.6% safety with critical-function pruning that requires prior test execution traces. RWX has only the pinned commit. We can record baseline traces, but these may not cover all paths that unseen commits will exercise.
**Assigned Experiment:** E6 (NameRTS Pruning Effectiveness)
**Current Knowledge:** NameRTS RQ3 ablation shows that disabling critical-function pruning reduces effectiveness (more tests selected) but does not catastrophically degrade safety. The paper does not quantify exact recall degradation.
**Resolution Path:**
1. Build NameRTS-style bipartite graph for sqlglot
2. Run selection with and without pruning on sample commits
3. Measure recall and selected test count difference
**Confidence in Resolution:** MEDIUM — Baseline traces should provide significant pruning value, but exact degradation is unknown until measured.

---

### Q4: What Is the Per-Layer and Union Recall on the 30 Sample Commits?

**Impact:** CRITICAL — Determines whether the multi-layer fusion architecture is sufficient for first place. If union recall < 85%, we need additional layers or a fundamentally different approach.
**Assigned Experiment:** E4 (Multi-Layer Fusion Recall Measurement)
**Current Knowledge:**
- Import graph alone: estimated 60–75% recall (based on TSE 2021 and NameRTS comparisons)
- Coverage map alone: estimated 70–85% recall (most precise for executed code)
- NameRTS alone: 99.6% on benchmark (but RWX adaptation may be lower)
- Union: estimated 85–95% recall
**Resolution Path:**
1. Build all map layers
2. Run per-layer and union selection on all 30 sample commits
3. Compare to sample answers
**Confidence in Resolution:** HIGH — The experiment directly measures what we need to know.

---

### Q5: What Are the Optimal Risk Stratification Thresholds for Zero Misses?

**Impact:** HIGH — Thresholds that are too aggressive cause misses (catastrophic). Thresholds that are too conservative cause excessive over-selection (score inflation). The optimal balance must be found empirically.
**Assigned Experiment:** E5 (Risk Stratification Threshold Calibration)
**Current Knowledge:**
- LOW risk: 1 file, < 20 lines, non-core module → no fallback
- MEDIUM risk: 2–3 files, 20–100 lines, or core module → add all tests in changed modules
- HIGH risk: 4+ files, 100+ lines, or infrastructure → add top 20% tests by duration
- CRITICAL: conftest.py, fixtures, core parser → add ALL tests
**Resolution Path:**
1. Start with conservative thresholds (always fallback for any non-trivial change)
2. Iteratively relax thresholds, measuring miss count
3. Find most aggressive thresholds with zero misses
**Confidence in Resolution:** HIGH — Sample set provides ground truth for calibration.

---

### Q6: Does Function-Level Coverage Achieve Recall Within 5% of Line-Level Coverage for sqlglot?

**Impact:** MEDIUM-HIGH — If function-level is within 5% of line-level, we save ~10x map size and build time. If the gap is larger, we need line-level for competitive performance.
**Assigned Experiment:** E8 (Line-Level vs Function-Level Coverage)
**Current Knowledge:**
- Line-level: most precise but largest map (~2–10 MB)
- Function-level: more compact (~200–800 KB) but may miss line-specific dependencies
- For Python, function-level may be sufficient because most test-relevant changes affect entire functions
**Resolution Path:**
1. Build both line-level and function-level coverage maps
2. Compare recall on all 30 sample commits
3. Measure map size and build time difference
**Confidence in Resolution:** HIGH — Direct comparison experiment.

---

### Q7: What Is the Marginal Contribution of the Call Graph Layer?

**Impact:** MEDIUM — If call graph adds < 3% additional recall, it can be omitted to reduce build complexity. If it adds > 5%, it's worth including.
**Assigned Experiment:** E9 (Call Graph Marginal Contribution)
**Current Knowledge:**
- PyCG detects only 49% of call edges for Python
- NameRTS was designed to AVOID call-graph-based selection
- Import + coverage + name-based may already catch most call-graph-detectable dependencies
**Resolution Path:**
1. Build call graph for sqlglot
2. Measure how many tests are selected by call graph but NOT by import+coverage+name_rts union
3. Compare to actual failing tests
**Confidence in Resolution:** HIGH — Direct measurement of marginal value.

---

### Q8: How Does the Current Best Score (136.1s) Break Down Per Commit?

**Impact:** HIGH — Understanding the per-commit score distribution of the current leader reveals where we can gain the most. If they achieve near-optimal on most commits, we need to find edge cases where they miss opportunities.
**Assigned Experiment:** None (requires leaderboard data not publicly available)
**Current Knowledge:**
- Best score: 136.1s for 30 commits = ~4.5s average per commit
- Theoretical lower bound: 110–115s = ~3.7s average per commit
- Gap to first place: ~25s across 30 commits = ~0.8s per commit average
**Resolution Path:**
1. Monitor leaderboard for score updates
2. After our first submission, compare per-commit breakdown (if available in logs)
3. Identify commits where our selector over-selects significantly
**Confidence in Resolution:** MEDIUM — Limited by data availability; can infer from our own experiments.

---

### Q9: What Is the Exact sqlglot Module Structure and Test Organization?

**Impact:** MEDIUM — Understanding which modules are core (parser, expressions, optimizer) vs peripheral (dialects, helpers) affects risk stratification and fallback decisions.
**Assigned Experiment:** E2 (Import Graph Recall Measurement — includes module structure analysis)
**Current Knowledge:**
- sqlglot is a SQL parser/transpiler with dialect support
- Likely structure: parser.py, expressions.py, optimizer/, dialects/, helper modules
- Core modules (parser, expressions, optimizer) are widely imported and affect many tests
**Resolution Path:**
1. Clone sqlglot at pinned commit
2. Analyze module import structure
3. Identify core vs peripheral modules
4. Map test files to modules they test
**Confidence in Resolution:** HIGH — Direct inspection of codebase.

---

### Q10: Are There Any Hidden Scoring Rules or Edge Cases Not Documented in the Official Specification?

**Impact:** MEDIUM-HIGH — Undocumented behavior could invalidate submissions or create optimization opportunities.
**Assigned Experiment:** E10 (Synthetic Patch Safety Testing) + E11 (Output Validation Stress Test)
**Current Knowledge:**
- 8 validation rules are explicitly documented
- Scoring formula is explicit
- 3 runs must all be valid
- No documented edge cases around Unicode, empty workers, or test number ordering
**Resolution Path:**
1. Test edge cases exhaustively (empty patches, all tests, no tests, Unicode, large outputs)
2. Monitor submission feedback for any validation failures
3. If validation failures occur, analyze the specific rule violated
**Confidence in Resolution:** MEDIUM — Some edge cases may only be discovered through submission feedback.

---

## 2. Questions That Would Be Nice to Answer (If Time Permits)

### Q11: Can We Use the NameRTS Public Dataset for Additional Validation?
**Impact:** LOW — The NameRTS dataset includes 500 commits from 10 Python projects. While not sqlglot-specific, it could provide additional confidence in our approach's generalizability.
**Assigned Experiment:** None (optional)
**Resolution Path:** Download NameRTS dataset, analyze failure patterns in Python projects similar to sqlglot.

### Q12: What Is the Optimal Map Compression Strategy?
**Impact:** LOW — gzip compression can reduce map size by 50–80%, but decompression adds runtime CPU cost. For maps < 10 MB, compression may not be necessary.
**Assigned Experiment:** None (optional)
**Resolution Path:** Compare gzipped vs uncompressed map loading times and sizes.

### Q13: Can We Predict Test Duration from Static Code Features?
**Impact:** LOW — Better duration prediction could improve worker scheduling, but the greedy LPT algorithm is already near-optimal for small test sets.
**Assigned Experiment:** None (optional)
**Resolution Path:** Correlate test code features (number of assertions, imports, lines) with actual durations.

---

## 3. Question Resolution Status

| Question | Impact | Experiment | Phase 2 Hour | Status |
|---|---|---|---|---|
| Q1 | CRITICAL | E1 | Hour 0–2 | BLOCKING |
| Q2 | HIGH | E7 | Hour 14–15 | BLOCKING for scheduling optimization |
| Q3 | HIGH | E6 | Hour 10–14 | BLOCKING for NameRTS layer decision |
| Q4 | CRITICAL | E4 | Hour 4–7 | BLOCKING for architecture validation |
| Q5 | HIGH | E5 | Hour 7–10 | BLOCKING for risk calibration |
| Q6 | MEDIUM-HIGH | E8 | Hour 15–17 | Important for build optimization |
| Q7 | MEDIUM | E9 | Hour 17–19 | Important for layer pruning |
| Q8 | HIGH | None | Ongoing | Limited by data; infer from experiments |
| Q9 | MEDIUM | E2 | Hour 2–4 | Important for risk stratification |
| Q10 | MEDIUM-HIGH | E10–E11 | Hour 19–22 | Important before submission |

**All blocking questions (Q1, Q4, Q5) are addressed by experiments on the critical path and will be resolved within the first 10 hours of Phase 2.**
