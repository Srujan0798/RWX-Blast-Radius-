# Council Disagreement Register

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — COUNCIL CHALLENGE RECORD

---

## 1. Purpose

The Council of Kangs (7 agents) must challenge each other's conclusions. This register records significant disagreements, the evidence for each position, and the resolution. Artificial consensus is not permitted. Unresolved disagreements remain documented.

---

## 2. Disagreement D1: NameRTS Value vs Risk

### Claim (P07 Agent): NameRTS is a core layer providing 10-20% precision improvement with 99.6% safety.
**Evidence:**
- Wang et al. (2026): 99.6% safety on 500 Python commits
- NameRTS handles Python dynamic features that coverage and import miss
- Bipartite name graph is designed for Python's dynamic typing

### Counterclaim (P10 Red Team): NameRTS without multi-revision traces is risky and may introduce false negatives.
**Evidence:**
- Original NameRTS uses multi-revision execution traces for pruning calibration
- Competition provides only baseline commit, no revision history
- Context-aware pruning without calibration may filter true dependencies
- PyCG shows 49% call-graph incompleteness for Python, suggesting static analysis is inherently limited
- The red team estimates 15-25% chance of pruning-induced misses

### Resolution: PARTIAL AGREEMENT WITH MODIFICATION
- NameRTS principles are valuable for Python-specific dependency detection
- BUT: full propagation with context-aware pruning is too risky without calibration data
- RECOMMENDATION: Simplify NameRTS to a basic name-to-test index without propagation or pruning
- This retains the core insight (names matter in Python) while eliminating the pruning risk
- Status: RESOLVED — Architecture modified per red team recommendation

---

## 3. Disagreement D2: Call Graph Layer Value

### Claim (P07 Agent): Call graph is a supplementary layer that adds 2-5% precision at low cost.
**Evidence:**
- Call graphs capture caller-callee relationships
- Reverse reachability finds tests that call changed functions
- Build time is only 1-2 minutes, runtime query is < 20ms

### Counterclaim (P10 Red Team): Call graph adds negligible value for Python and increases complexity.
**Evidence:**
- PyCG (Salis et al. 2021): 49% call edge detection for Python
- Dynamic dispatch, decorators, callbacks are missed by static call graphs
- NameRTS already handles many of the cases call graphs would catch
- Removing call graph simplifies build pipeline and reduces code by ~150 lines
- E9 (marginal contribution experiment) may show < 2% recall improvement

### Resolution: RED TEAM WINS
- Call graph layer is DROPPED from the architecture
- Evidence strongly supports that Python static call graphs are too incomplete to be valuable
- The 1-2% potential improvement does not justify the build and maintenance cost
- Status: RESOLVED — Call graph removed

---

## 4. Disagreement D3: Dynamic Worker Scheduling Value

### Claim (P07 Agent): Dynamic LPT scheduling saves 60-100 seconds total vs fixed strategies.
**Evidence:**
- Graham's 11/9 bound proves LPT is near-optimal
- ISSTA 2024: simple heuristics outperform sophisticated methods
- Worker penalty (2000ms) is large relative to test durations
- Dynamic selection optimizes per-commit worker count

### Counterclaim (P10 Red Team): Savings are likely 10-30 seconds, not 60-100.
**Evidence:**
- For typical test sets (10-60 tests at 50-200ms), 1 worker is optimal for > 80% of commits
- The 2000ms penalty means adding workers is rarely beneficial
- Maximum savings per commit: ~3,000ms (for 100 tests at 100ms, 2 workers vs 1)
- If only 5 commits benefit significantly, total savings = 15,000ms = 15 seconds
- Implementation complexity (greedy LPT, dynamic evaluation) is non-trivial

### Resolution: PARTIAL AGREEMENT
- Dynamic scheduling is implemented but with low priority
- Fixed 1-worker is the default
- Dynamic LPT is used only if E16 proves > 20s savings on sample data
- Status: RESOLVED — Conditional implementation

---

## 5. Disagreement D4: Fallback Threshold Aggressiveness

### Claim (P07 Agent): Tiered risk classification with calibrated thresholds balances safety and precision.
**Evidence:**
- Mathematical proof: break-even probability is 0.17%
- Calibrated thresholds on sample set optimize the safety/precision tradeoff
- Cross-validation prevents overfitting

### Counterclaim (P10 Red Team): Thresholds should be significantly more aggressive.
**Evidence:**
- One miss costs 300,000,000ms = 300,000 seconds
- Over-selecting 100 tests costs at most 10,000ms = 10 seconds
- The cost ratio is 30,000:1
- Even a 1% chance of a miss justifies selecting 100 extra tests
- The 30 sample commits may not represent all change types
- Unseen evaluation commits may have patterns not captured by calibration

### Resolution: RED TEAM WINS
- Fallback thresholds are made MORE aggressive:
  - HIGH: 3+ files (was 4+) or 50+ lines (was 100+)
  - MEDIUM: 2+ files (unchanged) or 15+ lines (was 20+)
  - Core module list expanded to include helper.py, util.py, base.py
- Any change to core modules triggers at least MEDIUM fallback
- Status: RESOLVED — Thresholds relaxed (more conservative)

---

## 6. Disagreement D5: Agentic Ecosystem Necessity

### Claim (P06 Agent): 7-agent hierarchy with specialized roles, permission levels, and coordination protocols is essential for managing complexity.
**Evidence:**
- Separation of concerns prevents any single agent from being overwhelmed
- Quality gate (A2) ensures code review before submission
- Orchestrator (A6) manages task priorities and experiments
- System agent (A7) handles validation and monitoring

### Counterclaim (P10 Red Team): 7-agent hierarchy is over-engineered for a single-instance 35-hour sprint.
**Evidence:**
- Single-instance conversation cannot execute 7 agents in parallel
- Role-switching overhead reduces development velocity
- Permission model adds bureaucracy without value in a single-developer environment
- The product is a single Python file + JSON maps, not a distributed system
- 3 roles (Implementer, Validator, Submitter) are sufficient
- Time spent on agentic infrastructure is time not spent on the product

### Resolution: RED TEAM WINS
- 7-agent hierarchy is COLLAPSED to 3 core roles for Phase 2
- Dossier and decision register are retained as useful documentation
- Task DAG and decision gates are retained but simplified
- Permission model and skill activation matrix are DEPRECATED for Phase 2
- Status: RESOLVED — Agentic ecosystem simplified

---

## 7. Disagreement D6: Build-Time vs Pre-Built Maps

### Claim (P07 Agent): All map generation should happen during Docker build for reproducibility.
**Evidence:**
- Docker build is the canonical build environment
- Running tests during build ensures the maps match the container environment
- Pre-built maps may have environment-specific differences

### Counterclaim (P10 Red Team): Docker build time limit (10 minutes) makes in-build map generation risky.
**Evidence:**
- Full test suite execution + AST parsing for 4 graphs + calibration = 12-20 minutes
- Exceeding the 10-minute build limit means no submission
- Pre-built maps are derived from the same pinned commit, so they are identical
- Maps are JSON data, not code — they do not depend on the build environment
- Pre-building locally and committing is a standard, compliant practice

### Resolution: RED TEAM WINS
- Maps are PRE-BUILT locally and committed to the repository
- Docker build only copies maps and selector code
- Build time reduced from 12-20 minutes to 1-2 minutes
- Status: RESOLVED — Pre-built maps adopted

---

## 8. Disagreement D7: Coverage Granularity (Function vs Line Level)

### Claim (P07 Agent): Function-level coverage is the default. Line-level will only be used if E8 shows > 5% recall gap.
**Evidence:**
- Function-level is ~10x smaller than line-level
- Function-level is faster to build and load
- TSE 2021 Python TIA study supports function-level as effective

### Counterclaim (P10 Red Team): Function-level may miss branch-specific dependencies that matter for sqlglot.
**Evidence:**
- sqlglot has complex parser logic with many conditional branches
- A change to an error-handling branch may not be caught by function-level coverage
- The function IS in the coverage map, so tests that executed it ARE selected
- Wait: if the function is in coverage, all tests that executed it are selected, regardless of which branch was taken
- This means function-level coverage DOES catch branch changes for any function that was executed

### Resolution: P07 WINS (with clarification)
- Function-level coverage is sufficient because:
  - If a function is in the coverage map, ALL tests that executed it are selected
  - A branch change is inside a function that IS selected
  - The specific branch doesn't matter — the function's tests are all selected
- Line-level coverage would only add value if the function itself was not in the coverage map
- But if the function is not in coverage, line-level wouldn't help either
- Status: RESOLVED — Function-level confirmed as sufficient

---

## 9. Unresolved Disagreements

| ID | Topic | Positions | Status |
|---|---|---|---|
| U1 | NameRTS basic index vs full propagation | Basic index is safer but less precise; full propagation may be better if pruning works | UNRESOLVED — E6 will decide |
| U2 | Fixed 1-worker vs dynamic LPT | Fixed is simpler; dynamic may save 10-30s | UNRESOLVED — E16 will decide |
| U3 | Threshold calibration on 30 samples | Calibration optimizes thresholds; may overfit | UNRESOLVED — E5 cross-validation will assess |
| U4 | Decorator analysis complexity | Explicit decorator tracking is safer but complex; may be unnecessary if decorated functions are in coverage | UNRESOLVED — E10 will assess |

---

## 10. Council Challenge Summary

| Disagreement | Winner | Architecture Impact |
|---|---|---|
| D1: NameRTS pruning risk | Red Team (partial) | NameRTS simplified to basic index |
| D2: Call graph value | Red Team | Call graph DROPPED |
| D3: Dynamic scheduling value | Partial agreement | Conditional implementation |
| D4: Fallback aggressiveness | Red Team | Thresholds made more conservative |
| D5: Agentic ecosystem | Red Team | Collapsed to 3 roles |
| D6: Pre-built maps | Red Team | Pre-built maps adopted |
| D7: Coverage granularity | P07 | Function-level confirmed sufficient |

**Red Team wins 5 of 7 disagreements. The architecture is significantly simplified as a result.**
