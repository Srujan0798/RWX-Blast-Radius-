# Risk Register

## Risk Format
Each risk has: ID, Description, Impact, Likelihood, Mitigation, Owner.

---

### R01: Prior Recommendation Bias
**Description:** The prior recommendation of RWX — Blast Radius may bias subsequent investigation, causing us to under-investigate Shopping Sessions and Mech Royale.
**Impact:** HIGH — Could miss a better first-place opportunity.
**Likelihood:** MEDIUM — Human teams and AI councils both exhibit confirmation bias.
**Mitigation:** P01 explicitly requires all three tracks remain open. I will independently investigate all tracks in P02–P05. Red-team review in P10 will challenge the primary selection.
**Owner:** NAMAZU_RESEARCH_01 (independent investigation) + Adversarial Reviewer (P10)

---

### R02: Source Information Staleness
**Description:** Competition rules, leaderboard scores, and repository states may change during the event. Information verified on Day 1 may be outdated by Day 2.
**Impact:** MEDIUM — Could lead to decisions based on stale data.
**Likelihood:** HIGH — Leaderboards update continuously; rules may be clarified.
**Mitigation:** Record access dates for all sources. Re-verify critical information before P11. Monitor official status page (SRC-006).
**Owner:** NAMAZU_RESEARCH_01

---

### R03: Fabricated or Hallucinated Sources
**Description:** AI agents may generate plausible-sounding but non-existent paper citations, URLs, or claims.
**Impact:** HIGH — Could lead to incorrect algorithm selection or invalid technical approaches.
**Likelihood:** MEDIUM — All agents in the council are high-capability but not infallible.
**Mitigation:** VERIFICATION_RULES.md Rule 5 prohibits fabrication. All sources in SOURCE_REGISTER.csv are verified by direct fetch. Cross-agent source validation in council synthesis.
**Owner:** All agents + Chief Architect (final validation)

---

### R04: Time Pressure Leading to Skipped Verification
**Description:** With 34 hours remaining, there is pressure to skip verification steps to move faster.
**Impact:** HIGH — Unverified claims become the basis for expensive implementation work.
**Likelihood:** MEDIUM — Fast-paced competition environment encourages shortcuts.
**Mitigation:** Hard protocol gates prevent skipping. Each protocol has mandatory acceptance criteria. Chief architect controls scope and prevents premature advancement.
**Owner:** Chief Architect + All agents

---

### R05: Overlapping Agent Responsibilities
**Description:** Seven agents operating independently may duplicate research or produce conflicting findings.
**Impact:** MEDIUM — Wasted effort and confusion during synthesis.
**Likelihood:** MEDIUM — Without clear boundaries, overlap is inevitable.
**Mitigation:** P01 Section 8: "Do not attempt to reproduce other agents' assigned responsibilities." RESPONSIBILITIES.md defines scope boundaries. Chief architect resolves overlaps during synthesis.
**Owner:** Chief Architect

---

### R06: Static Analysis Blind Spots in Blast Radius
**Description:** sqlglot uses dynamic behaviors (dialect registration, expression dispatch, fixture-driven tests) that static analysis cannot fully capture. This may cause missed tests and 300-second penalties.
**Impact:** CRITICAL — Each miss costs 300 seconds; multiple misses eliminate first-place chances.
**Likelihood:** HIGH — Static analysis is inherently incomplete for dynamic Python.
**Mitigation:** Coverage map as safety net (PROTOCOL-04). Conservative over-selection on high-risk commits (PROTOCOL-07). Risk stratification to identify commits where static analysis is least reliable.
**Owner:** Graph Engineer + Algorithm Designer

---

### R07: Final Evaluation Mismatch in Mech Royale
**Description:** Practice uses coordinated house bots; final uses real qualifier bots. A strategy optimized for house bots may fail catastrophically against human-designed opponents.
**Impact:** HIGH — Strategy that dominates practice may score poorly in final.
**Likelihood:** HIGH — This is a known structural issue with the track design.
**Mitigation:** This risk is a primary reason Mech Royale is ranked lowest. If selected, strategy must be robust to opponent type variation, not exploitative of house bot coordination.
**Owner:** Algorithm Designer (if Mech Royale selected)


### R08: SCORING.md Validation Rule Severity
**Description:** The rule "All 3 runs must be valid" means a single invalid output line in any of the 3 runs rejects the ENTIRE submission. A selector that works 99% of the time but occasionally produces invalid output will score nothing.
**Impact:** CRITICAL — One bad commit line = zero score for the submission.
**Likelihood:** MEDIUM — Edge cases in patch parsing or output generation could cause intermittent failures.
**Mitigation:** Rigorous output validation before printing. Test on all edge cases. Never print partial output. Use atomic output generation (build all lines, validate, then print).
**Owner:** Algorithm Designer + Systems Engineer
**Identified in:** P02 — SCORING.md analysis

### R09: Build-Time Test Suite Execution Exceeds 10-Minute Limit
**Description:** Running the full sqlglot test suite with coverage recording during the Docker build may exceed the 10-minute build limit, especially if the test suite is large.
**Impact:** HIGH — Build failure means no submission.
**Likelihood:** MEDIUM — sqlglot is a substantial project with many dialect tests.
**Mitigation:** Profile build time early. Consider running tests by module in parallel. Use pytest-xdist. If still too slow, consider partial coverage or alternative approaches.
**Owner:** Systems Engineer
**Identified in:** P02 — Build environment analysis

### R10: Coverage Map File Size Exceeds 20 MB Repo Limit
**Description:** A line-level coverage map for all source files × all tests could be very large, potentially exceeding the 20 MB repository limit.
**Impact:** HIGH — Cannot commit the map = cannot build the selector.
**Likelihood:** MEDIUM — sqlglot has many source files and tests; line-level coverage is verbose.
**Mitigation:** Measure map size early. Compress JSON with gzip. Use more efficient representations (integer arrays, bitsets). Consider module-level or function-level granularity if line-level is too large.
**Owner:** Graph Engineer
**Identified in:** P02 — Map storage analysis

### R11: Unseen Commit Types Break Static Analysis Assumptions
**Description:** The final evaluation includes "kinds of change not in practice." Our static analysis maps (built from the pinned commit) may not cover new file types, new module structures, or new dependency patterns introduced by these unseen commits.
**Impact:** HIGH — Could cause missed tests on unseen commit types.
**Likelihood:** MEDIUM — Depends on how different the unseen commits are from the sample set.
**Mitigation:** Ensure coverage map covers ALL source files. Ensure import graph includes all modules. Use conservative over-selection for commits that touch files not well-covered by the sample set.
**Owner:** Algorithm Designer
**Identified in:** P02 — Final evaluation analysis

### R12: Output Exceeds 2 MB stdout Limit
**Description:** For a large batch of commits with many workers and test numbers, the JSON output could exceed 2 MB.
**Impact:** HIGH — Run rejection.
**Likelihood:** LOW — JSON for 100 commits with test number lists is unlikely to exceed 2 MB unless test lists are extremely long.
**Mitigation:** Estimate output size. Use compact JSON (no extra whitespace). Ensure test number lists are deduplicated and reasonably sized.
**Owner:** Algorithm Designer
**Identified in:** P02 — Output contract analysis

### R13: CPU Time Becomes Significant Factor
**Description:** If our selector consumes substantial CPU time (e.g., from complex graph traversals or subprocess calls), the CPU_seconds added to the score could negate the benefits of good test selection.
**Impact:** MEDIUM — Could add 10-50 seconds to an otherwise competitive score.
**Likelihood:** MEDIUM — Python graph traversals on large maps could be slow without optimization.
**Mitigation:** Profile selector CPU usage. Use efficient data structures (sets, dictionaries). Precompute reverse indexes. Avoid unnecessary computations. Consider using a compiled language or PyPy if Python is too slow.
**Owner:** Systems Engineer + Algorithm Designer
**Identified in:** P02 — Scoring mathematics analysis

### R14: "Top Entries Are Read" — Compliance Risk
**Description:** If organizers manually review our code and find something they interpret as a prohibited lookup table, we could be disqualified.
**Impact:** CRITICAL — Disqualification from the competition.
**Likelihood:** LOW — Our approach (general static analysis maps) is clearly permitted.
**Mitigation:** Include reproducible build scripts. Document the general-purpose nature of all maps in README. Ensure no hardcoded patch-specific data. Make the selector algorithm obviously general.
**Owner:** Chief Architect + All agents
**Identified in:** P02 — Allowed/prohibited analysis


## P05 — Research-Derived Risks (R31–R40)

### R31: NameRTS Pruning Degrades Significantly Without Execution Traces
**Category:** Technical / Algorithm  
**Impact:** HIGH — NameRTS achieves 99.6% safety with critical-function pruning that requires prior test execution traces. Our RWX adaptation uses baseline test suite traces as a proxy, which may not cover all paths that unseen commits exercise.  
**Likelihood:** MEDIUM — Baseline traces should provide significant pruning value, but exact degradation is unknown until measured.  
**Mitigation:**
1. Build NameRTS-style bipartite graph with context-aware pruning (does not require traces)
2. Use coverage data as proxy for critical-function information (tests that executed a function likely call it)
3. If pruning experiment (E6) shows > 10% recall degradation, use unpruned name-based propagation (more conservative but safer)
4. Combine NameRTS layer with import graph and coverage map as safety net
**Owner:** A4 (Graph Engineer)  
**Contingency:** If NameRTS layer underperforms, increase fallback conservatism (add all tests in changed modules for any non-trivial change).

### R32: Coverage Map Misses New Code Paths Not Exercised in Baseline
**Category:** Technical / Algorithm  
**Impact:** CRITICAL — Coverage only records code that WAS executed in the baseline test run. If a patch introduces a new code path (e.g., a new branch, error handling path, or dynamically dispatched path) that was not exercised in the baseline, tests that would execute the new path are not in the coverage map. This is a fundamental limitation of all dynamic RTS techniques.  
**Likelihood:** MEDIUM — Depends on the nature of evaluation commits. Commits that add new features or error handling are more likely to introduce uncovered paths.  
**Mitigation:**
1. Coverage map is supplemented with import graph (catches all tests in changed modules regardless of execution)
2. Name-based propagation catches symbol-level dependencies that coverage might miss
3. Risk stratification adds conservative fallback for commits with dynamic features or core module changes
4. If a commit changes code in a module, ALL tests that import that module are selected (import graph layer)
**Owner:** A4 (Graph Engineer) + A6 (Algorithm Engineer)  
**Contingency:** If sample set analysis shows coverage-only recall < 60%, increase import graph fallback aggressiveness (always add all tests in changed modules).

### R33: Call Graph Incompleteness Causes False Confidence
**Category:** Technical / Algorithm  
**Impact:** MEDIUM — PyCG detects only 49% of call edges for Python. If we include call graph in the fusion, there is a risk of believing it provides more safety than it actually does. A test might not be selected by the call graph because the static analysis missed an edge, but it might still fail due to the missed dependency.  
**Likelihood:** MEDIUM — The call graph is explicitly designated as supplementary only (not primary). The union with coverage and import graph provides defense in depth.  
**Mitigation:**
1. Call graph is Layer 4 (supplementary) — never relied upon as sole selector
2. If call graph marginal contribution experiment (E9) shows < 2% additional recall, omit the layer entirely
3. All tests selected by call graph are validated against import graph and coverage map
4. Call graph never REMOVES tests from the selection — it only ADDS tests
**Owner:** A4 (Graph Engineer)  
**Contingency:** If call graph causes any misses on sample set (a test selected by call graph is the ONLY layer that would have caught a failure), investigate and either fix or remove the layer.

### R34: Risk Stratification Thresholds Overfit to Sample Set
**Category:** Technical / Generalization  
**Impact:** HIGH — Thresholds calibrated on the 30 sample commits may not generalize to unseen evaluation commits. If thresholds are too aggressive (not conservative enough), unseen commits may cause misses. If too conservative, score is inflated by unnecessary over-selection.  
**Likelihood:** MEDIUM — The sample set is the only ground truth available. Overfitting is a real risk if thresholds are tuned too precisely to sample commit characteristics.  
**Mitigation:**
1. Use simple, interpretable thresholds (not complex ML models) — KG-AST evidence supports this
2. Err on the side of conservatism: a threshold that over-selects on sample commits is safer than one that misses
3. Validate thresholds on synthetic patches (E10) that stress different commit types
4. Use cross-validation: calibrate on 20 sample commits, validate on 10 held-out sample commits
5. If held-out validation shows misses, make thresholds more conservative
**Owner:** A6 (Algorithm Engineer)  
**Contingency:** If generalization is poor, default to maximum conservatism (always add all tests in changed modules for any non-empty patch).

### R35: Build-Time Coverage Recording Exceeds 10-Minute Limit Despite Optimization
**Category:** Technical / Build  
**Impact:** CRITICAL — Without coverage data, we lose our most precise analysis layer. This was previously identified as R15; P05 research confirms it is the single highest-risk technical issue.  
**Likelihood:** MEDIUM — sqlglot has a large test suite (many dialect tests). pytest-xdist with 4 workers should help, but coverage recording adds 20–50% overhead.  
**Mitigation:** (Same as R15, reinforced by research)
1. Use pytest-xdist with 4 workers for parallel execution
2. If still too slow, use function-level coverage (faster recording, smaller map)
3. Pre-build coverage map locally and commit it (bypasses build-time execution)
4. If all above fail, use import graph + name-based propagation as primary layers
**Owner:** A3 (Systems Engineer) + A4 (Graph Engineer)  
**Contingency:** If coverage recording fails after all optimizations, immediately pivot to import+name-only approach. Expected score shifts from < 140s target to < 160s.

### R36: Python Dynamic Features (eval, dynamic imports, monkey-patching) Cause Systematic Misses
**Category:** Technical / Algorithm  
**Impact:** HIGH — Static analysis cannot capture dependencies through `eval()`, `exec()`, dynamic imports (`__import__`), `getattr()`/`setattr()`, or monkey-patching. If evaluation commits include changes that affect code through these mechanisms, our selector may systematically miss affected tests.  
**Likelihood:** LOW-MEDIUM — sqlglot is a SQL parser/transpiler, which may use fewer dynamic features than a web framework or ML library. However, decorators, metaclasses, and dynamic dispatch are common in Python.  
**Mitigation:**
1. Coverage map indirectly captures dynamic-feature dependencies (if dynamic code was executed in baseline, it is in the coverage map)
2. Import graph catches module-level dependencies regardless of dynamic mechanisms
3. Name-based propagation conservatively assumes any name could resolve to any code element with that name
4. Risk stratification adds fallback for commits with dynamic feature indicators (eval, getattr, dynamic imports in patch)
5. For commits with dynamic feature indicators, select ALL tests in changed modules
**Owner:** A4 (Graph Engineer) + A6 (Algorithm Engineer)  
**Contingency:** If sample set analysis shows dynamic-feature-related misses, increase fallback aggressiveness for all commits (not just those with explicit indicators).

### R37: Research Paper Findings Do Not Transfer to sqlglot-Specific Evaluation
**Category:** Technical / Generalization  
**Impact:** MEDIUM — All research findings (NameRTS 99.6% safety, KG-AST 85% recall, Ekstazi 32% reduction) are from different projects and commit sets. sqlglot's specific code structure, test organization, and evaluation commits may behave differently.  
**Likelihood:** MEDIUM — Research on 10+ projects provides some generalizability, but every project has unique characteristics.  
**Mitigation:**
1. All research-derived decisions are validated through Phase 2 experiments on sqlglot specifically
2. The 30 sample commits provide sqlglot-specific ground truth
3. No research finding is assumed to hold for sqlglot without empirical validation
4. If sqlglot-specific results diverge from research expectations, decisions are revised (D27–D36 are provisional pending experiment results)
**Owner:** A2 (Research Lead) + A6 (Algorithm Engineer)  
**Contingency:** If sqlglot-specific recall is significantly lower than research expectations, add additional layers (fixture map, broader fallback) or investigate alternative approaches.

### R38: License or IP Issue from Research Code Understanding
**Category:** Compliance / Legal  
**Impact:** LOW — We have decided to implement all algorithms independently (D34). However, there is a small risk that our implementation is inadvertently similar to research repository code, raising IP concerns.  
**Likelihood:** LOW — Mathematical algorithms (name-based propagation, bin-packing, graph reachability) are not copyrightable. Our implementation uses only Python standard library.  
**Mitigation:**
1. Implement all algorithms from paper descriptions, not from repository code
2. Use different variable names, function structures, and data formats from research implementations
3. Cite all research papers in README and code comments
4. Ensure MIT license is included in repository
5. Do not include any third-party research code in the submission
**Owner:** A7 (QA/Compliance)  
**Contingency:** If any IP concern arises, document the independent implementation process and algorithm sources.

### R39: Test Prioritization Literature Misapplied to RWX Scoring
**Category:** Technical / Misunderstanding  
**Impact:** LOW — We have determined that test prioritization does not apply to RWX (D32). However, there is a small risk that the scoring model has an undocumented component that rewards early fault detection or test ordering.  
**Likelihood:** VERY LOW — The scoring formula is explicit: max worker load + worker overhead + miss penalty. No component depends on test ordering.  
**Mitigation:**
1. The scoring formula has been thoroughly analyzed (Section 5 of 09_RISK_AND_SAFETY_MODELS.md)
2. No term in the formula depends on test order within a worker
3. If any ambiguity is discovered, test ordering can be added with minimal code change
**Owner:** A1 (Central Orchestrator)  
**Contingency:** If test ordering is discovered to matter, implement simple heuristics (fastest tests first within each worker) with negligible CPU cost.

### R40: Over-Engineering the Multi-Layer Architecture Beyond Time Budget
**Category:** Project / Schedule  
**Impact:** HIGH — The full multi-layer architecture (import + coverage + name-based + call graph + fixture map + risk stratification + dynamic worker selection) is ambitious. With ~35 hours remaining and ~25 hours of estimated implementation, there is limited buffer for unexpected issues.  
**Likelihood:** MEDIUM — Software projects typically take 1.5–2x initial estimates. The parallel workstream strategy mitigates this, but integration issues could consume significant time.  
**Mitigation:**
1. Prioritized component list: coverage map > name-based propagation > import graph > risk stratification > worker scheduling > call graph > fixture map
2. Define "minimum viable first-place selector" milestone: import + coverage + risk stratification + worker scheduling (omitting name-based, call graph, fixture map if time is short)
3. Time-box each component: if a component exceeds its budget, evaluate whether to continue or cut
4. A1 makes explicit "continue vs cut" decisions at 4-hour intervals
5. First submission target: Hour 8 (working selector, even if not fully optimized)
**Owner:** A1 (Central Orchestrator)  
**Contingency:** If time is critically short, submit a conservative but working solution (import + coverage with aggressive fallback) rather than risk no submission.

## P06 — AGENTIC ECOSYSTEM, HARNESS ENGINEERING & AUTONOMOUS DEVELOPMENT ARCHITECTURE

**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

### R31: Agent Coordination in Single-Instance Environment
**Risk:** The 7-agent hierarchy assumes parallel agent execution, but this is a single-instance conversation. Agent roles may blur, and coordination overhead may reduce velocity.
**Severity:** MEDIUM
**Likelihood:** HIGH
**Impact:** MEDIUM
**Mitigation:** Simulate agent roles through structured prompts and explicit context management. Use dossier files as external memory to maintain agent state.
**Owner:** A6 (Orchestration)
**Status:** MONITORING

### R32: Context Window Limitations
**Risk:** Extended Phase 2 execution may trigger context compaction, losing critical architectural decisions or experiment results.
**Severity:** HIGH
**Likelihood:** HIGH
**Impact:** HIGH
**Mitigation:** All critical state written to dossier files before compaction. Reload critical context at each turn. Use compact summaries for context management.
**Owner:** A7 (System)
**Status:** MONITORING

### R33: Tool Unavailability During Competition
**Risk:** The code sandbox or other tools may become unavailable during critical Phase 2 operations (build, test, submit).
**Severity:** HIGH
**Likelihood:** LOW
**Impact:** CATASTROPHIC
**Mitigation:** Test sandbox capabilities early in Phase 2. Have fallback plans for local execution. Pre-build maps locally if sandbox fails.
**Owner:** A3 (Submission)
**Status:** OPEN

### R34: Skill Activation Failure
**Risk:** Required skills may not be available or may fail to activate during Phase 2, blocking critical tasks.
**Severity:** MEDIUM
**Likelihood:** LOW
**Impact:** HIGH
**Mitigation:** Verify skill availability at start of Phase 2. Have fallback implementations that do not depend on specific skills.
**Owner:** A6 (Orchestration)
**Status:** OPEN

### R35: Development Speed Degradation
**Risk:** The agentic ecosystem may add coordination overhead that slows development rather than accelerating it.
**Severity:** MEDIUM
**Likelihood:** MEDIUM
**Impact:** MEDIUM
**Mitigation:** Keep agent roles lightweight. Focus on implementation (A4) and submission (A3) as primary agents. Use other agents only when needed.
**Owner:** A6 (Orchestration)
**Status:** MONITORING

---

## P07 — RWX WINNING TECHNICAL HYPOTHESES & ALGORITHMIC ARCHITECTURE DESIGN

**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

### R36: Coverage Build Timeout
**Risk:** Docker build exceeds 10-minute limit because pytest-cov with full test suite takes too long on 2 CPUs.
**Severity:** HIGH
**Likelihood:** MEDIUM
**Impact:** CATASTROPHIC
**Mitigation:** Pre-build maps locally and commit them. Use pytest-xdist with 4 workers. Use function-level coverage. If all fails, switch to import + NameRTS-only architecture.
**Owner:** A3 (Submission) + A4 (Implementation)
**Status:** OPEN — E1 will validate

### R37: NameRTS Pruning Degrades Recall
**Risk:** Context-aware pruning in NameRTS layer removes true cross-module dependencies, causing misses.
**Severity:** HIGH
**Likelihood:** MEDIUM
**Impact:** CATASTROPHIC
**Mitigation:** Conservative pruning rules. E6 compares pruned vs unpruned recall. If pruning reduces recall by > 5%, disable it.
**Owner:** A4 (Implementation)
**Status:** OPEN — E6 will validate

### R38: Threshold Calibration Overfitting
**Risk:** Risk thresholds calibrated on 30 sample commits may not generalise to unseen evaluation commits.
**Severity:** MEDIUM
**Likelihood:** MEDIUM
**Impact:** HIGH
**Mitigation:** Cross-validation (calibrate on 20, validate on 10). Err conservative — better to over-select than miss. Broaden fallback rules for unknown patterns.
**Owner:** A6 (Orchestration)
**Status:** OPEN — E5 will validate

### R39: Decorator Changes Missed
**Risk:** Changes to decorator definitions may not propagate to decorated functions through coverage, import, or name graphs.
**Severity:** HIGH
**Likelihood:** MEDIUM
**Impact:** CATASTROPHIC
**Mitigation:** Add decorator analysis to AST parsing. If decorator file changes, add all tests for decorated functions. Include helper/util files in core module fallback.
**Owner:** A4 (Implementation)
**Status:** OPEN — E10 will validate

### R40: Dynamic Import Changes Missed
**Risk:** Dynamic imports (importlib, eval with import strings) bypass static analysis.
**Severity:** HIGH
**Likelihood:** LOW
**Impact:** CATASTROPHIC
**Mitigation:** Detect dynamic import patterns in risk classifier. Any file with importlib or eval/import triggers HIGH risk. Changes to __init__.py trigger adding all package tests.
**Owner:** A4 (Implementation)
**Status:** OPEN — E10 will validate

### R41: Call Graph Adds No Marginal Value
**Risk:** Call graph layer catches < 2% of dependencies that other layers already catch, wasting build time and adding complexity.
**Severity:** LOW
**Likelihood:** MEDIUM
**Impact:** MEDIUM
**Mitigation:** E9 measures marginal contribution. If < 2%, drop call graph layer. This simplifies the architecture.
**Owner:** A4 (Implementation)
**Status:** OPEN — E9 will validate

### R42: Over-Conservative Fallback Inflates Score
**Risk:** Risk thresholds are too conservative, triggering fallback on many commits and inflating the total score by 50-100%.
**Severity:** MEDIUM
**Likelihood:** MEDIUM
**Impact:** HIGH
**Mitigation:** E5 calibrates thresholds to minimise over-selection while maintaining zero misses. Target < 50s total over-selection penalty across all commits.
**Owner:** A6 (Orchestration)
**Status:** OPEN — E5 will validate

### R43: Non-Deterministic Output
**Risk:** Set iteration order, path ordering, or other non-deterministic behaviour causes inconsistent results across runs.
**Severity:** MEDIUM
**Likelihood:** LOW
**Impact:** HIGH
**Mitigation:** Explicit sorting at all decision points. Fixed tie-breaking. No randomness or time-dependent logic. E11 validates determinism.
**Owner:** A7 (System)
**Status:** OPEN — E11 will validate

### R44: Invalid Output Format
**Risk:** A bug in output generation produces invalid JSON or violates one of the 8 validation rules.
**Severity:** MEDIUM
**Likelihood:** LOW
**Impact:** HIGH
**Mitigation:** Comprehensive validator.py. Run validation on every output. Fallback to all tests on validation failure.
**Owner:** A7 (System)
**Status:** OPEN — E11 will validate

### R45: Architecture Over-Engineering
**Risk:** The D+E+F architecture is more complex than necessary. A simpler architecture (A+E+F) might achieve similar results with less implementation risk.
**Severity:** LOW
**Likelihood:** MEDIUM
**Impact:** MEDIUM
**Mitigation:** Experiments (E4, E6, E9) will determine which layers add value. Simplify based on evidence, not intuition. Have backup architectures ready.
**Owner:** A6 (Orchestration)
**Status:** MONITORING

### R46: First Submission Scores Poorly
**Risk:** The first submission scores significantly worse than projected (e.g., > 600s), indicating a fundamental architecture flaw.
**Severity:** HIGH
**Likelihood:** LOW
**Impact:** HIGH
**Mitigation:** First submission is a diagnostic tool, not the final answer. Analyze results, identify cause (misses vs over-selection), and iterate. Have backup architectures ready.
**Owner:** A6 (Orchestration)
**Status:** OPEN

### R47: Hidden Test Pattern Not Covered
**Risk:** Evaluation commits contain change types (e.g., metaclass changes, descriptor modifications) not anticipated by the architecture.
**Severity:** MEDIUM
**Likelihood:** MEDIUM
**Impact:** HIGH
**Mitigation:** Conservative fallback for any unusual change pattern. Synthetic patch testing (E10) covers edge cases. Broaden risk factors if new patterns discovered during iteration.
**Owner:** A4 (Implementation) + A5 (Debugging)
**Status:** OPEN

### R48: Time Running Out With No Competitive Submission
**Risk:** Phase 2 consumes too much time on experiments and refinement, leaving no time for a competitive submission.
**Severity:** HIGH
**Likelihood:** LOW
**Impact:** CATASTROPHIC
**Mitigation:** First submission within 3-4 hours regardless of optimization status. Submit simplified architecture if preferred architecture is not ready. Never miss a submission deadline.
**Owner:** A3 (Submission) + A6 (Orchestration)
**Status:** OPEN
