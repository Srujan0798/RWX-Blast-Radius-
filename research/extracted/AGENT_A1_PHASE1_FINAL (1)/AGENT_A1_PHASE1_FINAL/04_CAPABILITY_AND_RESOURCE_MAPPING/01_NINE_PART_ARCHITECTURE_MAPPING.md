# RWX Blast Radius — Nine-Part Architecture Mapping

**Protocol:** P04
**Date:** 2026-11-21

---

## How the Nine-Part Architecture Maps to RWX Engineering

### CORE MODE 1 — Council of Kangs

**Purpose:** Independent high-capability reasoning for critical architectural decisions.

**RWX Responsibilities:**
1. Overall selector architecture design (import + coverage + call graph fusion)
2. Risk stratification strategy (conservative vs aggressive selection thresholds)
3. Compliance review (ensuring no prohibited patch-to-test lookup tables)
4. Adversarial evaluation (red-team review of approach weaknesses)
5. Algorithm selection (which static analysis layers to use, which to drop)
6. Final submission selection (which commit to score, when to stop iterating)

**When to Activate:**
- At architecture decision points (e.g., "should we use coverage + import or coverage + import + call graph?")
- For compliance review before each submission
- For red-team analysis of approach weaknesses
- For final strategy decisions (conservative vs aggressive for final)

**When NOT to Activate:**
- Routine implementation tasks (patch parser, JSON output)
- Mechanical code generation (data structure definitions)
- Repetitive testing and validation

**Expected Benefit:** Prevents architectural mistakes that could cost 50–300s (e.g., missing a critical analysis layer, violating rules).

**Verification:** Architecture decisions are recorded in DECISIONS.md with rationale and evidence.

---

### CORE MODE 2 — Hierarchical Multi-Agent Orchestration

**Purpose:** Task delegation, dependency management, and integration control.

**RWX Responsibilities:**
1. Assign tasks to specialist agents (graph construction, patch parsing, worker scheduling)
2. Manage dependencies between tasks (coverage map must be built before selector can use it)
3. Coordinate parallel workstreams (build-time precomputation can happen in parallel with selector implementation)
4. Enforce integration gates (selector cannot be validated until all maps are built)
5. Resolve conflicts between agent outputs (e.g., graph engineer recommends call graph; systems engineer says it exceeds build time)
6. Manage the protocol sequence (P01 → P02 → P03 → P04 → P05 → implementation)

**Agent Hierarchy for RWX:**

```
A1 — Central Orchestrator / Strategic Architect
├── A2 — Research Lead & Technical Intelligence
├── A3 — Systems Engineer & Build/Runtime Specialist
│   └── A5  Performance & Benchmarking Engineer
├── A4 — Graph Engineer & Static Analysis Specialist
│   └── A6 — Algorithm Engineer (Selection & Scheduling)
└── A7 — Quality Assurance & Compliance Reviewer
```

**Task Dependencies:**
- P02 (Official Intelligence) → P03 (Competitive Intelligence) → P04 (Capability Mapping) → P05 (Starter Kit Analysis) → Implementation
- Build-time map generation (coverage, import, call graph) → Selector implementation → Validation → Submission
- Patch parser → Test selector → Worker scheduler → Output generator (sequential within the selector)

**Expected Benefit:** Prevents wasted effort on tasks with unmet dependencies; ensures all critical path items are prioritized.

**Verification:** Task completion tracked in EXECUTION_HISTORY.md; integration gates enforced by A1.

---

### CORE MODE 3 — Research-Paper Integration

**Purpose:** Leverage academic research for validated algorithm selection.

**RWX Responsibilities:**
1. Synthesize findings from the KG-AST paper (test selection recall rates, feature importance)
2. Evaluate static vs dynamic test impact analysis tradeoffs
3. Identify the most effective static analysis techniques for Python
4. Validate risk stratification approach (simple features vs complex models)
5. Research worker scheduling algorithms (bin-packing approximations)
6. Investigate coverage granularity tradeoffs (line-level vs function-level)

**Key Research Sources Already Identified:**
- KG-AST paper (SRC-005): Test selection recall rates, risk model design
- Revisiting Test Impact Analysis in CI (SRC-009): Static vs dynamic comparison
- pytest-impacted (SRC-007): Import graph implementation reference
- pytest-diff-selector (SRC-008): AST call graph implementation reference

**Expected Benefit:** Avoids reinventing known-bad approaches; directs engineering toward validated techniques.

**Verification:** Research findings are cited in dossier documents with source traceability.

---

### CORE MODE 4 — Thirty-Skill Inventory

**Purpose:** Audit available skills and activate only those with RWX relevance.

**RWX-Relevant Skills (detailed in 02_THIRTY_SKILL_AUDIT.csv):**

**HIGH relevance:**
- REA (research synthesis)  A2 responsibility
- Graphify (graph construction) — A4 responsibility
- Agent Reach (agent orchestration) — A1 responsibility
- Understand Anything (technical comprehension) — All agents
- gstack (project scaffolding) — A3 responsibility
- Caveman (build system management) — A3 responsibility
- Headroom (resource optimization) — A5 responsibility
- GSD (execution discipline) — A1 responsibility

**MEDIUM relevance:**
- Superpowers, Karpathy Skills, Agent Skills, Claude-Mem, BMAD Method, Archify

**LOW/NO relevance:**
- UI UX Pro Max, Taste, Impeccable, PPT Master, Diagram Design, Marketing Skills, Humanizer, I Have ADHD, Career Ops, Last 30 Days, OpenMontage, HyperFrames, Anthropic Skills, Matt Pocock Skills, ECC, Ponytail

**Expected Benefit:** ~14 skills activated for specific engineering tasks; 16 skills correctly identified as irrelevant, preventing wasted activation effort.

**Verification:** Skill activation decisions recorded in dossier.

---

### CORE MODE 5 — Harness and Loop Engineering

**Purpose:** Build a local development, testing, and evaluation loop.

**RWX Responsibilities:**
1. Local Docker build with competition-equivalent constraints (`--platform linux/amd64 --cpus 2 --memory 4g`)
2. `make sample` integration for rapid iteration on the 30 sample commits
3. Benchmark automation: run selector, capture score, compare to previous best
4. Regression tracking: ensure changes improve rather than degrade performance
5. Build-time map generation automation
6. Submission preparation and validation

**Harness Components:**
- `build.sh`: Build Docker image with precomputed maps
- `test.sh`: Run selector on sample commits with local scorer
- `benchmark.py`: Run multiple selector variants, compare scores
- `validate.py`: Validate output format against all 8 rules
- `submit.sh`: Prepare and trigger submission

**Expected Benefit:** 10–50x faster iteration than submitting to the competition platform. Local validation catches errors before submission.

**Verification:** Harness scripts tested and functional in Phase 2.

---

### CORE MODE 6 — Graph Engineering

**Purpose:** Design, construct, and optimize the static analysis dependency graphs.

**RWX Responsibilities:**
1. **Import Graph:** Map each source module to the test modules that import it (directly or transitively)
2. **Coverage Map:** Map each source line to the set of tests that execute it
3. **Call Graph:** Map each function to the tests that call it (directly or transitively)
4. **Fixture Map:** Map each fixture to the tests that depend on it
5. **Reverse Indexes:** For each of the above, build reverse lookups (test → source dependencies)

**Graph Data Structures:**
```python
# Import graph
import_graph: Dict[str, Set[str]]  # module -> set of importing modules
reverse_import_graph: Dict[str, Set[str]]  # module -> set of modules it imports

# Coverage map
coverage_map: Dict[str, Dict[int, Set[int]]]  # file -> line -> set of test numbers
# Or more compact: file -> line -> bitset of test numbers

# Call graph
call_graph: Dict[str, Set[str]]  # function -> set of calling functions
reverse_call_graph: Dict[str, Set[str]]  # function -> set of called functions

# Fixture map
fixture_map: Dict[str, Set[int]]  # fixture name -> set of test numbers
```

**Expected Benefit:** Multi-layer fusion provides the highest recall for test selection, directly preventing the 300s miss penalty.

**Verification:** Layer recall measured on sample commits; overlap between layers quantified.

---

### CORE MODE 7 — Dual-Layer Integration

**Purpose:** Ensure development-time capabilities correctly translate to product-time artifacts.

**RWX Development-Time Layer:**
- High-tier LLMs design architecture and review code
- Multi-agent council makes strategic decisions
- Research papers inform algorithm selection
- Skills and tools accelerate development
- Harness automates testing and benchmarking
- Graphs are designed, constructed, and validated
- Memory preserves decisions and knowledge
- Orchestration manages protocol sequence

**RWX Product-Time Layer:**
- Lightweight Python selector (no AI, no agents, no network)
- Precomputed maps loaded from JSON files (built at build time)
- Deterministic patch parsing and test selection
- Greedy worker scheduling
- JSON output generation
- No runtime dependencies on development infrastructure

**Critical Translation Points:**
1. LLM-designed architecture → Python code implementing that architecture
2. Research paper algorithms → Concrete implementations with verified correctness
3. Graph designs → Serialized JSON maps committed to repository
4. Agent decisions → Code comments and documentation in the selector
5. Harness validation → Output format compliance guaranteed by the selector

**Expected Benefit:** The product is compliant, lightweight, and deterministic while the development process leverages maximum intelligence.

**Verification:** Product container builds and runs successfully with no network access; output passes all validation rules.

---

### FOUNDATION 8 — Memory and State Engineering

**Purpose:** Maintain persistent, coherent project state across all agents and sessions.

**RWX Responsibilities:**
1. Decision records (DECISIONS.md): Why we chose multi-layer fusion, conservative selection, etc.
2. Risk register (RISKS.md): Known risks and mitigations
3. Source traceability (SOURCE_REGISTER.csv, requirement traceability): Every claim has a source
4. Protocol log (EXECUTION_HISTORY.md): What was done, when, by whom
5. Intelligence dossiers (08_, 09_, 10_ directories): Comprehensive competition knowledge
6. Manifest (MANIFEST.json): Project structure and file inventory

**Expected Benefit:** Prevents agents from working with contradictory information; preserves institutional knowledge; enables seamless handoff between agents.

**Verification:** All documents are coherent, cross-referenced, and up to date.

---

### FOUNDATION 9 — Deterministic Orchestration and Control

**Purpose:** Manage the protocol sequence and execution state.

**RWX Responsibilities:**
1. Protocol sequencing: P01 → P02 → P03 → P04 → P05 → P06 → P07 → P08 → P09 → P10 → P11
2. State machine: Each protocol has states (NOT_STARTED, IN_PROGRESS, COMPLETE, BLOCKED)
3. Integration gates: P05 cannot start until P02–P04 are complete; implementation cannot start until P05 is complete
4. Task scheduling: Prioritize critical path items (build-time coverage recording)
5. Failure recovery: If a protocol fails, determine whether to retry, pivot, or proceed
6. Observability: Track progress, bottlenecks, and blockers

**Protocol State Machine:**
```
P01 [COMPLETE] → P02 [COMPLETE] → P03 [COMPLETE] → P04 [COMPLETE] → P05 [READY]
                                                                    ↓
                                                          Implementation [BLOCKED]
                                                                    ↓
                                                          P06–P11 [BLOCKED]
```

**Expected Benefit:** Prevents chaotic parallel execution; ensures critical path is always clear; enables rational pivot decisions.

**Verification:** EXECUTION_HISTORY.md records protocol states and transitions.
