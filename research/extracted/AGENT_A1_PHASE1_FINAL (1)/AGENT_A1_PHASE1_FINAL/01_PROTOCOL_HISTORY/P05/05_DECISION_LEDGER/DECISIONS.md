# Decision Ledger

## Decision Format
Each entry records: Decision, Alternatives, Evidence, Rejected, Reason, Reconsideration Conditions.

---

### D01: Agent Identity and Specialization
**Decision:** I am NAMAZU_RESEARCH_01, Research Lead and Technical Intelligence Specialist.
**Alternatives:** Implementation agent, Systems engineer, Benchmark operator.
**Evidence:** P01 protocol specifies independent research authority role. My capabilities (web research, paper analysis, evidence validation) align with research lead.
**Rejected:** Implementation or systems roles — these require direct code execution and Docker management, which are outside my current operational scope.
**Reason:** Research specialization maximizes my contribution to the council while avoiding overlap with other agents.
**Reconsideration:** If the chief architect reassigns my role in a later protocol.

---

### D02: Source Verification Standard
**Decision:** All sources must be verified by direct fetch or web search with content inspection.
**Alternatives:** Accept search result summaries without inspection; trust cached information.
**Evidence:** VERIFICATION_RULES.md Rule 1 and Rule 2.
**Rejected:** Unverified sources — competition decisions must be based on inspectable evidence.
**Reason:** The competition is time-bounded and high-stakes. Wrong source information could lead to incorrect track selection or invalid submissions.
**Reconsideration:** N/A — this is a permanent standard.

---

### D03: Dossier Structure
**Decision:** Use the P01-mandated directory structure with versioned files.
**Alternatives:** Single monolithic document; ad-hoc file organization.
**Evidence:** P01 Section 6 mandatory dossier structure.
**Rejected:** Monolithic document — harder to update and navigate during fast-paced competition.
**Reason:** Structured dossier enables incremental updates, cross-referencing, and handoff to other agents.
**Reconsideration:** If the chief architect specifies a different documentation standard.

---

### D04: Track Investigation Stance
**Decision:** All three tracks remain under investigation until P11. No premature closure.
**Alternatives:** Accept prior RWX recommendation and close other tracks; close Mech Royale immediately.
**Evidence:** P01 Section 2 states "All three candidates must remain open to investigation until sufficient evidence exists."
**Rejected:** Premature closure — insufficient evidence has been gathered to definitively exclude Shopping Sessions or Mech Royale.
**Reason:** The prior recommendation was based on preliminary analysis. P02–P10 may reveal new evidence that changes the ranking.
**Reconsideration:** P11 final selection will close two tracks definitively.

---

### D05: Evidence Classification System
**Decision:** Use the six-label classification system (VERIFIED FACT, INDEPENDENTLY VERIFIED, TECHNICAL HYPOTHESIS, ASSUMPTION, EXPERIMENTALLY VALIDATED, REJECTED).
**Alternatives:** Simpler true/false labeling; no classification.
**Evidence:** P01 Section 7 and RESEARCH_CHARTER.md.
**Rejected:** Simple labeling — insufficient granularity for high-stakes technical decisions.
**Reason:** Distinguishing hypotheses from facts prevents overconfidence and enables proper risk assessment.
**Reconsideration:** N/A — permanent standard.


### D06: Track Selection Finalization
**Decision:** RWX Blast Radius is the exclusive track. All other tracks are closed from investigation.
**Alternatives:** Continue investigating Shopping Sessions and Mech Royale as backup tracks.
**Evidence:** Chief orchestrator directive in P02 v2.0 explicitly states "Do not investigate Databricks, Mech Royale or Machina as alternative tracks. Do not reopen track selection."
**Rejected:** Multi-track investigation — the chief architect has made a final selection. Our role is to support the chosen track, not to challenge the selection at this stage.
**Reason:** The chief architect holds final authority on track selection. Our research agent role is to provide the best technical intelligence for the selected track.
**Reconsideration:** Only if the chief architect explicitly reopens track selection.

### D07: P02 Scope Narrowing
**Decision:** P02 is now exclusively focused on RWX Blast Radius reverse engineering, not cross-track comparison.
**Alternatives:** Maintain cross-track intelligence gathering.
**Evidence:** P02 v2.0 mission statement: "Our only mission is to acquire the technical intelligence required to build a first-place RWX solution."
**Rejected:** Cross-track comparison is no longer within scope. Prior cross-track findings from the earlier P02 are preserved in 08_OFFICIAL_COMPETITION_INTELLIGENCE/ but will not be updated.
**Reason:** Resources must be concentrated on the selected track.
**Reconsideration:** N/A — scope is determined by chief architect.

### D08: Build-Time Precomputation Strategy
**Decision:** All expensive analysis (coverage, import graph, call graph) will be precomputed at build time and committed as plain files.
**Alternatives:** Compute maps at runtime; use dynamic analysis during decision-making.
**Evidence:** SCORING.md confirms CPU time is charged. Rules explicitly encourage build-time precomputation: "A map you make once and commit builds in seconds." [VERIFIED FACT — SRC-002]
**Rejected:** Runtime dynamic analysis — consumes precious CPU time and 3-minute batch budget.
**Reason:** Build-time precomputation is explicitly encouraged by the rules, avoids runtime CPU charges, and fits the 10-minute build budget.
**Reconsideration:** If build-time test suite execution exceeds 10-minute limit, consider partial coverage or alternative approaches.

### D09: Conservative Selection Principle
**Decision:** Prioritize zero misses over minimal test selection. Over-selection is strongly preferred over under-selection.
**Alternatives:** Aggressive test selection to minimize simulated seconds, accepting some miss risk.
**Evidence:** One miss = 300 seconds. Baseline = 1,614s. Best score = 138.1s. A selector scoring 200s with 0 misses beats a selector scoring 100s with 1 miss (200 < 400). [INFERENCE from scoring math]
**Rejected:** Aggressive selection — the miss penalty is so large that even significant over-selection is preferable to a single miss.
**Reason:** Mathematical analysis of the scoring formula shows the miss penalty dominates all other optimization opportunities.
**Reconsideration:** If we achieve consistent 0-miss performance with room to spare, we can experiment with more aggressive selection.

### D10: Multi-Layer Static Analysis Approach
**Decision:** Build three complementary static analysis maps (import graph, coverage map, call graph) and union their results.
**Alternatives:** Single-layer approach (only import graph or only coverage map).
**Evidence:** Each map catches different dependency types. Import graph catches module-level dependencies. Coverage map catches line-level execution dependencies. Call graph catches function-level reachability. The union maximizes recall. [TECHNICAL HYPOTHESIS — supported by academic literature]
**Rejected:** Single-layer approach — insufficient recall for a competition where one missed test costs 300 seconds.
**Reason:** Redundancy across analysis layers provides the highest recall guarantee. The union of three maps is more robust than any single map for unseen commit types.
**Reconsideration:** If map generation exceeds build-time or repo-size limits, we may drop the call graph (most expensive to build) and rely on import + coverage.

### D11: Avoid ML Models Trained on Sample Set
**Decision:** Do not use machine learning models trained on the 30 sample commit answers for test selection.
**Alternatives:** Train a model on the 30 samples to predict failing tests.
**Evidence:** Rules prohibit "answers worked out ahead of time and looked up by patch." A model trained on sample patch-to-failure mappings and applied to unseen patches is effectively a lookup table. [INFERENCE from rules interpretation]
**Rejected:** Sample-trained ML — high risk of being interpreted as prohibited memorization, and likely to overfit to sample commit types.
**Reason:** The boundary between permitted general analysis and prohibited memorization is safest when we avoid any model trained on the sample answers.
**Reconsideration:** ML models trained on external data (e.g., the 12 projects from the KG-AST paper) are permitted and may be explored.

### D12: Hand-Crafted Risk Stratification
**Decision:** Use hand-crafted heuristics for commit risk classification rather than learned models.
**Alternatives:** Gradient-boosted risk model (as in KG-AST paper) trained on external data.
**Evidence:** KG-AST paper found that "richer features, tuning, and Poincaré embeddings did NOT improve results" — simple models with basic features achieved 85% recall. [VERIFIED FACT — SRC-008]
**Rejected:** Complex learned risk model — the KG-AST paper's negative result suggests diminishing returns from sophisticated modeling.
**Reason:** Simple heuristics (lines changed, files touched, core module indicator) are faster to implement, easier to validate, and less prone to overfitting. The paper's results show basic features are sufficient.
**Reconsideration:** If simple heuristics prove insufficient for unseen commit types, external-data-trained models may be considered.


### D13: Competitive Landscape Assessment — First Place Is Achievable
**Decision:** The RWX Blast Radius competitive landscape shows meaningful differentiation room. A well-executed multi-layer static analysis approach has a credible path to first place.
**Alternatives:** The field may be too saturated; top scores may be near-optimal.
**Evidence:**
- Top 5 gap: 15.4 seconds (meaningful, not saturated like Shopping Sessions at 0.16s)
- Current best: 136.1s (team "1212")
- Theoretical lower bound estimate: ~110–115s (20–25s of room)
- Only 2 teams within 5% of best; 9 teams in elite tier (< 155s)
- Score distribution is left-skewed with most teams clustered at 175–185s
**Rejected:** "Field is saturated" — the 15.4s top-5 gap and 20–25s theoretical room indicate meaningful optimization potential remains.
**Reason:** The competitive gap analysis, score economics, and approach classification all support the conclusion that a well-engineered multi-layer selector can reach the elite tier and potentially win.
**Reconsideration:** If Phase 2 experiments show the coverage map cannot be built within constraints, or if layer overlap is near 100%, the improvement potential may be lower than estimated.

### D14: Best Score Has Changed Hands — Competition Is Active
**Decision:** The leaderboard is actively improving. Team "1212" (136.1s) overtook "fortnite pirate token" (138.1s). We must assume competitors are still finding optimizations.
**Evidence:** Leaderboard snapshot shows best score improved from 138.1s to 136.1s between fetches.
**Implication:** Our target score should account for further competitor improvements. Aiming for < 135s provides margin against continued leaderboard evolution.
**Reconsideration:** Monitor leaderboard for significant shifts during Phase 2.

### D15: Submit Early and Often for Tie-Breaking
**Decision:** Given the 1-second tie-breaking window in the final, early submission of valid solutions is strategically valuable.
**Evidence:** "In the final, a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first." [VERIFIED — SRC-002]
**Implication:** A score of 140.0s submitted on Saturday beats a score of 139.5s submitted on Sunday if the best score is 138.5s (both within 1s of best, earlier wins).
**Action:** Prioritize getting a working, valid submission on the board early in the competition window, even if not optimal.
**Reconsideration:** N/A — this is a deterministic strategic advantage.

### D16: Build-Time Coverage Recording Is the Critical Path
**Decision:** The highest-priority Phase 2 experiment is testing whether the full sqlglot test suite with coverage can complete within the 10-minute build limit.
**Evidence:**
- Coverage map is the most precise static analysis layer (Rank 1 opportunity)
- Build limit: 10 minutes, 4 CPU, 8 GB RAM
- sqlglot is a substantial project with many dialect tests
- If coverage recording fails, fallback to import graph + call graph only
**Implication:** This experiment determines whether our highest-impact opportunity is viable.
**Reconsideration:** If build-time coverage fails, pivot to import graph + call graph + risk stratification (still viable for elite tier).

### D17: Risk-Stratified Selection Thresholds Must NOT Be Tuned on Sample Set
**Decision:** Any risk stratification parameters must be based on general heuristics or external data, not calibrated to the 30 sample commit answers.
**Evidence:**
- Rules prohibit patch-to-test lookup tables
- Overfitting to the sample set risks poor generalization on unseen commit types
- KG-AST paper showed simple features are sufficient; complex tuning did not improve results
**Implication:** Use hand-crafted thresholds (e.g., "if > 3 files changed, add fallback tests") rather than learned thresholds from sample data.
**Reconsideration:** If general heuristics prove insufficient, external training data (other projects) may be used.

### D18: Red Team Identifies Build-Time Coverage as Highest Risk
**Decision:** The red team analysis identified build-time coverage recording failure as the single highest-risk failure mode for our approach.
**Evidence:**
- Without coverage map, we lose our most precise analysis layer
- Import graph + call graph alone may not achieve elite-tier recall
- Build-time test suite execution time is unknown until tested
**Mitigation:**
1. Test coverage recording immediately in Phase 2
2. Have fallback plans ready (import graph only, function-level coverage, partial coverage)
3. Consider parallel test execution (pytest-xdist) to fit 10-minute limit
**Reconsideration:** If coverage recording succeeds, this risk is eliminated.


### D19: Seven-Agent Hierarchy for RWX Implementation
**Decision:** The RWX implementation will use a 7-agent hierarchy with clear ownership, handoff protocols, and escalation rules.
**Agent Structure:**
- A1: Central Orchestrator / Strategic Architect
- A2: Research Lead & Technical Intelligence
- A3: Systems Engineer & Build/Runtime Specialist
- A4: Graph Engineer & Static Analysis Specialist
- A5: Performance & Benchmarking Engineer
- A6: Algorithm Engineer (Selection & Scheduling)
- A7: Quality Assurance & Compliance Reviewer
**Evidence:** P04 capability mapping identified 7 distinct engineering responsibilities requiring specialized expertise. The hierarchy ensures clear ownership and prevents conflicting outputs.
**Rejected:** Flat agent structure or fewer agents — would cause overloaded responsibilities and unclear handoffs.
**Reason:** The 7-agent structure maps directly to the 7 core engineering workstreams (architecture, research, systems, graphs, performance, algorithms, compliance). Each has distinct deliverables and success criteria.
**Reconsideration:** If agent availability is limited, A2 and A5 could be combined (research + performance), and A3 and A7 could share some validation tasks.

### D20: Multi-Layer Static Analysis as Core Strategy
**Decision:** The selector will use a fusion of import graph, coverage map, and call graph, with fixture map as optional supplementary layer.
**Evidence:**
- KG-AST paper (SRC-005): static call-graph selection achieves ~85% recall; multi-layer fusion can exceed this
- TSE 2021 paper (SRC-009): hybrid static+dynamic approaches outperform single-layer for Python
- Score economics analysis: miss penalty (300s) dominates all other optimization; maximizing recall is priority
**Rejected:** Single-layer approaches (import-only or coverage-only) — insufficient recall for elite-tier performance.
**Reason:** Each layer catches different dependency types. Import graph catches module-level dependencies. Coverage map catches line-level execution dependencies. Call graph catches function-level reachability. The union maximizes recall.
**Reconsideration:** If layer overlap analysis in Phase 2 shows > 90% redundancy between two layers, the less effective layer may be dropped to reduce complexity.

### D21: Hand-Crafted Risk Stratification Over Learned Models
**Decision:** Risk stratification will use simple hand-crafted heuristics (files changed, lines changed, core module indicator) rather than machine learning models trained on the sample set.
**Evidence:**
- KG-AST paper (SRC-005): "richer features, tuning, and Poincaré embeddings did NOT improve results" — simple features achieved 85% recall
- Rules prohibit patch-to-test lookup tables; learned models on sample data risk being interpreted as memorization
- Simple heuristics are faster to implement, easier to validate, and less prone to overfitting
**Rejected:** Gradient-boosted risk model trained on sample commits — prohibited by rules and demonstrated not to improve results in research.
**Reason:** Simple heuristics generalize better to unseen commit types and are auditable by organizers. The KG-AST paper's negative result on complex models is strong evidence.
**Reconsideration:** If simple heuristics prove insufficient, external-data-trained models (other projects from KG-AST paper) could be explored.

### D22: Build-Time Precomputation of All Maps
**Decision:** All static analysis maps (import graph, coverage map, call graph, fixture map) will be precomputed during the Docker build and committed as JSON files in the repository.
**Evidence:**
- Rules explicitly encourage this: "A map you make once and commit builds in seconds"
- CPU time is additive to the score; runtime computation is prohibitively expensive
- 10-minute build limit with 4 CPUs is sufficient for map generation (with pytest-xdist for parallel test execution)
**Rejected:** Runtime map generation — would consume precious CPU time and likely exceed the 3-minute batch limit.
**Reason:** Build-time precomputation is explicitly permitted, encouraged by the rules, and essential for competitive performance.
**Reconsideration:** If build-time coverage recording exceeds 10 minutes, function-level coverage or pre-built locally-committed maps are fallbacks.

### D23: Optimal Worker Scheduling with Greedy Bin-Packing
**Decision:** Worker scheduling will use greedy largest-first bin-packing with per-commit dynamic worker count selection (trying 1–8 workers and selecting the minimum cost).
**Evidence:**
- Bin-packing is NP-hard; greedy largest-first is a standard approximation with bounded performance
- The scoring formula (max load + 2s per worker) makes the optimal worker count non-obvious and commit-dependent
- Per-commit dynamic selection can save 30–120s compared to fixed strategies
**Rejected:** Fixed worker count (e.g., always 3 workers) — suboptimal for commits with skewed test duration distributions.
**Reason:** The cost function creates a tradeoff between parallelism (lower max load) and overhead (2s per worker). The optimal point varies by commit.
**Reconsideration:** If dynamic selection adds significant CPU overhead, a small set of precomputed strategies (1, 2, 3, 4 workers) with fast cost comparison could be used.

### D24: Atomic Output Generation with Pre-Print Validation
**Decision:** The selector will build all output lines in memory, validate them against all 8 rules, and only print after 100% validation passes.
**Evidence:**
- SCORING.md: "All 3 [runs] must be valid" — a single invalid line in any run rejects the ENTIRE submission
- The 8 validation rules are explicit and deterministic
- Atomic output prevents partial invalid output from crashing or edge cases
**Rejected:** Streaming output (print as each commit is processed) — a crash or bug mid-stream would produce partial invalid output.
**Reason:** The "all 3 runs must be valid" rule makes output validation a hard requirement. Atomic generation with pre-print validation is the safest approach.
**Reconsideration:** None — this is a non-negotiable safety measure.

### D25: Python Standard Library as Product-Time Foundation
**Decision:** The submitted selector will use only Python standard library modules (json, re, collections, pathlib, sys) with no external dependencies at runtime.
**Evidence:**
- The selector's workload (dictionary lookups, set operations, greedy bin-packing, JSON formatting) is well within standard library capabilities
- External dependencies add compliance risk (must be pinned, may have compatibility issues)
- The 20 MB repo limit is better used for precomputed maps than external libraries
**Rejected:** orjson/ujson for faster JSON — adds a dependency for marginal CPU improvement. networkx for graph operations — overkill for simple dictionary-based graphs.
**Reason:** Standard library is sufficient, compliant, and zero-risk. The CPU savings from external libraries are estimated at 1–5s — not worth the dependency risk.
**Reconsideration:** If profiling shows JSON parsing is a CPU bottleneck (> 5s of CPU time), orjson could be added as a pinned dependency.

### D26: Thirty-Skill Audit Result — 14 Relevant, 16 Ignored
**Decision:** Of the 30 skills in the catalogue, 8 are activated (HIGH relevance), 6 are deferred (MEDIUM relevance), and 16 are ignored (LOW/NO relevance for RWX).
**Activated (8):** REA, Graphify, Agent Reach, Understand Anything, gstack, Caveman, Headroom, GSD
**Deferred (6):** Superpowers, Karpathy Skills, Agent Skills, Claude-Mem, BMAD Method, Archify
**Ignored (16):** Matt Pocock Skills, ECC, Ponytail, UI UX Pro Max, Taste, Impeccable, PPT Master, Diagram Design, Anthropic Skills, OpenMontage, HyperFrames, Humanizer, I Have ADHD, Marketing Skills, Career Ops, Last 30 Days
**Evidence:** Skills were evaluated against concrete RWX engineering responsibilities. Only skills with direct applicability to test selection, static analysis, build systems, or agent orchestration were retained.
**Rejected:** Activating all 30 skills "for completeness" — would waste time on irrelevant capabilities.
**Reason:** The competition rewards engineering quality, not skill variety. Each activated skill must justify its place with a specific engineering responsibility.
**Reconsideration:** If additional visualization or documentation needs arise, Diagram Design or Archify could be activated.


### D27: NameRTS Name-Based Dependency Propagation as Core Python-Specific Layer
**Decision:** The selector will implement a NameRTS-style name-based dependency propagation layer, adapted for the RWX single-commit context using baseline execution traces as a proxy for critical-function pruning.
**Research Basis:** NameRTS (Wang, Pradel, Liu, arXiv:2605.25356) achieves 99.6% safety and 69.90% test-file skipping on 500 commits across 10 Python projects. It avoids call-graph construction, which is fundamentally incomplete for Python (PyCG detects only 49% of call edges).
**Adaptation for RWX:**
- Build bipartite graph of code elements and names at build time from AST parsing
- Record baseline function call traces during test suite execution as proxy for critical-function pruning
- Apply context-aware pruning using defining file/class context
- Select tests where reachability from test-used names reaches modified code elements
**Rejected:** Call-graph-based selection as primary layer — PyCG limitations (49% edge detection, 22% project failure rate) make it unsafe for Python.
**Reason:** NameRTS is the only research-validated Python-specific RTS technique with >99% safety. The bipartite graph approach handles Python's dynamic typing conservatively without requiring type inference.
**Reconsideration:** If build-time test execution tracing exceeds the 10-minute limit, use coverage data as a proxy for critical-function information (tests that executed a function are likely to call it).

### D28: Coverage Map as Primary Precision Layer
**Decision:** The coverage map (line-level or function-level) will serve as the primary precision layer for test selection, with import graph and name-based propagation providing supplementary safety.
**Research Basis:**
- Ekstazi (Gligoric et al., ISSTA 2015) demonstrates that dynamic dependency tracking is safe and effective (32% average time reduction on 615 Java revisions)
- TSE 2021 "Revisiting Test Impact Analysis in CI for Python" confirms hybrid static+dynamic approaches outperform either alone, with dynamic analysis providing the most precise dependency information
- Coverage directly records execution relationships — no static analysis approximation
**Layer Priority:**
1. Coverage map (most precise for executed code)
2. Import graph (catches module-level dependencies including code not in baseline coverage)
3. Name-based propagation (handles Python dynamic features conservatively)
4. Call graph (supplementary precision where static resolution succeeds)
**Rejected:** Import-graph-only or call-graph-only approaches — insufficient precision and safety for first-place contention.
**Reason:** Coverage is the gold standard for execution-based dependencies. It indirectly captures dynamic dispatch, decorators, and monkey-patching (if those mechanisms caused code to be executed in the baseline). The other layers catch dependencies that coverage misses.
**Reconsideration:** If build-time coverage recording fails, coverage layer is replaced by import+name-based fusion as the primary layer.

### D29: Hand-Crafted Risk Stratification Over Learned Models
**Decision:** Risk stratification will use simple hand-crafted heuristics based on commit features (files changed, lines changed, core module involvement, dynamic feature indicators) rather than machine learning models.
**Research Basis:**
- KG-AST (Yeung, arXiv:2611.06950): "richer features, tuning, and Poincaré embeddings did NOT improve results" — simple features achieved equivalent performance
- RWX rules prohibit patch-to-test lookup tables and sample-set-trained models
- The 300-second miss penalty makes conservative over-selection always preferable to risky precision
**Risk Levels:**
- LOW (1 file, <20 lines, non-core): no fallback
- MEDIUM (2–3 files, 20–100 lines, or core module): add all tests in changed modules
- HIGH (4+ files, 100+ lines, or infrastructure): add top 20% tests by duration
- CRITICAL (conftest.py, fixtures, core parser/expressions): add ALL tests
**Rejected:** Gradient-boosted risk model, neural network risk classifier, historical failure pattern mining — all either prohibited by rules or demonstrated not to improve results.
**Reason:** Simple heuristics are auditable, compliant, fast, and empirically validated. The KG-AST negative result on complex models is strong evidence that added complexity does not improve selection.
**Reconsideration:** If simple heuristics fail to achieve zero misses on sample commits, make fallback more aggressive (lower thresholds for all risk levels).

### D30: Dynamic Worker Count Selection with Greedy LPT Bin-Packing
**Decision:** Worker scheduling will use greedy largest-first (Longest Processing Time first) bin-packing with per-commit dynamic worker count selection (trying w=1 to min(8, num_selected_tests) and picking the minimum cost).
**Research Basis:**
- ISSTA 2024 LRTS (Cheng et al.): "prioritizing faster tests that recently failed performed best, outperforming sophisticated techniques" — simple heuristics win
- Bin-packing theory: LPT provides 11/9-approximation guarantee (Graham, 1969)
- Break-even analysis: for d=100ms average test duration, parallelism only helps when >40 tests are selected
**Expected Behavior:**
- Most commits (10–30 selected tests): 1 worker is optimal
- Large selections (40+ tests): 2 workers may be optimal
- Very large selections (80+ tests): 3 workers may be optimal
- 4+ workers almost never optimal given 2000ms penalty
**Rejected:** Fixed 3-worker strategy, genetic algorithm scheduling, simulated annealing for worker assignment, machine-learned worker count prediction.
**Reason:** The 2000ms per-worker penalty is large relative to test durations. Mathematical analysis shows dynamic selection saves 20–60s total across 30 commits with negligible CPU cost. Complex scheduling algorithms add overhead without meaningful benefit for small problem instances.
**Reconsideration:** If actual test duration distribution is highly skewed (some tests > 1000ms), the break-even thresholds change. Recalibrate after inspecting tests.json.

### D31: Program Slicing Excluded from Architecture
**Decision:** Program slicing will NOT be implemented in the RWX selector.
**Research Basis:**
- Program slicing requires complex whole-program control-flow and data-flow analysis
- Python's dynamic features (eval, dynamic dispatch, decorators) make static slicing incomplete
- Slicing complexity is O(n³) for whole-program analysis — exceeds the 10-minute build budget
- No major Python RTS technique uses slicing as its primary mechanism
- Coverage map + name-based propagation provide equivalent precision for RWX's needs
**Rejected:** Static program slicing, dynamic program slicing, backward/forward slicing for change impact analysis.
**Reason:** The engineering cost is high, the build-time budget is tight, and the precision gain over coverage + name-based fusion is marginal. The time is better spent on layer fusion optimization and risk stratification calibration.
**Reconsideration:** Only if all other layers combined fail to achieve >85% recall on sample commits — then investigate lightweight slicing as a supplementary layer.

### D32: Test Prioritization Excluded from Selector
**Decision:** The selector will not include a test prioritization component. Tests within each worker will be output in deterministic order (sorted by test number for consistency).
**Research Basis:**
- ISSTA 2024 LRTS evaluates 59 TCP techniques but TCP optimizes early fault detection, not total execution cost
- RWX scoring function has no component for "time to first failure" or "fault detection rate"
- The score depends only on: max worker load + worker overhead + miss penalty
- Test ordering within a worker does not affect any scoring component
**Rejected:** All test prioritization techniques (total-based, additional-based, history-based, search-based, ML-based).
**Reason:** TCP is irrelevant to the RWX scoring model. Adding prioritization logic would increase selector complexity and CPU time without score benefit. Worker scheduling (bin-packing) is the relevant optimization, not test ordering.
**Reconsideration:** None — the scoring model explicitly does not reward prioritization.

### D33: Call Graph as Supplementary Layer Only (Not Primary)
**Decision:** The call graph layer will be used as a supplementary selection mechanism, not as a primary layer. It will be included in the union but never relied upon as the sole selector for any commit.
**Research Basis:**
- PyCG (Salis et al., ICSE 2021) detects only 49% of call edges vs DynaPyt at runtime (per Bouzenia et al. 2024)
- PyCG fails on 11 of 50 real-world Python projects (22% failure rate)
- NameRTS was specifically designed to AVOID call-graph-based selection for Python
- RWX miss penalty (300s) makes any incomplete layer catastrophically risky as a primary selector
**Layer Role:**
- Primary: coverage map, import graph, name-based propagation
- Supplementary: call graph (adds precision where edges are detected)
- The union ensures call graph incompleteness does not cause misses
**Rejected:** Call-graph-only selection, call-graph-as-primary-layer strategies.
**Reason:** Call graph incompleteness for Python is a demonstrated fact, not a theoretical concern. Using it as supplementary only provides precision benefits without safety risks.
**Reconsideration:** If call graph marginal contribution experiment (E9) shows < 2% additional recall, the call graph layer may be omitted entirely to reduce build complexity.

### D34: Independent Implementation of All Algorithms (Clean MIT)
**Decision:** All selector algorithms will be implemented independently from research repositories. Research papers provide algorithmic understanding; no research repository code will be directly copied.
**Research Basis:**
- NameRTS repository: Apache 2.0 license (compatible with MIT but requires attribution)
- Ekstazi repository: Apache 2.0 license
- PyCG repository: license unclear
- Buildathon requires MIT licensing of competition work
**Compliance Rationale:**
- Independent implementation avoids license mixing and attribution complexity
- Mathematical algorithms (name-based propagation, bin-packing, graph reachability) are not copyrightable
- The actual code will use only Python standard library modules
- All research findings will be cited in comments and README for intellectual honesty
**Rejected:** Direct copying of NameRTS parser.py, namebdp.py, import_collector.py, or any other research repository code.
**Reason:** Clean-room implementation ensures full MIT compliance, auditable codebase, and no intellectual property risk. The algorithms are sufficiently described in the papers to enable independent implementation.
**Reconsideration:** None — this is a non-negotiable compliance decision.

### D35: Function-Level Coverage as Default; Line-Level as Fallback
**Decision:** Function-level coverage will be the default coverage granularity. Line-level coverage will be built and compared; if line-level recall is > 5% better, it will be used instead.
**Research Basis:**
- Function-level coverage maps are ~10x smaller than line-level (~200–800 KB vs 2–10 MB)
- Function-level is faster to record and process
- For Python, most test-relevant changes affect entire functions rather than specific lines
- Build-time budget (10 minutes) may be tight for line-level recording
**Decision Criteria:**
- If line-level recall >= function-level recall + 5%: use line-level
- If line-level recall < function-level recall + 5%: use function-level
- If line-level build fails or exceeds time: use function-level
**Rejected:** Always line-level (build risk), always function-level (may miss precision opportunities).
**Reason:** The 5% threshold balances precision gain against build time, map size, and runtime loading speed. If line-level provides marginal benefit, the simpler function-level approach is preferred.
**Reconsideration:** After E8 experiment results.

### D36: Core Module Fallback Rule — Mandatory for First Place
**Decision:** Any patch that modifies sqlglot/parser.py, sqlglot/expressions.py, sqlglot/optimizer/ core files, or test infrastructure (conftest.py, fixtures) will trigger a HIGH or CRITICAL risk fallback, selecting all tests in affected modules or the full test suite.
**Research Basis:**
- sqlglot's parser and expressions modules are central to all SQL parsing functionality
- NameRTS paper notes that changes to widely-used names trigger large dependency cascades
- The 300-second miss penalty for a core-module miss makes conservative fallback mathematically justified
- Current best score (136.1s) suggests competitors are already using aggressive safety measures
**Fallback Rules:**
- parser.py or expressions.py changed: CRITICAL — select ALL tests
- optimizer/ directory changed: HIGH — select all tests that import optimizer modules + coverage lookup
- conftest.py or fixtures changed: CRITICAL — select ALL tests
- dialect base module changed: HIGH — select all dialect tests + coverage lookup
**Rejected:** Treating core module changes the same as peripheral module changes — the risk asymmetry is too large.
**Reason:** A single miss on a core module change costs 300 seconds — more than double the current best score. Over-selecting for core module changes costs at most a few seconds per test. The expected value of conservative fallback is overwhelmingly positive.
**Reconsideration:** After E5 (risk calibration) experiment — thresholds may be adjusted based on empirical data.

## P06 — AGENTIC ECOSYSTEM, HARNESS ENGINEERING & AUTONOMOUS DEVELOPMENT ARCHITECTURE

**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

### D43: Claude Code as Primary Agentic Harness
**Decision:** Claude Code is the primary agentic harness for Phase 2 implementation.
**Rationale:** Direct filesystem access, bash execution, and git integration make it the most capable tool for building, testing, and submitting the RWX solution. No other tool matches its combination of capabilities for this specific task.
**Confidence:** HIGH
**Risk:** Tool unavailability during competition. Mitigation: fallback to manual execution via shell commands.

### D44: Seven-Agent Hierarchy
**Decision:** Seven specialized agents (A1-A7) with distinct responsibilities and permission levels.
**Rationale:** Separation of concerns prevents any single agent from being overwhelmed. Each agent has a narrow scope and clear deliverables. The hierarchy ensures quality control (A2), implementation (A4), debugging (A5), orchestration (A6), and system management (A7).
**Confidence:** HIGH
**Risk:** Coordination overhead in a single-instance conversation. Mitigation: simulate roles through structured prompts and dossier updates.

### D45: Eight Activated Skills
**Decision:** Eight skills are activated for Phase 2: capability-onboarding, html, learning-tutor, pdf, pptx, read-attached-file, deep-research, and data-analysis.
**Rationale:** These cover all required capabilities: onboarding, document generation, tutoring, PDF handling, presentation creation, file reading, research, and data analysis. The skill system ensures consistent, high-quality output for each task type.
**Confidence:** HIGH
**Risk:** Skill unavailability or incorrect activation. Mitigation: explicit skill activation in every prompt.

### D46: Tiered Memory Architecture
**Decision:** Four-tier memory architecture (ephemeral, working, durable, persistent) with explicit handoff protocols.
**Rationale:** Context window limitations require careful memory management. The dossier serves as persistent memory. Working memory holds current task state. Ephemeral memory handles temporary computations.
**Confidence:** HIGH
**Risk:** Context compaction loses critical state. Mitigation: all critical state written to dossier files before compaction.

### D47: Deterministic Control Plane
**Decision:** All agentic operations are deterministic with explicit scheduling, fault tolerance, and state management.
**Rationale:** Non-deterministic behavior could lead to inconsistent results, wasted time, and submission failures. The control plane ensures that every action is repeatable and auditable.
**Confidence:** HIGH
**Risk:** Overhead of deterministic scheduling. Mitigation: lightweight task queue with explicit priorities.

### D48: Task Dependency Graph and Critical Path
**Decision:** Phase 2 development follows a DAG of 30 tasks with explicit dependencies and a 3-hour critical path to first submission.
**Rationale:** Without a dependency graph, the team risks working on low-priority tasks while critical path tasks are delayed. The graph ensures that foundation work (map building) precedes implementation, which precedes submission.
**Confidence:** HIGH
**Risk:** Tasks take longer than estimated. Mitigation: parallel execution of independent branches and explicit go/no-go gates.

### D49: Security and Permission Model
**Decision:** Five permission levels (L0-L4) with explicit code review checklist and threat model.
**Rationale:** Competition integrity requires preventing prohibited techniques (patch-to-test lookup tables, ML on samples). The permission model ensures that no agent can accidentally violate rules.
**Confidence:** HIGH
**Risk:** Permission model adds bureaucracy. Mitigation: lightweight checklist reviewed before every submission.

### D50: Phase 2 Operating Blueprint
**Decision:** Phase 2 operates in two modes: Build and Experiment (Hours 0-7) and Submit and Iterate (Hours 7-35).
**Rationale:** The first 7 hours are critical for building a working selector and making the first submission. After that, the focus shifts to iterative improvement based on leaderboard feedback.
**Confidence:** HIGH
**Risk:** First submission scores poorly and demoralises the team. Mitigation: backup architectures ensure a working submission even if the preferred architecture fails.

---

## P07 — RWX WINNING TECHNICAL HYPOTHESES & ALGORITHMIC ARCHITECTURE DESIGN

**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

### D51: Preferred Architecture is D + E + F
**Decision:** The winning architecture is D (Hybrid Coverage-Graph Selection) + E (Uncertainty-Aware Fallback) + F (Dynamic Worker Scheduling).
**Rationale:** This combination scored 8.55/10 on the weighted scorecard, the highest of all evaluated architectures. Each component addresses a distinct scoring dimension: D minimises makespan through precision, E prevents the 300-second miss penalty, and F minimises the 2000ms-per-worker penalty.
**Confidence:** HIGH
**Risk:** Over-engineering. Mitigation: experiments will validate which layers are worth keeping.

### D52: Coverage Map Is Primary Precision Layer
**Decision:** Function-level coverage from baseline test suite execution is the primary precision layer.
**Rationale:** Coverage directly records which tests executed which code, making it the most precise single layer. The Ekstazi principle (dynamic dependency tracking) supports this decision.
**Confidence:** HIGH
**Risk:** Coverage build may exceed 10-minute limit. Mitigation: pre-build maps locally, use function-level granularity, parallelise test execution.

### D53: NameRTS Graph Is Core Python-Specific Safety Layer
**Decision:** The NameRTS-inspired bipartite name graph is the core Python-specific safety layer, handling dynamic features that coverage and import graphs miss.
**Rationale:** NameRTS achieved 99.6% safety on 500 Python commits. It avoids the 49% call-graph incompleteness problem by using name propagation instead of call-graph construction.
**Confidence:** HIGH
**Risk:** Pruning without multi-revision traces may degrade performance. Mitigation: use baseline execution traces as proxy; calibrate pruning via E6.

### D54: Uncertainty-Aware Fallback Is Non-Negotiable
**Decision:** The tiered confidence system with conservative fallback is mandatory for all submissions.
**Rationale:** Mathematical proof: one miss costs 300,000ms. Over-selecting 50 tests costs 5,000ms. The break-even probability is 0.17%. Even a 0.2% chance of an undetected dependency justifies conservative fallback.
**Confidence:** ABSOLUTE
**Risk:** Over-conservative thresholds inflate score. Mitigation: calibrate on sample set with cross-validation.

### D55: Dynamic Worker Selection Saves 60-100 Seconds
**Decision:** Greedy LPT bin-packing with per-commit dynamic worker count selection is the scheduling strategy.
**Rationale:** Graham's 11/9 bound proves LPT is near-optimal. For typical test sets (10-60 tests at 50-200ms), 1 worker is almost always optimal. The 2000ms worker penalty is large relative to test durations.
**Confidence:** HIGH
**Risk:** Real test durations may differ from estimates. Mitigation: use actual durations from tests.json.

### D56: Call Graph Is Supplementary Only
**Decision:** The call graph layer (Architecture B) is supplementary and may be dropped if experiments show marginal value < 2%.
**Rationale:** PyCG detected only 49% of call edges for Python. Call graphs are fundamentally incomplete for dynamic languages. The NameRTS graph subsumes much of the value.
**Confidence:** MEDIUM-HIGH
**Risk:** Dropping call graph may miss 2-5% of dependencies. Mitigation: E9 will measure marginal contribution before dropping.

### D57: Function-Level Coverage Is Default Granularity
**Decision:** Function-level coverage is the default granularity. Line-level coverage will only be used if E8 shows > 5% recall gap.
**Rationale:** Function-level is ~10x smaller than line-level, faster to build, and faster to load. The 5% threshold balances precision against build/runtime overhead.
**Confidence:** MEDIUM-HIGH
**Risk:** Line-specific dependencies matter for sqlglot. Mitigation: E8 will validate before final decision.

### D58: Three Backup Architectures Defined
**Decision:** Three backup architectures are defined: A+E+F (simplified), C+F (NameRTS-only), and All Tests + 1 Worker (emergency).
**Rationale:** The preferred architecture may fail due to build timeout, implementation complexity, or unexpected misses. Having predefined backups ensures a working submission regardless of obstacles.
**Confidence:** HIGH
**Risk:** Team may waste time optimising backups instead of the primary architecture. Mitigation: backups are only activated on explicit go/no-go failure.

### D59: Twelve Phase 2 Experiments Defined
**Decision:** Twelve experiments (E1-E12) with explicit hypotheses, methods, controls, and go/no-go criteria are the validation framework.
**Rationale:** Without experiments, architectural decisions are based on intuition rather than evidence. Each experiment validates a critical hypothesis before implementation proceeds.
**Confidence:** HIGH
**Risk:** Experiments take time away from implementation. Mitigation: experiments are designed to be fast (1-4 hours each) and run in parallel where possible.

### D60: Red Team Identified 11 Failure Scenarios
**Decision:** 11 failure scenarios (5 catastrophic, 6 high-impact) have been identified with mitigations and contingencies.
**Rationale:** Proactive failure analysis prevents surprises during Phase 2. Each scenario has a detection method and a contingency plan.
**Confidence:** HIGH
**Risk:** Unknown failure scenarios exist. Mitigation: synthetic patch testing (E10) and continuous monitoring during Phase 2.
