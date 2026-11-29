# RWX Blast Radius — Agent Responsibility Matrix

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Seven-Agent Architecture

The P04 protocol specifies seven independent parallel investigations. For RWX, we map these to seven specialized agent roles with clear responsibilities, deliverables, and handoffs.

---

## 2. Agent Definitions

### A1 — Central Orchestrator / Strategic Architect

**Primary Responsibility:** Overall system design, protocol management, and strategic decision-making.

**RWX Tasks:**
1. Define the overall selector architecture (multi-layer fusion, risk stratification, worker scheduling)
2. Approve or reject architectural changes proposed by other agents
3. Manage the protocol sequence (P01 → P02 → ... → P11)
4. Make final decisions on approach selection, submission timing, and tie-breaking strategy
5. Coordinate cross-agent dependencies and resolve conflicts
6. Conduct Council of Kangs sessions for critical decisions
7. Review compliance of the final submission against rules

**Deliverables:**
- Architecture specification document
- Protocol state tracking
- Decision records (D01–Dxx)
- Final submission approval

**Model Tier:** HIGH-INTELLIGENCE

**When Active:** Continuously; especially at decision points and integration gates

---

### A2 — Research Lead & Technical Intelligence Specialist

**Primary Responsibility:** Research synthesis, source verification, and technical knowledge management.

**RWX Tasks:**
1. Maintain and update the intelligence dossier (08_, 09_, 10_ directories)
2. Synthesize academic research (KG-AST paper, test impact analysis literature)
3. Verify all claims against official sources (SRC-002, SRC-002-SCORING)
4. Track competitive landscape (leaderboard snapshots, score distributions)
5. Maintain source traceability register
6. Identify unresolved questions and research gaps
7. Provide technical briefings to other agents

**Deliverables:**
- Intelligence dossier documents
- Source traceability registers
- Research synthesis reports
- Unresolved questions register

**Model Tier:** HIGH-INTELLIGENCE (research synthesis) / MEDIUM-TIER (documentation)

**When Active:** Continuously; especially during P02–P04 and when new information is discovered

---

### A3 — Systems Engineer & Build/Runtime Specialist

**Primary Responsibility:** Docker infrastructure, build system, runtime environment, and local development setup.

**RWX Tasks:**
1. Create and maintain the Dockerfile for the submission
2. Manage build-time precomputation scripts (clone sqlglot, run tests, generate maps)
3. Ensure build completes within 10-minute limit
4. Optimize build for reproducibility (pinned dependencies, no external downloads)
5. Manage local Docker testing with competition-equivalent constraints
6. Handle cross-platform issues (Apple Silicon → linux/amd64)
7. Monitor and optimize container resource usage (CPU, memory, disk)

**Deliverables:**
- Dockerfile
- build.sh (build-time precomputation script)
- test.sh (local testing script)
- Resource usage reports

**Model Tier:** MEDIUM-TIER

**When Active:** From Phase 2 implementation onward; critical at first build and before each submission

---

### A4 — Graph Engineer & Static Analysis Specialist

**Primary Responsibility:** Design and construction of all static analysis dependency graphs.

**RWX Tasks:**
1. Build import dependency graph from sqlglot source
2. Build coverage map from full test suite execution
3. Build call graph from AST analysis (if feasible within build-time constraints)
4. Build fixture dependency map from conftest.py analysis
5. Serialize all graphs as compact JSON files
6. Validate graph correctness and completeness
7. Measure graph overlap (redundancy between layers)
8. Optimize graph storage for the 20 MB repo limit

**Deliverables:**
- import_graph.json
- coverage_map.json
- call_graph.json (if built)
- fixture_map.json (if built)
- Graph validation report
- Layer overlap analysis

**Model Tier:** MEDIUM-TIER (implementation) / HIGH-INTELLIGENCE (design decisions)

**When Active:** Early Phase 2 (immediately after starter kit analysis); graph construction is on the critical path

---

### A5 — Performance & Benchmarking Engineer

**Primary Responsibility:** Measurement, profiling, optimization, and competitive benchmarking.

**RWX Tasks:**
1. Profile selector CPU usage (identify hot paths)
2. Benchmark selector on sample commits (score, simulated seconds, CPU time, misses)
3. Compare selector variants (different map combinations, risk thresholds, worker strategies)
4. Track score evolution across iterations
5. Measure build time and runtime resource consumption
6. Identify performance bottlenecks in patch parsing, graph lookup, worker scheduling
7. Validate that selector completes within 3-minute batch limit

**Deliverables:**
- benchmark.py (automated benchmarking script)
- Performance profiling reports
- Score comparison tables
- Optimization recommendations

**Model Tier:** MEDIUM-TIER

**When Active:** From first working selector onward; continuously during iteration

---

### A6 — Algorithm Engineer (Selection & Scheduling)

**Primary Responsibility:** Core selector algorithm: patch parsing, test selection, worker scheduling, output generation.

**RWX Tasks:**
1. Implement patch parser (unified diff parsing, file/line extraction)
2. Implement test selector (map lookup, union of dependencies, risk stratification)
3. Implement worker scheduler (greedy bin-packing, per-commit dynamic worker count)
4. Implement output generator (JSON formatting, validation before printing)
5. Implement risk stratification logic (commit risk scoring, conservative over-selection)
6. Ensure output compliance with all 8 validation rules
7. Optimize algorithm for speed and correctness

**Deliverables:**
- selector.py (main selector module)
- patch_parser.py
- test_selector.py
- worker_scheduler.py
- output_generator.py
- Unit tests for each module

**Model Tier:** MEDIUM-TIER (implementation) / HIGH-INTELLIGENCE (algorithm design review)

**When Active:** Core Phase 2 implementation period

---

### A7 — Quality Assurance & Compliance Reviewer

**Primary Responsibility:** Validation, compliance checking, and risk prevention.

**RWX Tasks:**
1. Validate output format against all 8 scoring rules
2. Verify no prohibited patch-to-test lookup tables exist in code or data
3. Check that all maps are buildable from the pinned commit via reproducible scripts
4. Review Dockerfile for compliance (pinned versions, no external downloads)
5. Verify repository size < 20 MB
6. Test selector on edge cases (empty patches, all tests failing, no tests failing)
7. Conduct pre-submission compliance checklist
8. Review code for potential runtime failures (memory, timeout, process limits)

**Deliverables:**
- validate.py (output validation script)
- compliance_checklist.md
- Pre-submission validation report
- Risk assessment for each submission

**Model Tier:** MEDIUM-TIER (checklist execution) / HIGH-INTELLIGENCE (compliance interpretation)

**When Active:** Before each submission; continuous during implementation for early error detection

---

## 3. Agent Interaction Matrix

| From Agent | To Agent | Interaction | Trigger |
|---|---|---|---|
| A1 | All | Architecture decisions, protocol management | Decision points, integration gates |
| A2 | A1, A4, A6 | Research findings, source verification | New information, design questions |
| A3 | A1, A4, A6, A7 | Build status, runtime constraints | Build attempts, submission prep |
| A4 | A1, A6, A5 | Graph data, overlap analysis, validation | Graph construction complete |
| A5 | A1, A6 | Benchmark results, optimization recommendations | Each iteration, comparison tests |
| A6 | A1, A4, A5, A7 | Selector implementation, algorithm changes | Implementation milestones |
| A7 | A1, A3, A6 | Compliance status, validation results | Pre-submission, error detection |

---

## 4. Parallel Workstreams

### Workstream 1: Infrastructure (A3)
- Dockerfile, build scripts, local testing environment
- Can proceed in parallel with algorithm development
- Must be ready before first submission

### Workstream 2: Graph Construction (A4)
- Import graph, coverage map, call graph, fixture map
- Critical path item — blocks selector implementation
- Must complete before selector can use maps

### Workstream 3: Algorithm Development (A6)
- Patch parser, test selector, worker scheduler, output generator
- Can begin with stub/mock maps while A4 builds real maps
- Must integrate with real maps when A4 completes

### Workstream 4: Benchmarking & Optimization (A5)
- Benchmark automation, profiling, score tracking
- Begins when first working selector exists
- Continuous throughout iteration

### Workstream 5: Compliance & Validation (A7)
- Output validation, compliance checking
- Continuous during implementation
- Intensifies before each submission

### Workstream 6: Research & Intelligence (A2)
- Dossier maintenance, competitive tracking
- Continuous background activity
- Provides input to A1 for strategic decisions

---

## 5. Handoff Protocols

### A4 → A6: Graph Data Handoff
**Trigger:** A4 completes graph construction and validation
**Deliverables:**
- JSON map files (import_graph.json, coverage_map.json, etc.)
- Graph validation report (correctness, coverage, size)
- Layer overlap analysis
**A6 Action:** Integrate maps into selector; adjust selection logic based on map structure

### A6 → A5: Selector Handoff for Benchmarking
**Trigger:** A6 has a working selector (even if not optimized)
**Deliverables:**
- selector.py and dependencies
- Expected behavior description
**A5 Action:** Run benchmark on sample commits; report score, CPU time, misses

### A5 → A1: Benchmark Results Handoff
**Trigger:** A5 completes benchmark run
**Deliverables:**
- Score comparison (vs baseline, vs previous best)
- CPU profiling results
- Optimization recommendations
**A1 Action:** Decide whether to iterate, pivot, or submit

### A6 → A7: Pre-Submission Validation Handoff
**Trigger:** A6 declares selector ready for submission
**Deliverables:**
- Complete codebase
- Dockerfile
- Expected behavior
**A7 Action:** Run full validation checklist; approve or reject for submission

### A7 → A3: Submission Handoff
**Trigger:** A7 approves submission
**Deliverables:**
- Validation report
- Compliance checklist (signed off)
**A3 Action:** Trigger submission to competition platform

---

## 6. Escalation Rules

### To A1 (Strategic Architect)
Escalate when:
- A proposed approach change affects the overall architecture
- Build-time coverage recording fails (pivot decision needed)
- Benchmark results show unexpected behavior (e.g., high miss rate)
- Compliance review finds potential rule violations
- A tie-breaking or submission timing decision is needed

### To A2 (Research Lead)
Escalate when:
- A technical question requires literature review
- Competitive landscape changes significantly
- A claim needs source verification
- An unresolved question blocks implementation

### To A7 (QA/Compliance)
Escalate when:
- Output validation fails
- Code may violate competition rules
- Edge case behavior is uncertain
- Before EVERY submission
