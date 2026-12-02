
# PHASE 3 MASTER DIRECTIVE
# RWX — BLAST RADIUS
## ROOT-CAUSE REVERSE ENGINEERING, COMPETITIVE INTELLIGENCE, RADICAL ALGORITHM EXPLORATION, IMPLEMENTATION, HYBRID SYNTHESIS AND HARNESS EVOLUTION

**RECIPIENT:** Local Main / Boss Agent  
**AUTHORITY:** Main Agent — Architecture, Coordination, Integration and Final Verification  
**MISSION:** Discover why our current approach is not reaching the 70–100-second performance range, identify the actual causes of the gap, develop fundamentally different solutions, implement and benchmark competing approaches, synthesize the strongest components, and evolve the development harness using the existing South project.

---

# 0. READ THIS FIRST — THE ACTUAL PROBLEM

I want you to understand the entire concern before starting.

We have already invested substantial time in Phase 1 and Phase 2. We have researched the competition, studied papers, investigated algorithms, designed architectures, built implementation strategies, conducted experiments and established workflows.

But the central question remains:

**WHY ARE WE NOT REACHING 70, 80, 90 OR 100 SECONDS?**

Why are other competitors reaching that performance level while we are not?

What are they doing differently? What fundamental insight, algorithm, implementation strategy, optimization, experimental methodology or engineering advantage are we missing?

What is the actual bottleneck in our approach?

Is it our understanding of the problem? Our assumptions? Our test-selection algorithm? Our dependency analysis? Our safety strategy? Our worker scheduling? Our CPU overhead? Our implementation? Our experimental process? Our architecture? Our development harness? Or a combination of several of these?

I do not want another conventional round of small optimizations.

I do not want another report that lists familiar techniques, recommends minor improvements, produces a new architecture document and stops.

I do not want agents spending hours generating theoretical possibilities without implementing and testing them.

I do not want us repeatedly changing architecture without establishing which changes actually improve the official score.

I do not want an agent to declare that a target is impossible merely because its initial approach failed.

**I want the root cause. I want the actual engineering gap. I want to dismantle the problem, discover what we are missing, and attack it from fundamentally different directions.**

The objective is not to defend our previous work. The objective is to find where it is insufficient, replace what is weak, preserve what is valuable, and develop something demonstrably better.

Think beyond the conventional implementation path.

Research beyond the familiar papers.

Investigate techniques that have not yet become popular in this particular competition.

Study what excellent competitors are actually achieving, not merely what they claim to be doing.

Discover the underlying principles that explain their results.

Build competing implementations, run controlled experiments, combine successful techniques, and continue improving the strongest result.

The desired performance range is approximately 70–100 seconds or better, subject to the actual official scoring system and benchmark. This is an aggressive engineering target, not a guaranteed result.

**Do not confuse activity with progress. Progress means verified improvement in the actual competition score.**

---

# 1. PHASE 3 IS A NEW INVESTIGATION — NOT A REPETITION OF PHASE 1 OR PHASE 2

Phase 1 and Phase 2 are existing foundations.

Your first responsibility is to inspect them completely.

Local project:

`/Users/srujansai/Desktop/RWX - Blast Radius/`

Inspect the entire project, especially:

- `docs/`
- Every Phase 1 document.
- Every Phase 2 document.
- Existing architecture and implementation specifications.
- Research dossiers.
- Competitive intelligence.
- Existing algorithm candidates.
- Experiment trackers.
- Benchmark results.
- Agent reports.
- Integration records.
- Failure analyses.
- Current source code.
- Existing scoring and validation scripts.
- Git history and current working-tree state.

Do not assume that a filename proves a document is complete.

Read the actual contents.

Reconstruct what we have already investigated, what we implemented, what we tested, what worked, what failed, what remains unverified, and what has not been attempted.

Preserve the existing work.

Do not overwrite Phase 1 or Phase 2.

Do not restart the competition investigation from zero.

Do not silently discard previous findings.

Instead, create a Phase 3 evidence map:

| Category | Required understanding |
|---|---|
| Existing research | What was investigated and what evidence supports it? |
| Existing algorithms | What approaches were designed? |
| Existing implementation | What is actually present in the repository? |
| Existing experiments | What was genuinely executed? |
| Verified results | Which results can be reproduced? |
| Failed approaches | Why did they fail? |
| Unverified assumptions | Which claims have not been tested? |
| Missing research | What important areas have not been investigated? |
| Performance gap | What is preventing us from reaching the target? |

Treat the official challenge brief and scoring specification as the ultimate authority.

When previous documents conflict with the current official rules, the official rules win.

Clearly separate verified facts, research findings, hypotheses, engineering inferences and actual experimental results.

---

# 2. THE TWO PARALLEL WORKSTREAMS

Phase 3 has two simultaneous workstreams.

They are not interchangeable.

They must progress independently and eventually integrate.

## WORKSTREAM A — ROOT-CAUSE REVERSE ENGINEERING AND COMPETITIVE PERFORMANCE

This is the primary engineering mission.

Its objective is to identify the fundamental reason for our performance gap and develop a better competition solution.

It includes:

1. Competitive intelligence.
2. Reverse engineering of the performance gap.
3. Deep scientific and technical research.
4. Discovery of unconventional algorithm families.
5. Competing implementation variants.
6. Controlled pre-runs and official benchmark runs.
7. Hybrid architecture development.
8. Experimental synthesis.
9. Repeated optimization.
10. Final verified implementation.

## WORKSTREAM B — SOUTH HARNESS INSPECTION, ADAPTATION AND EVOLUTION

This is the development-infrastructure mission.

I have already built an extensive AI development harness in my separate South project.

I do not want you to create another harness from scratch without examining it.

I want you to inspect how I actually built and used that harness, understand its architecture and operating methods, identify its strengths and weaknesses, and adapt the useful parts to this RWX Phase 3 mission.

The harness must help us execute Workstream A more effectively.

It should improve:

- Research orchestration.
- Parallel agent execution.
- Persistent project memory.
- Task decomposition.
- Tool and skill utilization.
- Independent reasoning.
- Implementation coordination.
- Experiment management.
- Checkpointing.
- Failure recovery.
- Integration.
- Verification.
- Continuous improvement.

This is a development-time harness.

Do not automatically place the entire South harness inside the final offline competition runtime. The competition product and the environment used to develop it are separate systems.

**Workstream A must not wait for Workstream B to finish. Workstream B must improve the execution of Workstream A while both proceed.**

---

# 3. WORKSTREAM A — FIND THE ACTUAL ROOT CAUSE

## 3.1 Stop asking only how to improve the current architecture

First ask whether our current architecture is fundamentally the right architecture.

We may be optimizing the wrong abstraction.

We may be using an overly conservative test-selection strategy.

We may be treating dependency analysis too simplistically.

We may be missing a class of relationships that makes other approaches more effective.

We may be spending too much CPU on analysis.

We may be selecting the right tests but assigning them poorly.

We may be using an unsuitable combination of static and dynamic information.

We may be evaluating the wrong intermediate metrics.

We may be wasting experiments on changes that cannot materially affect the official score.

We may have an implementation bug that makes an otherwise good algorithm perform badly.

Investigate all these possibilities and others that emerge from the evidence.

Do not select the explanation in advance.

Derive it.

## 3.2 Build a performance-gap decomposition

Reconstruct the official scoring function directly from the current official `SCORING.md`.

Use the exact scoring semantics, not an approximate replacement.

For every benchmark run, break down the score into its actual components, including:

- Maximum worker execution load.
- Worker overhead.
- CPU consumption.
- Missed-failure penalties.
- Any other component specified by the current official evaluator.

For each commit, measure:

- Selected test count.
- Total selected test duration.
- Actual failing-test coverage.
- False-positive selections.
- False-negative selections.
- Worker count.
- Worker assignments.
- Maximum worker load.
- Worker imbalance.
- CPU consumption.
- Selection overhead.
- Scheduling overhead.
- Total contribution to the official score.

Determine where the largest avoidable cost originates.

Do not optimize only the number of selected tests.

Do not optimize only the longest worker.

Do not optimize CPU independently if doing so increases missed-test penalties.

Understand the complete interaction between correctness, selection, scheduling and CPU cost.

Produce a quantitative explanation of the performance gap.

---

# 4. COMPETITIVE INTELLIGENCE — UNDERSTAND WHAT THE BEST TEAMS ARE DOING

I specifically want a separate, deep competitive-intelligence investigation.

Do not merely inspect the leaderboard and repeat the scores.

Investigate the best-performing teams and their possible technical advantages.

Study all available public evidence:

- Official leaderboard.
- Public team repositories.
- Published submissions.
- Public implementation details.
- Competition discussions.
- Technical write-ups.
- Public commit histories.
- Benchmark claims.
- Available engineering discussions.
- Related projects and research.
- Any officially accessible evidence about how the evaluation works.

For every competitor, determine:

1. What is actually known about their implementation?
2. What can be inferred from public evidence?
3. What is only speculation?
4. What algorithmic families could explain their results?
5. What are the likely performance advantages?
6. What trade-offs are they making?
7. What techniques are they possibly avoiding?
8. What is their likely development methodology?
9. What could we learn from their approach?
10. What could we implement differently or better?

Separate observations from hypotheses.

Do not claim to know private competitor code.

Do not fabricate implementation details.

If the evidence is incomplete, design experiments to test competing explanations.

**I want to understand the performance logic behind the leaders, not copy superficial implementation patterns.**

---

# 5. DEEP RESEARCH — GO BEYOND THE FAMILIAR PAPERS

Use Agent Reach and available research capabilities to conduct a broad investigation.

The objective is to discover valuable methods from different research communities that can be transferred to this specific problem.

Do not limit the search to papers explicitly titled regression-test selection.

Investigate adjacent fields where useful techniques may exist.

Research areas should include, but must not be limited to:

### A. Software testing and program analysis

- Regression-test selection.
- Safe test selection.
- Test prioritization.
- Test-suite minimization.
- Program slicing.
- Static dependency analysis.
- Dynamic dependency analysis.
- Hybrid dependency analysis.
- Symbol-level impact analysis.
- AST-based analysis.
- Call-graph construction.
- Data-flow analysis.
- Control-flow analysis.
- Change-impact analysis.
- Test-to-code traceability.
- Fixture and test dependency analysis.
- Python-specific analysis.
- Dynamic imports and reflection.
- Plugin and decorator behavior.
- Monkeypatching and runtime mutation.

### B. Graph and dependency intelligence

- Bipartite graphs.
- Heterogeneous graphs.
- Knowledge graphs.
- Graph reachability.
- Graph pruning.
- Incremental graph updates.
- Probabilistic dependency inference.
- Graph-based ranking.
- Graph neural methods where computationally justified.
- Dependency closure.
- Multi-hop impact propagation.
- Hybrid file, method and symbol graphs.

### C. Optimization and scheduling

- Multiprocess scheduling.
- Load balancing.
- Makespan minimization.
- Bin packing.
- Scheduling under uncertainty.
- Multi-objective optimization.
- Constraint programming.
- Greedy and local-search approaches.
- Metaheuristics.
- Integer optimization.
- Risk-aware scheduling.
- Adaptive worker allocation.
- CPU-aware scheduling.

### D. Reliability and uncertainty

- False-negative minimization.
- Selective prediction.
- Conservative fallback.
- Confidence estimation.
- Uncertainty-aware selection.
- Risk-based test inclusion.
- Safety guarantees.
- Probabilistic coverage.
- Calibration.
- Robust optimization.

### E. Systems and performance engineering

- Incremental computation.
- Precomputation.
- Compact metadata.
- Memory-efficient graph representation.
- Parsing optimization.
- Caching.
- Serialization.
- Runtime profiling.
- CPU cost reduction.
- Algorithmic complexity.
- Fast-path execution.
- Bounded analysis.
- Efficient data structures.

### F. Research from adjacent fields

Investigate useful techniques from:

- Information retrieval.
- Static and dynamic program analysis.
- Compiler optimization.
- Database query optimization.
- Search algorithms.
- Information theory.
- Bayesian inference.
- Causal analysis.
- Operations research.
- Automated planning.
- Machine-learning evaluation.
- Scientific experimental design.

Do not force an unrelated technique into the solution.

Explain why a technique transfers, what assumptions it requires, and how it can be tested.

## 5.1 Research time window

Conduct a focused investigation of research and engineering developments from the most recent 30 days.

Then expand into foundational and historical research where relevant.

I want both:

- Recent developments that may provide a new competitive advantage.
- Older, less widely adopted techniques that may have been overlooked.

Do not assume that popular papers or trending repositories contain the best solution.

Some valuable research is overlooked because it is difficult to implement, narrowly scoped, published in a less visible venue, or not yet widely adopted.

Find it.

## 5.2 Research source requirements

Use:

- Agent Reach, if available and operational.
- Research-focused plugins and tools, if available.
- Academic search engines.
- arXiv.
- Conference proceedings.
- Journal papers.
- GitHub repositories.
- Technical documentation.
- Engineering blogs.
- Relevant discussions.
- Benchmark publications.
- Original algorithm implementations.

Investigate citation context, not just abstracts.

Where possible, inspect the actual paper, supplementary material and source implementation.

Record:

- Paper title.
- Authors.
- Publication date.
- Research problem.
- Proposed method.
- Algorithmic mechanism.
- Experimental setup.
- Reported results.
- Limitations.
- Relevant implementation.
- Applicability to RWX.
- Exact experiment needed to validate transfer.

Do not treat a paper's reported improvement as proof that the method will improve our competition score.

---

# 6. SKILLS, AGENT ECOSYSTEMS AND RESEARCH CAPABILITIES

I specifically want you to investigate and selectively use the relevant capabilities of:

- Superpowers.
- Matt Pocock Skills.
- Everything Claude Code (ECC).
- Karpathy Skills.
- Ponytail.
- Agent Skills.
- Agent Reach.
- Last30Days research capabilities.
- Headroom.
- gstack.
- BMAD.
- Other relevant research, coding, architecture, testing and orchestration skills discovered during the investigation.

Do not blindly install everything.

Inspect what is available, what is already installed, what each capability actually does, and whether it improves this specific mission.

For each relevant skill or tool:

1. Inspect its source and documentation.
2. Identify its actual capabilities.
3. Identify its limitations.
4. Identify the tasks where it is useful.
5. Test it on a bounded real task where appropriate.
6. Compare its output with the existing workflow.
7. Keep it only when it provides measurable or clearly justified value.

Do not mistake repository popularity for engineering effectiveness.

Do not duplicate existing functionality.

Do not spend the competition timeline endlessly installing and configuring tools.

The objective is to use these capabilities to increase the quality and speed of research, implementation, experimentation and verification.

---

# 7. DEVELOP COMPETING ALGORITHM FAMILIES — DO NOT COMMIT TOO EARLY

After reconstructing the root cause and researching alternatives, develop multiple genuinely different candidate approaches.

Do not create superficial variants that only change thresholds or variable names.

Investigate fundamentally different algorithmic strategies.

Potential directions include:

### FAMILY A — IMPROVED STATIC ANALYSIS

- AST-level change extraction.
- Symbol-level impact analysis.
- Def-use relationships.
- Import and dependency propagation.
- Call-graph reachability.
- Module and package relationships.
- Conservative static selection.

### FAMILY B — HYBRID STATIC AND DYNAMIC ANALYSIS

- Baseline execution coverage.
- Static dependency graphs.
- Dynamic test-to-code relationships.
- Fixture dependencies.
- Runtime-observed relationships.
- Static fallback for incomplete dynamic information.

### FAMILY C — GRAPH-BASED TEST SELECTION

- Test-to-symbol graphs.
- Symbol-to-module graphs.
- Changed-symbol propagation.
- Multi-hop dependency traversal.
- Graph pruning.
- Weighted reachability.
- Risk-aware candidate ranking.

### FAMILY D — INFORMATION AND SEMANTIC APPROACHES

- Changed-code semantics.
- Identifier and symbol relationships.
- Name-based relationships.
- Context-sensitive test mapping.
- Information retrieval.
- Semantic ranking where it is computationally practical.

### FAMILY E — PROBABILISTIC AND UNCERTAINTY-AWARE APPROACHES

- Confidence-based selection.
- Dependency uncertainty.
- Risk-sensitive inclusion.
- Calibrated selection.
- Conservative fallback.

### FAMILY F — SCHEDULING-FIRST OPTIMIZATION

- Better worker assignment.
- Makespan optimization.
- Duration-aware partitioning.
- Worker-count optimization.
- Joint selection and scheduling.
- CPU-aware assignment.

### FAMILY G — INCREMENTAL AND PRECOMPUTED APPROACHES

- Build-time analysis.
- Permitted baseline metadata.
- Compact lookup structures derived from allowed information.
- Incremental analysis.
- Runtime fast paths.
- Bounded fallback.

### FAMILY H — NOVEL COMBINATIONS

Do not restrict yourself to the families above.

Discover new combinations from the research and competitive investigation.

The objective is to identify the strongest approach for the actual scoring function, not to maximize architectural complexity.

Every candidate must have a clear hypothesis and an implementation plan.

---

# 8. IMPLEMENTATION — RESEARCH MUST BECOME WORKING CODE

This is not a research-only phase.

Once a candidate has sufficient technical justification, implement it.

For every candidate:

1. Create an isolated implementation branch or Git worktree.
2. Record the baseline commit.
3. Record the hypothesis.
4. Define the expected measurable improvement.
5. Implement the candidate.
6. Run unit and integration tests.
7. Run the local sample evaluator.
8. Capture the official score components.
9. Compare against the current best.
10. Record failures.
11. Preserve successful candidates.
12. Reject or revise unsuccessful candidates.

Do not leave promising research as an MD document.

Do not mark a method as successful until it has been implemented and measured.

Do not merge unverified code into the best-known implementation.

Do not overwrite the current best candidate.

Maintain a permanent, reproducible best-known version.

---

# 9. EXPERIMENTATION — VARIANTS, PRE-RUNS, HYBRIDS AND SYNTHESIS

This is one of the most important parts of Phase 3.

I want an actual experimental search process.

Not a single implementation followed by a few minor tweaks.

## 9.1 Establish a verified baseline

Reproduce the current implementation's official score.

Run the required repeated evaluations.

Record the exact score components and outputs.

Verify that the local evaluator behaves according to the official scoring specification.

If the current baseline cannot be reproduced, resolve that before trusting comparisons.

## 9.2 Build a candidate population

Create a structured collection of algorithm candidates.

Each candidate must have:

- Candidate ID.
- Parent candidate, if any.
- Algorithm family.
- Core hypothesis.
- Implementation description.
- Expected benefit.
- Potential failure mode.
- Compliance status.
- Test results.
- Official score.
- CPU consumption.
- Missed-test count.
- Decision.

## 9.3 Run isolated experiments

Change one meaningful variable at a time when measuring a specific mechanism.

Use ablation experiments to identify which components actually contribute to improvement.

Use controlled comparisons.

Avoid mixing several unmeasured changes into one candidate.

## 9.4 Develop hybrids

After isolated candidates have been measured, identify complementary strengths.

For example:

- A static-analysis candidate may provide safety.
- A graph-based candidate may reduce unnecessary selection.
- A dynamic-analysis candidate may improve relationship precision.
- A scheduling candidate may reduce the maximum worker load.
- A compact metadata candidate may reduce CPU overhead.

These are examples, not predetermined conclusions.

Combine promising components into new hybrid candidates.

Then measure the combined system.

Do not assume that two individually successful techniques will work well together.

Measure interactions.

## 9.5 Synthesis and repeated improvement

Use the results of every experiment to guide the next generation.

Maintain:

- Best-known candidate.
- Candidate history.
- Failed candidate archive.
- Component ablations.
- Hybrid lineage.
- Performance trends.
- Unresolved hypotheses.

Investigate search strategies such as:

- Structured candidate search.
- Evolutionary candidate generation.
- Bayesian optimization where suitable.
- Multi-armed bandit allocation of experiment effort.
- MCTS-style exploration of candidate architectures.
- Automated experiment prioritization.

Use these only when their overhead is justified.

The purpose is to avoid repeatedly exploring weak ideas while preserving the ability to discover genuinely new approaches.

**Keep improving the best verified candidate until the evidence says the remaining opportunities are exhausted or the competition deadline forces a decision.**

---

# 10. STRICT OFFICIAL-COMPETITION COMPLIANCE

Performance is meaningless if the submission violates the competition rules.

The official challenge and current `SCORING.md` are authoritative.

Verify every rule before implementing or integrating a technique.

In particular, distinguish:

- Permitted baseline-derived metadata.
- Permitted static analysis.
- Permitted test and repository relationships.
- Prohibited patch-specific failure-test lookup information.
- Build-time capabilities.
- Runtime restrictions.
- Network restrictions.
- Filesystem restrictions.
- Process limits.
- Worker limits.
- Input/output requirements.

The official task concerns selecting regression tests for code changes and distributing them across up to eight workers.

Verify the exact pinned repository, dataset, scoring semantics and runtime environment from the current official files.

Do not exploit hidden evaluator information.

Do not manipulate scoring or benchmark inputs.

Do not introduce prohibited precomputed answers.

Do not compromise the integrity of the competition.

The objective is to win through superior engineering and legitimate optimization.

---

# 11. WORKSTREAM B — INSPECT AND EVOLVE THE EXISTING SOUTH HARNESS

This is a separate mandatory investigation.

I have already built an extensive harness in the South project.

I want you to inspect the actual system, not simply propose a generic multi-agent architecture.

Locate the South project and inspect its complete structure.

Inspect its:

- Main architecture.
- Execution flow.
- Agent orchestration.
- Memory system.
- Persistent project state.
- Skills.
- Plugins.
- MCP integrations.
- Tool registry.
- Hooks.
- Subagent system.
- Model routing.
- Permissions.
- Checkpointing.
- Retry and recovery.
- Git and worktree strategy.
- Evaluation infrastructure.
- Logging and observability.
- Context-management strategy.
- Research workflow.
- Implementation workflow.
- Integration workflow.
- Testing and reliability methods.

Inspect relevant documentation, including, if present:

- `HARNESS/ARCHITECTURE.md`
- `HARNESS/EXECUTION_FLOW.md`
- `HARNESS/TESTING.md`
- `HARNESS/RELIABILITY.md`

Inspect the actual repository rather than assuming these filenames or structures exist.

Also inspect the Machina knowledge base or archive if it is part of the South ecosystem, but distinguish it from the South repository itself.

## 11.1 Reconstruct how the harness is actually used

I want you to understand not only its theoretical architecture but also how I have used it in real projects.

Determine:

1. How work is initiated.
2. How the main agent decomposes tasks.
3. How subagents are assigned.
4. How parallel work is coordinated.
5. How research is collected and consolidated.
6. How context is shared.
7. How persistent memory is updated.
8. How implementation work is isolated.
9. How agents report progress.
10. How errors are detected.
11. How failed work is recovered.
12. How integration is performed.
13. How results are verified.
14. How the system learns from previous executions.

Identify which methods are effective and which are unnecessarily expensive or unreliable.

## 11.2 Build a South-to-RWX adaptation map

For every useful harness capability, classify it:

- Reuse unchanged.
- Adapt for RWX.
- Improve before reuse.
- Do not use.
- Investigate further.

Explain the reason.

Then implement the required improvements to the RWX development workflow.

## 11.3 Harness capabilities to maximize

Investigate and improve:

### Persistent memory

Maintain durable project state across agents, sessions and experiments.

Do not lose important discoveries when context changes.

### Hierarchical orchestration

Use a main authority with bounded specialist tasks and independent verification.

### Parallel execution

Allow independent research and implementation to proceed concurrently without uncontrolled code conflicts.

### Research integration

Turn papers, repositories and technical findings into traceable implementation experiments.

### Skills and tools

Use the relevant installed capabilities selectively.

### Checkpointing and recovery

Checkpoint important execution stages.

Recover from agent failure without losing verified progress.

### Experiment memory

Store what was attempted, why it was attempted, what happened, and what should happen next.

### Continuous evaluation

Evaluate the harness itself.

Measure whether it improves:

- Time to useful research.
- Implementation throughput.
- Experiment throughput.
- Integration reliability.
- Reproducibility.
- Error detection.
- Verified score improvement.

Do not confuse increased agent activity with increased productivity.

## 11.4 Harness must serve the engineering mission

The harness is not the product.

Do not spend the entire Phase 3 timeline rebuilding South.

Only improve the components that materially help this RWX mission.

Keep the development harness separate from the final competition runtime.

---

# 12. AGENT COORDINATION AND RESPONSIBILITY

Use the existing local agent environment and assignments.

Inspect the actual A1–A7 assignments and previous instructions before redistributing work.

Preserve existing ownership where it remains useful.

Do not casually rename, merge or recreate the existing agents.

The main agent is responsible for:

- Understanding the full mission.
- Maintaining project state.
- Setting the research direction.
- Coordinating independent investigations.
- Resolving disagreements.
- Approving architecture.
- Managing integration.
- Protecting the best-known implementation.
- Verifying final results.

Assign independent investigations where parallelism provides real value.

At minimum, maintain dedicated coverage of:

1. Competitive reverse engineering.
2. Scientific research and recent developments.
3. Alternative algorithm families.
4. Implementation and profiling.
5. Experiment design and benchmark verification.
6. Adversarial architecture review.
7. South harness inspection and adaptation.

These are investigation responsibilities, not an instruction to discard the existing agent assignments.

Give each agent a bounded mission, explicit deliverables, evidence requirements and a completion condition.

Do not allow agents to produce disconnected architectures that cannot be integrated.

Do not let multiple agents modify the same working tree simultaneously.

Use isolated branches or worktrees where appropriate.

The main agent owns integration and final approval.

Independent verification must challenge the main agent's assumptions too.

---

# 13. EVIDENCE AND EXPERIMENT GOVERNANCE

Every important claim must have an evidence classification:

**VERIFIED FACT:** Directly supported by official documentation or reproducible execution.

**CROSS-VERIFIED:** Independently supported by multiple reliable sources.

**RESEARCH-SUPPORTED:** Reported in published research, with applicability limitations recorded.

**INFERENCE:** Derived from technical reasoning.

**HYPOTHESIS:** Requires an experiment.

**UNVERIFIED:** Insufficient evidence.

Every experiment must record:

- Experiment ID.
- Candidate ID.
- Hypothesis.
- Objective.
- Independent variable.
- Controlled variables.
- Input.
- Configuration.
- Procedure.
- Expected outcome.
- Actual outcome.
- Official score.
- Missed-test count.
- CPU consumption.
- Worker distribution.
- Runtime.
- Reproduction command.
- Git commit.
- Logs.
- Interpretation.
- Decision.

Unexecuted experiments must remain PLANNED.

Failed experiments must remain recorded.

Never rewrite failed results as successful discoveries.

Never report a score without its corresponding evaluator output and exact candidate version.

Use repeated runs and the official aggregation method.

Do not compare incomplete or differently configured benchmark runs.

---

# 14. EXECUTION RULES — DO NOT STOP AT DOCUMENTATION

I want execution.

Not another theoretical handoff.

The following are not sufficient completion:

- A research dossier.
- An architecture document.
- A list of papers.
- A list of skills.
- A list of possible algorithms.
- A proposed harness architecture.
- A benchmark plan.
- A statement that something should work.
- A statement that something is impossible.

These are supporting artifacts only.

Actual progress requires:

1. Source inspection.
2. Root-cause analysis.
3. Research.
4. Candidate design.
5. Code implementation.
6. Test execution.
7. Official scoring.
8. Error analysis.
9. Candidate comparison.
10. Hybrid synthesis.
11. Integration.
12. Repeated verification.

Do not repeatedly stop and ask me what to do next when the scope is already defined here.

Make engineering decisions within the stated mission.

Ask only when there is a genuine blocker that requires my authorization, access or a decision that cannot be inferred safely.

If a tool or plugin is unavailable, investigate alternatives and continue.

If a paper is inaccessible, find an available version or an independent implementation.

If an approach fails, analyze the failure and move to the next candidate.

If the target is not reached, report the best verified result and the remaining bottleneck.

Do not fabricate success.

---

# 15. REQUIRED PHASE 3 DELIVERABLES

Maintain a structured Phase 3 workspace without disturbing existing Phase 1 and Phase 2 files.

The final workspace must contain:

## A. Root-cause and performance-gap report

A quantitative explanation of why the current solution is not reaching the target.

## B. Competitive intelligence dossier

A grounded comparison of leading teams, publicly available evidence, likely approaches and unresolved questions.

## C. Research dossier

Recent and foundational research, papers, repositories, techniques, applicability analysis and implementation opportunities.

## D. Algorithm candidate portfolio

Multiple distinct candidate approaches with their technical designs and experiment status.

## E. Implementation portfolio

Working implementations of the most promising candidates.

## F. Experiment and benchmark ledger

Reproducible records of every meaningful experiment and official score.

## G. Hybrid synthesis report

The successful combinations, their measured interactions, ablations and resulting architecture.

## H. South harness audit

A clear account of the existing South harness, its real capabilities, weaknesses and relevant operating patterns.

## I. Evolved RWX harness

The actual adapted development workflow and supporting implementation.

## J. Final integrated solution

The best verified competition implementation, with reproducible build and scoring instructions.

## K. Final engineering report

A concise but technically complete explanation of:

- What the actual root cause was.
- What we were missing.
- What other approaches revealed.
- What we implemented differently.
- Which experiments mattered.
- Which techniques were rejected.
- What the final architecture contains.
- What the verified performance is.
- What remains unresolved.

---

# 16. FINAL COMPLETION GATE

Do not declare Phase 3 complete until all applicable requirements have been satisfied:

- Phase 1 and Phase 2 have been inspected and preserved.
- The official challenge and scoring rules have been reverified.
- The performance gap has been quantitatively decomposed.
- Competitive intelligence has been investigated.
- Relevant research has been evaluated.
- Multiple meaningful algorithm candidates have been implemented and tested.
- Strong candidates have been compared through controlled experiments.
- Hybrid candidates have been evaluated.
- The best implementation has been integrated.
- The official sample evaluator has been executed successfully.
- Required repeated runs have been completed.
- The final result is reproducible.
- Compliance has been checked.
- The South harness has been inspected.
- Useful harness improvements have been implemented.
- Final source state and Git commit have been recorded.
- All reported results are backed by actual evidence.

If the target of 70–100 seconds is not reached, do not hide it.

Explain precisely why.

Identify the strongest verified result, the remaining cost components, the most likely remaining bottleneck and the next experiment with the highest expected value.

Do not call the problem impossible without a comprehensive technical and experimental argument.

---

# 17. THE CENTRAL PRINCIPLE

I am not asking you to make our existing approach look more sophisticated.

I am asking you to determine whether we have been approaching the problem incorrectly.

I am not asking you to collect more papers for the sake of collecting papers.

I am asking you to find overlooked ideas, extract the mechanisms that matter, implement them and prove whether they improve the result.

I am not asking you to create more agents for the sake of having more agents.

I am asking you to use our existing agent environment and South harness to perform better research, better engineering, better experiments and better integration.

I am not asking you to produce more documents and stop.

I am asking you to carry the investigation through to a working, tested and verified implementation.

**Think broadly. Investigate deeply. Challenge every assumption. Implement aggressively. Measure honestly. Preserve what works. Replace what fails. Synthesize the strongest methods.**

The competition is not won by the team that produces the largest architecture document.

It is won by the team that understands the real problem, discovers the decisive advantage and proves it through the official evaluator.

**Begin Phase 3. Run both workstreams in parallel. Find the root cause. Dismantle the performance gap. Build, test, synthesize and improve until the strongest verifiable result is achieved.**