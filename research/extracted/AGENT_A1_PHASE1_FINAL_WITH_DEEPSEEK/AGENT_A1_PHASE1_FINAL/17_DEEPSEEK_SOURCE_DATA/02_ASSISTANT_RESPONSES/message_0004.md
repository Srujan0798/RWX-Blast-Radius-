**EXECUTIVE RECOMMENDATION: SELECT RWX — BLAST RADIUS AS PRIMARY TRACK. SHOPPING SESSIONS AS BACKUP. MECH ROYALE IS NOT RECOMMENDED FOR A FIRST-PLACE PATH UNDER CURRENT EVIDENCE.**

The decisive factors are **generalization risk to the unseen final** and **the ability to convert our seven strategic modes into a measurable score advantage**. Blast Radius has the most contract-like scoring surface: every missed commit carries a fixed 300-second penalty, the baseline is fully reproducible, and the rule set explicitly permits the construction of coverage, import, and fixture maps from the pinned sqlglot commit. That makes the problem an **engineering optimization problem with a safety constraint**, not a speculative AI problem. Shopping Sessions is a close second because the baseline (172 s) and final cap (3 minutes) define a clear performance target, but exact correctness across 36 edge-case fixtures introduces a binary failure mode that can eliminate a fast pipeline entirely. Mech Royale has the highest variance: a 50 ms decision deadline, survival-based placement scoring, and hidden practice seeds mean that a policy which looks strong locally can collapse against the coordinated house-bot squad in the final. Without evidence of a trainable policy that generalizes under those conditions within the remaining time, Mech Royale is a poor first-place bet.

---

## 1. THREE-TRACK COMPARISON (VERIFIED VS. ESTIMATED)

| Dimension | RWX — Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| **Metric** | Simulated CI seconds, lower is better | Container run time in seconds, lower is better | Mean placement points, higher is better |
| **Baseline** | 1,614.1 s (starter: run every test, 3 workers) | 172.00 s (PySpark local mode) | 1.15 (starter Python bot) |
| **Penalty structure** | 300 s per missed commit; CPU seconds added; worker overhead | Wrong table or crash = no score; final run over 3 min = no final score | Dying early yields near-zero points; placement is everything |
| **Generalization surface** | Unseen commits, including “kinds of change not in practice” | About 60 million new events made after submissions close | New seeds; coordinated house bots with shared vision |
| **Runtime constraints** | 2 cores, 4 GB RAM, 3 min batch (4.5 min final) | 8 vCPUs, 24 GB RAM, 3 min final cap | 1 CPU, 512 MB RAM, 50 ms per decision |
| **Our leverage** | Static analysis, graph engineering, conservative selection, scheduling | Union-find, columnar execution, memory optimization, parallel parsing | Real-time control, survival heuristics, opponent modeling |
| **Verified leaderboard?** | **No public leaderboard accessible** at retrieval time (2026-11-21). Only practice-board existence confirmed; practice carries no prize. | **No public leaderboard accessible** at retrieval time. | **No public leaderboard accessible** at retrieval time. |

**Evidence classification:** The metric definitions, baselines, penalties, and runtime limits are **verified from the official track pages**. The absence of a public leaderboard is also **verified** (repeated searches returned no joinbuilders.org leaderboard results). Any statement about competitor count or current standings would be a hypothesis and is therefore excluded from the scoring below.

---

## 2. WEIGHTED SCORECARD

Scores are 1–10. Weights follow Section 8 of the protocol. **Scores reflect evidence, not optimism.**

| Criterion | Weight | Blast Radius | Shopping Sessions | Mech Royale | Evidence / Confidence |
|---|---|---|---|---|---|
| Credible first-place path relative to current competition | 25% | **8** (High) | **7** (Medium-High) | **4** (Low-Medium) | Blast Radius: clear safety constraint + reproducible baseline; conservative selector can beat “run all” without guessing. Shopping: performance target is clear, but exactness risk is binary. Mech: hidden seeds + coordinated house bots create high variance; no evidence of a reliable policy. |
| Time to a valid and competitive solution | 20% | **8** (High) | **6** (Medium) | **5** (Medium) | Blast Radius starter already scores 1,614.1 s; a dependency/coverage selector can be built and tested on 30 sample commits quickly. Shopping requires implementing all rules correctly before optimizing. Mech requires conformance, navigation, combat, and survival tuning within 50 ms. |
| Generalization to final unseen evaluation | 20% | **8** (High) | **6** (Medium) | **3** (Low) | Blast Radius: maps built from the pinned commit are explicitly allowed and should transfer to unseen patches of similar kinds. Shopping: new 60M-event dataset may expose parsing/edge-case gaps. Mech: new seeds and opponent behaviors are a major unknown. |
| Direct usefulness of our seven modes | 15% | **9** (Very High) | **7** (High) | **5** (Medium) | Council of Kangs: strong for comparing TIA algorithms. Graph engineering: native fit (code/test dependency graphs). Research integration: mature TIA literature. Skills: relevant regression-testing skills exist. Harness: deterministic evaluation loop. Shopping benefits from union-find and columnar research but less from adversarial model council. Mech benefits least from graph engineering and paper integration within the timebox. |
| Hardware and runtime feasibility | 10% | **8** (High) | **7** (Medium-High) | **6** (Medium) | Blast Radius: 2 CPU / 4 GB is restrictive but sufficient for static analysis. Shopping: 8 vCPU / 24 GB is generous; main risk is 3-minute final cap. Mech: 512 MB / 1 CPU is tight for any learned model; pure heuristic policy is safer. |
| Long-term technical value | 10% | **7** (High) | **8** (High) | **6** (Medium) | TIA and conservative test selection are durable engineering capabilities. Identity resolution and columnar pipeline design are broadly valuable. Game AI is valuable but narrower. |
| **Weighted total** | **100%** | **80.5** | **68.5** | **47.5** | **Blast Radius leads by 12 points.** |

**Confidence:** Scores for Blast Radius and Shopping Sessions are based on **verified rule pages**. Mech Royale’s low generalization score is a conservative estimate because no public evidence of a strong learned policy under 50 ms / 512 MB constraints was found.

---

## 3. PRIMARY AND BACKUP SELECTION

**Primary: RWX — Blast Radius.**
**Backup: Databricks — Shopping Sessions.**
**Not selected: Builders — Mech Royale.**

**Switch conditions:**
- Switch from Blast Radius to Shopping Sessions **only if** the Blast Radius proof-of-work shows that a conservative selector cannot beat the 1,614.1 s baseline by a meaningful margin (e.g., less than 10% improvement) **and** a minimal Shopping Sessions pipeline passes all 36 fixtures within 60 s on the 1M dev set.
- Do **not** switch to Mech Royale unless we have a working bot that passes `check/check.py` and scores above **2.0** on practice within the first 48 hours, **and** a council review concludes the policy is robust to new seeds.

**Strongest argument against Blast Radius:** The 300-second missed-commit penalty creates an asymmetric risk. A selector that is too aggressive can lose more time than it saves. The safe fallback is to run all tests, which reproduces the baseline but cannot win. The winning solution must be **precisely conservative**: it must include every test that could plausibly fail, while excluding tests that are provably unrelated. The evidence that this is achievable comes from the rule allowing coverage and import maps from the pinned commit, but the risk is that unseen patches contain dependency patterns not captured by those maps.

---

## 4. WINNING TECHNICAL HYPOTHESIS PER TRACK

### Blast Radius — “Conservative Graph Selector with Risk-Tiered Fallback”

**Core idea:** Build a **multi-source dependency graph** from the pinned sqlglot commit:
1. **AST-level changed-symbol extraction** from each patch.
2. **Import graph** and **fixture map** from sqlglot’s test suite.
3. **Per-test coverage map** built during the build step (allowed, but charged in CPU seconds).
4. **Risk-tiered selection:** 
   - **Tier 1 (high confidence):** tests covering changed symbols and their transitive dependencies.
   - **Tier 2 (medium confidence):** tests in files that import changed modules or use changed fixtures.
   - **Tier 3 (conservative fallback):** if the patch touches a symbol with no coverage entry, select a conservative superset (e.g., all tests in the same module or all tests that previously failed on similar change types).

**Scheduling:** Distribute selected tests across up to 8 workers to minimize the busiest worker’s recorded time. Use recorded runtimes from `tests.json` for bin-packing. Running nothing is correct only when the patch is a pure comment/no-op change; the rules warn that “a change that only adds a comment is not promised to be harmless”, so the selector must treat even comment-only patches conservatively unless there is strong evidence.

**Why this can win:** The baseline runs every test, costing 1,614.1 s. A selector that includes only the impacted tests can reduce the busiest worker’s time substantially while avoiding the 300 s penalty. The key is **not missing any failing test**. The graph approach is supported by established TIA practice: dependency graphs and coverage maps are the standard mechanisms for regression test selection. The rule explicitly permits maps built from the pinned commit, so this is compliant.

**Generalization risk:** Medium. Unseen patches may include new kinds of change. The fallback tier mitigates this by expanding coverage when the graph is incomplete.

### Shopping Sessions — “DuckDB/Polars Hybrid with Union-Find Identity Resolution”

**Core idea:**
1. **Strict CSV parsing** with a custom parser or DuckDB’s `read_csv` with explicit schema and error handling.
2. **Deduplication** before identity resolution.
3. **Union-find (disjoint-set) identity resolution** over the linked-ID file. This is the textbook algorithm for transitive closure in identity graphs.
4. **Sessionization** with deterministic windowing and late-event handling.
5. **Attribution and campaign assistance** using window functions or columnar joins.
6. **Write two Parquet tables** exactly as specified.

**Engine choice:** DuckDB is favored for join-heavy workloads; benchmarks show DuckDB is more than twice as fast as Polars on joins in some workloads. Polars is strong for many-groups aggregation and lazy CSV scanning. A hybrid approach—DuckDB for joins and identity resolution, Polars for parsing and aggregation—is technically possible but adds integration cost. For a first correct pipeline, **DuckDB alone** is the simpler choice. For maximum speed, a Rust or C++ implementation of the hot path could be considered, but the 3-minute final cap makes a well-optimized DuckDB pipeline viable.

**Correctness gate:** The 36 edge-case fixtures and the 1M-event dev answer must pass before any performance optimization. A fast but wrong pipeline scores nothing.

**Generalization risk:** Medium-High. The final dataset is three times larger and may contain parsing edge cases not present in the dev set. The pipeline must be tested on generated datasets of increasing size using the provided generator.

### Mech Royale — “Survival-First Heuristic Policy with Zone Awareness”

**Core idea:**
1. **Survival-first utility function:** placement points dominate kills. Avoid early fights unless the expected value is strongly positive.
2. **Zone-edge hugging:** stay near the safe zone boundary to minimize exposure from multiple directions.
3. **Opportunistic looting:** collect power cubes and weapons only when the path is low-risk.
4. **Target selection:** prioritize threats that are already engaged or low-health; avoid the house-bot squad’s hunting pattern.
5. **Deterministic, low-latency policy:** use a finite-state machine or behavior tree that runs well within 50 ms on 1 CPU / 512 MB. Avoid any learned model that requires more than a few milliseconds of inference.

**Why it is not recommended:** The practice environment uses 15 coordinated house bots that share vision and hunt the weakest first. A survival policy that works against independent bots may fail against a squad. Without extensive practice against the house-bot squad and evidence of robustness to new seeds, the expected placement is highly uncertain. The 50 ms / 512 MB constraint also rules out most deep reinforcement learning approaches that would require GPU inference or large models. A heuristic policy is feasible, but the evidence that it can reach first place is weak.

---

## 5. RESEARCH-PAPER SHORTLIST

| Paper / Source | Relevant Problem | Technique | Expected Effect | Implementation Cost | Validation Method |
|---|---|---|---|---|---|
| **Test Impact Analysis (Microsoft)** | Selecting tests for code changes | Incremental test selection using dependency and coverage data | Directly applicable to Blast Radius; reduces test time while maintaining safety | Low–Medium | Reproduce on 30 sample commits; compare missed commits and total cost |
| **Fowler / Azure TIA: call-graph-based selection** | Regression test selection | Call-graph intersection with diff | Provides theoretical basis for conservative selector | Low | Implement graph intersection; measure precision/recall on sample |
| **Union-Find for Online User Tracking** | Identity resolution | Union-find for transitive closure of user aliases | Core algorithm for Shopping Sessions | Low | Test on linked-ID fixtures; verify connected components against dev answer |
| **DuckDB vs. Polars benchmarks (2026)** | Columnar execution performance | Join and aggregation benchmarks | Informs engine choice for Shopping Sessions | Low (informational) | Run local benchmarks on 1M-event dev set |
| **Robocode / Tank Royale movement and radar strategies** | Real-time bot navigation | Spinning radar, corner arc, movement constraints | Applicable heuristics for Mech Royale | Low | Integrate into starter bot and measure placement on practice |

**No paper was found that provides a directly implementable winning policy for Mech Royale under the exact 50 ms / 512 MB constraints.** This absence is itself evidence of higher generalization risk.

---

## 6. THIRTY-SKILL RELEVANCE MATRIX (SELECTED)

| Skill / Repository | Capability | Relevance to Blast Radius | Relevance to Shopping | Relevance to Mech | Decision |
|---|---|---|---|---|---|
| **Superpowers** | Agent orchestration | High: council and delegation | Medium | Low | **Activate** for council and workstream coordination |
| **ECC** | Engineering context | Medium: code understanding | Medium | Low | **Activate** for repository context |
| **Karpathy Skills** | Coding patterns | Medium | Medium | Low | **Adapt** for implementation review |
| **REA** | Research | High: TIA literature | Medium: identity resolution | Low | **Activate** for paper shortlist |
| **Graphify** | Graph construction | High: code/test dependency graphs | Medium: identity graph | Low | **Activate** |
| **Agent Reach** | Research retrieval | High | Medium | Low | **Activate** |
| **Understand Anything** | Code comprehension | High: sqlglot AST | Medium | Low | **Activate** |
| **gstack** | Large project context | Medium | Medium | Low | **Adapt** if repo size grows |
| **Claude-Mem** | Persistent memory | Medium: decision ledger | Medium | Low | **Activate** for PROJECT_STATE |
| **BMAD Method** | Agent workflow | Medium | Medium | Low | **Adapt** for task graph |
| **UI UX Pro Max / Taste / Archify** | Design / visualization | Low | Low | Low | **Ignore** |
| **PPT Master / Diagram Design** | Presentation | Low | Low | Low | **Ignore** unless final pitch requires |
| **Humanizer / Marketing Skills** | Writing | Low | Low | Low | **Ignore** |

**Decision rule:** Activate only skills that directly reduce time-to-evidence on the chosen track. Do **not** install the full 30-skill ecosystem; it would create coordination overhead without score impact.

---

## 7. HARNESS EVALUATION (MODE 5)

**Selected architecture: Minimal evidence-producing loop.**

| Harness / Runtime | Transferable Idea | Decision |
|---|---|---|
| **Claude Code / agent tooling** | Subagent delegation, tool calling, context management | **Adapt** the delegation pattern: senior architect ↔ specialist ↔ execution worker |
| **Hermes Agent** | Persistent memory and skills management | **Adapt** memory for DECISION_LEDGER and RESEARCH_LEDGER |
| **DeepSeek Harness** | Evaluation loops and retries | **Adopt** the evaluation-loop discipline: every iteration produces a benchmark number |
| **Grok Build / xAI CLI** | Permissions and execution isolation | **Adapt** for isolated branches and read-only evaluation |
| **Other frameworks** | Popularity is not a reason to install | **Ignore** unless a specific capability is missing |

**Target loop:**
`PLAN → DELEGATE → EXECUTE → TEST → OBSERVE → REVIEW → IMPROVE`

**Observability requirements:**
- Every benchmark run logs commit, dataset/seed, evaluator version, correctness, runtime, memory, and result.
- Every selector change logs the graph version and the selection rule used.
- No change enters the integration branch without a benchmark delta or a documented reason.

---

## 8. SEVEN-MODE ARCHITECTURE (CONCISE)

| Mode | Concrete Implementation for Blast Radius |
|---|---|
| **1. Council of Kangs** | Three independent model hypotheses: (A) coverage-first selector, (B) import-graph selector with conservative fallback, (C) risk-tiered hybrid. Each produces a selector; the council compares missed-commit counts on the 30 samples and selects the best hybrid. |
| **2. Hierarchical orchestration** | **Senior:** chief architect (track selection, scope), research lead (TIA papers), adversarial reviewer (red-team). **Specialist:** graph engineer (dependency graph), AST engineer (changed symbols), scheduler (worker bin-packing). **Execution:** implementation workers, test writers, benchmark operators. |
| **3. Research-paper integration** | Use Microsoft TIA and call-graph TIA as the theoretical basis. Implement a call-graph intersection and measure its precision/recall on the sample commits. Do not collect papers without an experiment. |
| **4. Skills** | Activate Graphify, Understand Anything, REA, Claude-Mem, Superpowers. Adapt ECC and Karpathy Skills. Ignore design and marketing skills. |
| **5. Harness** | Minimal loop with DECISION_LEDGER and BENCHMARK_LEDGER. No framework installation beyond what is needed for evidence production. |
| **6. Graph engineering** | Three graphs: AST symbol graph, import graph, test coverage graph. The selector is a graph intersection with a conservative expansion layer. |
| **7. Dual-layer integration** | **Development-time:** council, research, graph construction, benchmark loop. **Product-time:** the submitted Docker image contains only the selector, the precomputed maps, and the scheduler. No agent infrastructure is embedded in the final product. |

---

## 9. AGENT HIERARCHY AND TASK ASSIGNMENTS

| Role | Agent / Tier | Task | Acceptance Criteria |
|---|---|---|---|
| **Chief architect** | Senior (premium model) | Own track selection, resolve council disagreements, approve final submission commit | DECISION_LEDGER complete; no unverified change in integration branch |
| **Research lead** | Senior | Produce TIA shortlist; validate claims with experiments | Every paper has a reproducible experiment or is removed |
| **Adversarial reviewer** | Senior | Argue against the selector; find missed-commit scenarios | At least three red-team cases tested on sample commits |
| **Graph engineer** | Specialist | Build AST, import, and coverage graphs | Graphs reproducible from pinned commit; maps committed as plain files |
| **AST engineer** | Specialist | Extract changed symbols from patches | 100% of sample patches parsed without error |
| **Scheduler** | Specialist | Bin-pack selected tests across workers | Busiest-worker time minimized; no duplicate tests |
| **Implementation workers** | Execution | Write selector, Dockerfile, local scorer | Passes `make sample` and reproduces baseline |
| **Benchmark operator** | Execution | Run all 30 sample commits; log results | Benchmark ledger complete with missed commits and total cost |
| **Test writer** | Execution | Build adversarial patches (e.g., comment-only, multi-file, fixture changes) | Coverage of edge cases documented |

**Isolation:** Each workstream operates in its own branch or worktree. Only verified changes enter the integration branch.

---

## 10. FIRST PROOF-OF-WORK EXPERIMENT (BLAST RADIUS)

**Objective:** Determine whether a conservative graph selector can beat the 1,614.1 s baseline on the 30 sample commits without missing any failing test.

**Steps:**
1. Download `blast-radius-sample.tar.gz`; run `make sample` to reproduce the starter baseline.
2. Build the three maps:
   - AST symbol graph from the pinned sqlglot commit.
   - Import graph from sqlglot’s test files.
   - Per-test coverage map by running sqlglot’s tests once during the build (charged CPU time, but build-time only).
3. Implement **Selector A:** union of tests covering changed symbols and their one-hop dependents.
4. Implement **Selector B:** Selector A plus tests in files that import changed modules.
5. Implement **Selector C:** Selector B with a conservative fallback: if any changed symbol lacks coverage, add all tests in the same module.
6. Run all 30 sample commits with each selector. Record:
   - Busiest-worker test seconds.
   - Worker overhead (2 s per worker).
   - Number of missed commits (and which tests were missed).
   - Total simulated seconds (including 300 s penalties and CPU seconds).
7. **Success criterion:** Selector C achieves a total cost below **1,200 s** with **zero missed commits**. If Selector C misses any commit, inspect the missed test and expand the fallback.
8. **Go/no-go:** If no selector beats 1,200 s without misses, switch to Shopping Sessions proof-of-work.

**Why this is the smallest valid experiment:** It produces a real benchmark number on the exact scoring formula, not an architecture document. It can be completed within 48–72 hours.

---

## 11. EXECUTION AND SUBMISSION TIMELINE (HYPOTHETICAL, ASSUMING 2 WEEKS)

| Day | Milestone | Deliverable |
|---|---|---|
| **Day 1** | Reproduce baseline; build maps | Baseline score, graph files |
| **Day 2** | Implement Selector A; run samples | Benchmark ledger, missed commits |
| **Day 3** | Implement Selector B/C; red-team | Improved score, red-team report |
| **Day 4** | Council review; select final selector | Decision ledger |
| **Day 5** | Package Docker image; test limits | Local scorer pass under 2 CPU / 4 GB |
| **Day 6** | Practice submissions; monitor score | Best practice score |
| **Day 7–10** | Iterate on fallback and scheduling | Incremental benchmark improvements |
| **Day 11–12** | Freeze selector; final red-team | Red-team verdict |
| **Day 13** | Submit chosen commit | Public repo, Dockerfile |
| **Day 14** | Final validation | Reproducible build; no rule violations |

**Critical path:** The selector’s **fallback logic** is the highest-risk item. It must be tested against patches that touch symbols with no coverage entries.

---

## 12. RISKS AND FAILURE CONDITIONS

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Missed commit due to incomplete graph** | Medium | 300 s penalty per miss; could lose first place | Conservative fallback tier; red-team with adversarial patches; periodic full-suite audit on sample |
| **CPU time charged for map construction** | Medium | Reduces score advantage | Build maps during Docker build, not at runtime; commit maps as plain files if allowed; minimize runtime test execution |
| **Rule violation (patch-to-test lookup)** | Low if disciplined | Disqualification | No lookup table from patch to failing tests; only graphs from pinned commit; document compliance in repo |
| **Unseen patch type not covered by fallback** | Medium | Missed commit | Analyze sample patches for change types; add type-specific fallback (e.g., multi-file, fixture-only, import changes) |
| **Build time exceeds 10 minutes** | Low–Medium | Rejected build | Precompute maps; avoid running full test suite during build if possible; test build time early |
| **Final scoring variance** | Low | Small score difference | Middle of 3 runs is used; tie-break favors earlier submission; submit early and often |

**Kill criteria:** If by Day 4 the best selector misses more than **two** sample commits or scores above **1,500 s**, switch to Shopping Sessions.

---

## 13. RED-TEAM VERDICT

**The strongest argument against Blast Radius is the missed-commit penalty.** A conservative selector that runs all tests reproduces the baseline and cannot win. An aggressive selector risks the 300 s penalty. The winning solution must be **precisely conservative**, and the evidence that this is achievable is the rule allowing maps from the pinned commit. However, the rule also states that the final includes “kinds of change not in practice”. If the unseen patches include dependency patterns that the coverage/import graphs do not capture, the fallback may not be sufficient.

**Counter-argument:** The same risk exists for every team. The team that wins will be the one whose fallback is **empirically validated** on the most diverse set of synthetic patches. Our seven modes are strongest here: the council can generate adversarial patches, the research lead can identify known TIA failure modes, and the graph engineer can extend the graph to cover them. Shopping Sessions has a **binary correctness risk** that is harder to mitigate with agent intelligence; Mech Royale has a **policy generalization risk** that is harder to measure before the final.

**Red-team verdict:** **Blast Radius remains the primary selection, but the proof-of-work gate is mandatory.** Do not begin full-scale development until Selector C demonstrates zero missed commits and a meaningful score improvement on the 30 samples. If that gate fails, switch to Shopping Sessions immediately.

---

## FINAL DIRECTIVE

The deciding metric is the final official score. Blast Radius offers the clearest path to a score improvement that is **measurable, reproducible, and defensible**. Shopping Sessions is the backup because its correctness gate is binary but its performance target is unambiguous. Mech Royale is excluded because the evidence of a robust, generalizing policy under 50 ms / 512 MB is insufficient. The seven modes are not decoration; they are the mechanism for building a conservative selector that survives the unseen final. **Proceed to the Blast Radius proof-of-work gate.**