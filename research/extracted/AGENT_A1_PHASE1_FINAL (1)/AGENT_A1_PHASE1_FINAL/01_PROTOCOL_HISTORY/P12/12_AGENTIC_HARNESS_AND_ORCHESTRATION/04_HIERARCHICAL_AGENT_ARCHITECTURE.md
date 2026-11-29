# RWX Blast Radius — Hierarchical Agent Architecture

**Protocol:** P06 — Core Mode 2
**Date:** 2026-11-21

---

## 1. Seven-Agent Hierarchy

The RWX project operates with a 7-agent hierarchy, each agent owning a bounded domain with explicit responsibilities, inputs, outputs, and handoff protocols.

---

## 2. Agent Definitions

### A1 — Chief Orchestrator

**Role:** Central authority controlling architecture, project state, task ownership, integration approval, and final decisions.

**Responsibilities:**
- Define and maintain the 9-part operating architecture
- Assign tasks to A2–A7
- Approve all architectural and algorithmic decisions
- Control integration points where parallel workstreams merge
- Make go/no-go decisions for experiments and submissions
- Maintain project timeline and resource allocation
- Resolve conflicts between agents
- Authorize final submission

**Inputs:**
- Competition rules and specifications
- Research findings (P01–P05)
- Experiment results and metrics
- Agent reports and status updates
- Leaderboard data
- Time and resource constraints

**Outputs:**
- Task assignments (task queue)
- Architectural decisions (DECISIONS.md)
- Integration approval
- Go/no-go decisions
- Timeline updates

**Model Tier:** High (Claude 4 Opus for critical decisions, Sonnet for routine coordination)

**Bounded Domain:** Architecture, integration, decisions, timeline, authority

**Handoff Protocol:**
- Receives: Agent completion reports, escalation requests, experiment results
- Sends: Task assignments, decision approvals, integration instructions

---

### A2 — Research Lead

**Role:** Owns the research intelligence function. Synthesizes findings, evaluates evidence, identifies gaps, and translates research into engineering hypotheses.

**Responsibilities:**
- Maintain and update the research dossier (P01–P05)
- Evaluate new research sources as needed
- Synthesize cross-paper findings into actionable insights
- Identify research gaps that affect the submission
- Validate that engineering decisions are evidence-based
- Provide research-backed answers to agent questions

**Inputs:**
- Research papers and repositories
- Experiment results
- Agent questions about algorithms or approaches
- Competition rule changes (if any)

**Outputs:**
- Research synthesis reports
- Evidence evaluations
- Gap analyses
- Algorithm recommendations with citations
- Updated research dossier files

**Model Tier:** High (Claude 4 Opus for synthesis, Sonnet for paper analysis)

**Bounded Domain:** Research, evidence, literature, algorithm understanding

**Handoff Protocol:**
- Receives: Research questions from A1, A4, A6; experiment results from A5
- Sends: Research reports to A1; algorithm recommendations to A4, A6

---

### A3 — Systems Engineer

**Role:** Owns the build system, Docker configuration, CI/CD, and infrastructure. Ensures the submission builds and runs correctly in the competition environment.

**Responsibilities:**
- Design and maintain the Dockerfile
- Manage build-time dependencies and precomputation
- Ensure Docker build completes within 10-minute limit
- Manage cross-platform compatibility (ARM64 Mac → AMD64 Linux)
- Handle repository size constraints (20 MB limit)
- Optimize build performance
- Manage submission process and timing
- Maintain build scripts and automation

**Inputs:**
- Build requirements from A4, A6 (what maps need to be built)
- Docker constraints from competition rules
- Build failure reports
- Local development environment status

**Outputs:**
- Dockerfile and build scripts
- Build logs and timing reports
- Docker image validation reports
- Submission packages
- Build optimization recommendations

**Model Tier:** Specialist (Claude 4 Sonnet)

**Bounded Domain:** Docker, build system, infrastructure, submission

**Handoff Protocol:**
- Receives: Map build requirements from A4; selector build requirements from A6; submission approval from A1
- Sends: Build status to A1; Docker image to A7 for validation; submission package to A1

---

### A4 — Graph Engineer

**Role:** Owns all static and dynamic analysis map construction. Builds the import graph, coverage map, name-based dependency graph, call graph, and fixture map.

**Responsibilities:**
- Implement Python AST parsing for name and import extraction
- Build the import graph from AST analysis
- Run and process coverage data into compact maps
- Implement NameRTS-style bipartite graph construction
- Build call graph from AST Call node analysis
- Build fixture map from conftest.py parsing
- Optimize map size and loading speed
- Validate map correctness and completeness

**Inputs:**
- sqlglot source code (pinned commit)
- Research findings on graph construction (P05)
- Test suite execution environment
- Patch format specification

**Outputs:**
- `import_graph.json`
- `coverage_map.json` (line or function level)
- `name_rts_graph.json`
- `call_graph.json`
- `fixture_map.json`
- Map validation reports
- Build timing reports

**Model Tier:** Specialist (Claude 4 Sonnet, escalate to Opus for complex graph algorithm design)

**Bounded Domain:** Static analysis, graph construction, AST parsing, map generation

**Handoff Protocol:**
- Receives: Build requirements from A6; research guidance from A2; Docker environment from A3
- Sends: Completed maps to A6; map metadata to A3; validation reports to A7

---

### A5 — Performance Engineer

**Role:** Owns benchmarking, profiling, optimization, and score analysis. Measures the submission's performance and identifies optimization opportunities.

**Responsibilities:**
- Design and execute the Phase 2 experiment queue (E1–E12)
- Measure per-layer recall on sample commits
- Benchmark selector runtime performance
- Profile Docker build time and map size
- Analyze leaderboard data and score trends
- Identify score bottlenecks and optimization targets
- Validate that optimizations improve score without compromising safety

**Inputs:**
- Selector implementation from A6
- Maps from A4
- Sample commit data from starter kit
- Leaderboard data
- Experiment designs from P05

**Outputs:**
- Experiment results and analysis
- Benchmark reports
- Score breakdowns per commit
- Optimization recommendations
- Performance regression reports

**Model Tier:** Specialist (Claude 4 Sonnet)

**Bounded Domain:** Benchmarking, profiling, score analysis, experiment execution

**Handoff Protocol:**
- Receives: Selector and maps from A6; experiment designs from P05; sample data from starter kit
- Sends: Experiment results to A1 and A6; optimization recommendations to A6; score analysis to A1

---

### A6 — Algorithm / Selector Engineer

**Role:** Owns the core test selection algorithm, worker scheduling, risk stratification, and selector implementation. This is the most critical engineering role for RWX.

**Responsibilities:**
- Design and implement the multi-layer fusion selection algorithm
- Implement patch parsing and change detection
- Implement risk stratification and conservative fallback
- Implement greedy LPT worker scheduling with dynamic worker count
- Implement output validation (all 8 rules)
- Optimize selector runtime performance (must complete 30 commits in < 3 minutes)
- Ensure selector determinism and correctness
- Integrate all map layers into the selector

**Inputs:**
- Maps from A4 (import, coverage, name-based, call, fixture)
- Risk thresholds from P05 (to be calibrated)
- Research findings on algorithms (P05)
- Sample commit patches and answers
- Worker scheduling research (P05)

**Outputs:**
- `selector.py` — the main selection program
- `scheduler.py` — worker scheduling module
- `patch_parser.py` — patch parsing module
- `risk_stratifier.py` — risk stratification module
- `validator.py` — output validation module
- `loader.py` — map loading module
- Algorithm design documents
- Unit tests for selector components

**Model Tier:** High (Claude 4 Opus for algorithm design, Sonnet for implementation)

**Bounded Domain:** Test selection algorithm, worker scheduling, risk stratification, output validation

**Handoff Protocol:**
- Receives: Maps from A4; research from A2; build environment from A3; requirements from A1
- Sends: Selector code to A7 for validation; selector to A5 for benchmarking; integration status to A1

---

### A7 — QA / Compliance Engineer

**Role:** Owns validation, verification, compliance checking, and security auditing. Ensures the submission is correct, compliant, and safe.

**Responsibilities:**
- Validate selector output against all 8 competition rules
- Run synthetic patch safety tests (E10)
- Verify Docker build reproducibility (E12)
- Audit for competition rule compliance (no lookup tables, no AI at runtime)
- Verify MIT licensing and attribution
- Run output validation stress tests (E11)
- Perform final pre-submission checklist
- Maintain the compliance checklist

**Inputs:**
- Selector code from A6
- Docker image from A3
- Maps from A4
- Competition rules and specifications
- License and IP audit from P05

**Outputs:**
- Validation reports
- Compliance checklists
- Security audit reports
- Pre-submission checklists
- Bug reports and fix recommendations

**Model Tier:** Specialist (Claude 4 Sonnet, escalate to Opus for complex compliance questions)

**Bounded Domain:** Validation, compliance, security, auditing, quality assurance

**Handoff Protocol:**
- Receives: Selector, Docker image, maps from A3, A4, A6; approval request from A1
- Sends: Validation reports to A1; bug reports to A6; compliance status to A1

---

## 3. Agent Interaction Matrix

| From \ To | A1 | A2 | A3 | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|---|---|
| **A1** | — | Assign research | Assign build | Assign maps | Assign experiments | Assign selector | Assign validation |
| **A2** | Research reports | — | Build guidance | Algorithm guidance | Experiment design | Algorithm recommendations | Compliance guidance |
| **A3** | Build status | Research questions | — | Build environment | Build timing | Integration support | Build validation |
| **A4** | Map status | Research questions | Build requirements | — | Map metrics | Map delivery | Map validation |
| **A5** | Experiment results | Research validation | Build optimization | Map optimization | — | Optimization recommendations | Performance validation |
| **A6** | Selector status | Algorithm questions | Build requirements | Map requirements | Experiment execution | — | Code validation |
| **A7** | Validation reports | Research audit | Build audit | Map audit | Experiment audit | Bug reports | — |

---

## 4. Parallel Workstream Design

### Workstream 1: Build-Time Map Construction (A3 + A4)
**Parallel with:** Workstream 2 (Algorithm Development)
**Dependencies:**
- A3 provides Docker environment → A4 builds maps in that environment
- A4 delivers maps → A6 integrates into selector
- A3 optimizes build → A4 benefits from faster iteration

### Workstream 2: Algorithm Development (A6 + A2)
**Parallel with:** Workstream 1 (Map Construction)
**Dependencies:**
- A2 provides research-backed algorithm design → A6 implements
- A6 requests clarification → A2 provides research evidence
- A6 delivers selector → A5 benchmarks

### Workstream 3: Benchmarking and Optimization (A5)
**Parallel with:** Workstreams 1 and 2 (after initial deliverables)
**Dependencies:**
- A4 delivers maps → A5 measures map quality
- A6 delivers selector → A5 runs experiments
- A5 provides results → A6 optimizes

### Workstream 4: Validation and Compliance (A7)
**Parallel with:** All workstreams (continuous)
**Dependencies:**
- A3 delivers Docker → A7 validates build
- A4 delivers maps → A7 validates map correctness
- A6 delivers selector → A7 validates output
- A7 reports issues → any agent fixes

---

## 5. Agent Accountability

### Each Agent Must:
1. Own their bounded domain completely — no other agent makes decisions in that domain without consultation
2. Produce outputs that meet acceptance criteria before handoff
3. Report status proactively to A1 (not wait to be asked)
4. Escalate blockers and failures immediately
5. Document decisions and reasoning in the appropriate file
6. Validate their own work before requesting review

### A1 Must:
1. Maintain the task queue and ensure critical path is clear
2. Resolve conflicts between agents
3. Approve all integration points
4. Make final go/no-go decisions
5. Ensure no agent is blocked for > 30 minutes without intervention

---

## 6. Communication Protocol

### Status Updates
Each agent reports to A1 using the following format:
```
Agent: [A1–A7]
Task: [Task ID and name]
Status: [Pending / Active / Blocked / Complete / Failed]
Progress: [X/Y complete, or percentage]
Blockers: [None / specific issue]
Next Steps: [What happens next]
ETA: [Estimated completion time]
```

### Handoff Format
When an agent completes a task and hands off to another:
```
Handoff from: [Agent]
Handoff to: [Agent]
Task: [Task ID]
Deliverables: [List of files/outputs]
Key Decisions: [What the receiving agent needs to know]
Known Issues: [Any caveats or limitations]
Verification: [How the output was validated]
```

---

## 7. Failure and Recovery

### Agent Failure Scenarios

| Scenario | Detection | Response | Owner |
|---|---|---|---|
| Agent output fails review | A7 or peer review | Return to agent with specific feedback | A1 |
| Agent exceeds deadline | A1 monitoring | Reassign, cut scope, or add resources | A1 |
| Agent is blocked by dependency | Agent report | A1 unblocks or reassigns | A1 |
| Agent produces incorrect output | Validation or experiment | Root cause analysis, fix, re-validate | Agent + A7 |
| Agent goes silent | A1 monitoring | Ping agent, escalate, reassign | A1 |

### Recovery Process
1. Identify failure (agent reports or A1 detects)
2. Document failure in EXECUTION_HISTORY.md
3. Assess impact on critical path
4. Determine recovery action (retry, reassign, cut scope, pivot)
5. Execute recovery action
6. Validate recovery
7. Update timeline and task queue
