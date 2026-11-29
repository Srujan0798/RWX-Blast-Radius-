# RWX Blast Radius — Nine-Part Operating Architecture

**Protocol:** P06 — Core Mode 2
**Date:** 2026-11-21

---

## OVERVIEW

This document defines the complete 9-part operating architecture for building the RWX Blast Radius submission. Each layer has defined responsibilities, inputs, outputs, interfaces, state, failure handling, security boundaries, dependencies, and implementation candidates.

The architecture is designed for one purpose: maximize verified engineering output per unit of time and resources toward a first-place submission.

---

## LAYER 1 — COMMAND AND DECISION AUTHORITY

### Responsibility
Central authority controlling architecture, project state, task ownership, integration approval, and final decisions. The single source of truth for what the system is building and why.

### Owner
A1 — Chief Orchestrator (Human operator + Claude Code main session)

### Inputs
- Competition rules and specifications
- Research findings (P01–P05)
- Experiment results (Phase 2)
- Agent reports and outputs
- Leaderboard data
- Time and resource constraints

### Outputs
- Architectural decisions (DECISIONS.md)
- Task assignments and priorities
- Integration approval
- Go/no-go decisions for experiments
- Final submission authorization

### Interface
- Conversational direction to Claude Code main session
- CLAUDE.md rules file (persistent instructions)
- Task queue updates (Markdown/JSON)
- Decision records (DECISIONS.md)

### State
- Current protocol phase
- Active workstreams
- Pending decisions
- Risk register status
- Time budget remaining

### Failure Handling
- If an agent fails: reassign task, document failure, adjust timeline
- If an experiment fails: trigger pivot per go/no-go decision
- If time is critically short: escalate to minimum viable submission
- If leaderboard changes significantly: reassess optimization targets

### Security Boundary
- Controls all integration points
- Approves all changes to shared architecture
- Owns the main branch
- No agent modifies DECISIONS.md or RISKS.md without A1 approval

### Dependencies
- Layer 2 (Intelligence Council) for critical architectural decisions
- Layer 3 (Agent Runtime) for task execution status
- Layer 6 (Memory) for project state
- Layer 8 (Evaluation) for metrics

### Implementation
- Human operator as ultimate authority
- Claude Code main session as execution interface
- CLAUDE.md as persistent instruction set
- Markdown files as decision and state records

---

## LAYER 2 — MULTI-MODEL INTELLIGENCE COUNCIL

### Responsibility
Independent reasoning, adversarial review, and evidence-based synthesis for critical architectural and algorithmic decisions. NOT a voting body. NOT used for routine implementation.

### Owner
A2 — Research Lead + Claude Code main session with subagent delegation

### When to Use the Council
Use the council ONLY for decisions meeting ALL of the following criteria:
1. The decision affects the core architecture or algorithm
2. The decision is irreversible or costly to reverse
3. There is genuine uncertainty about the best approach
4. The decision has > 10-second impact on the final score

### When NOT to Use the Council
- Routine implementation tasks (single model is sufficient)
- Tasks with clear, deterministic answers
- Tasks where the research already provides a clear answer
- Time-critical tasks where council deliberation would cause delay

### Council Composition
**Primary Model:** Claude 4 Opus (or highest available Claude model)
- Role: Primary reasoning, synthesis, final recommendation
- Used for: Architecture decisions, algorithm design, integration

**Adversarial Reviewer:** Claude 4 Sonnet (or secondary model)
- Role: Challenge assumptions, identify failure modes, propose alternatives
- Used for: Pre-decision review, risk analysis, what-if scenarios

**External Reference:** Research papers and official documentation
- Role: Ground truth for algorithmic and architectural claims
- Used for: Verifying that decisions are evidence-based

### Council Process
1. A1 defines the decision question and constraints
2. Primary model reasons through the problem independently
3. Adversarial reviewer identifies gaps, risks, and alternatives
4. Primary model synthesizes and produces final recommendation
5. A1 makes the decision and records it in DECISIONS.md
6. Decision is binding; no agent may override without A1 approval

### Disagreement Resolution
- Evidence wins: the position with stronger research evidence prevails
- Safety wins: when in doubt, choose the more conservative/safer option
- Experiment wins: if models disagree and evidence is insufficient, run an experiment
- A1 decides: if all else fails, the Chief Orchestrator makes the call

### Interface
- Subagent spawning for independent reasoning tasks
- Research dossier references (P01–P05)
- Decision templates (DECISIONS.md format)

### State
- Active deliberations
- Decision history
- Evidence references

### Failure Handling
- If models disagree irreconcilably: run experiment or choose conservative option
- If research is insufficient: flag for additional research (time permitting)
- If council deliberation takes too long: time-box and make best-effort decision

### Security Boundary
- Council deliberations are advisory only
- Final decisions rest with A1
- No model can override a recorded decision without A1 approval

### Dependencies
- Layer 1 (A1 authority)
- Layer 3 (Agent outputs for context)
- Layer 6 (Research memory)

### Implementation
- Claude Code main session for primary reasoning
- Claude Code subagents for adversarial review (when needed)
- Research dossier as evidence base

---

## LAYER 3 — HIERARCHICAL AGENT RUNTIME

### Responsibility
Execute tasks according to the 7-agent hierarchy with defined responsibilities, bounded domains, and explicit handoff protocols.

### Owner
A1 — Chief Orchestrator delegates to A2–A7

### Agent Hierarchy

| Agent | Role | Model Tier | Primary Skills | Bounded Domain |
|---|---|---|---|---|
| A1 | Chief Orchestrator | High | All | Architecture, integration, decisions |
| A2 | Research Lead | High | REA, Graphify, Understand Anything | Research synthesis, evidence evaluation |
| A3 | Systems Engineer | Specialist | gstack, GSD | Docker, build, CI/CD, infrastructure |
| A4 | Graph Engineer | Specialist | Graphify, Archify | Static analysis, graph construction, AST parsing |
| A5 | Performance Engineer | Specialist | GSD, BMAD Method | Benchmarking, optimization, profiling |
| A6 | Algorithm/Selector Engineer | Specialist | ECC, Agent Skills | Test selection, worker scheduling, risk stratification |
| A7 | QA/Compliance Engineer | Specialist | Agent Skills, Superpowers | Validation, compliance, security, output verification |

### Delegation Contracts
Each task assignment includes:
1. Task ID and name
2. Objective (what to achieve)
3. Inputs (what to start with)
4. Outputs (what to produce)
5. Acceptance criteria (how to verify)
6. Deadline (when it's due)
7. Dependencies (what must complete first)
8. Review requirement (who reviews the output)

### Handoff Protocol
1. Producing agent writes output to designated file
2. Producing agent updates task status in task queue
3. Producing agent notifies A1 of completion
4. A1 assigns review to appropriate agent (often A7)
5. Reviewing agent validates against acceptance criteria
6. If accepted: A1 marks task complete, triggers dependent tasks
7. If rejected: A1 returns to producing agent with feedback

### Parallel Execution
- A3 (Systems) and A4 (Graph) can work in parallel during build-time map construction
- A5 (Performance) and A6 (Algorithm) can work in parallel during selector development
- A2 (Research) and A7 (QA) can work in parallel on validation and documentation
- A1 coordinates integration points where parallel workstreams merge

### Interface
- Task queue (Markdown/JSON)
- File-based outputs (each agent writes to designated directory)
- Status updates via conversation
- Integration checkpoints via A1

### State
- Active tasks per agent
- Completed tasks
- Blocked tasks and reasons
- Agent availability

### Failure Handling
- If agent output fails review: return to agent with specific feedback
- If agent is blocked: A1 reassigns or removes dependency
- If agent exceeds deadline: A1 evaluates whether to continue, cut scope, or reassign
- If agent produces incorrect output: A1 triggers correction and root cause analysis

### Security Boundary
- Agents cannot modify each other's outputs without A1 approval
- Agents cannot change architectural decisions
- Agents work in bounded domains only

### Dependencies
- Layer 1 (A1 authority and task assignment)
- Layer 4 (Skills and tools)
- Layer 6 (Memory for project state)
- Layer 7 (Task graph for dependencies)

### Implementation
- Claude Code main session for A1
- Claude Code subagents for A2–A7 (when parallel execution is needed)
- File-based outputs for agent deliverables
- Task queue for coordination

---

## LAYER 4 — SKILL, TOOL AND PLUGIN REGISTRY

### Responsibility
Provide reusable specialized procedures loaded on demand for specific responsibilities. Only load skills relevant to the current task.

### Owner
A1 — Chief Orchestrator approves skill activation; agents request skills as needed

### Active Skills (8 of 30)

| Skill | Repository | Activation Condition | RWX Value |
|---|---|---|---|
| Agent Skills | addyosmani/agent-skills | Any implementation task | Senior engineer workflow (spec, plan, build, test, review, ship) |
| Superpowers | obra/superpowers | Architecture and planning | Full dev methodology with test-driven execution |
| ECC | affaan-m/ECC | All tasks | Agent harness optimization, skills, instincts, settings |
| Karpathy Skills | multica-ai/andrej-karpathy-skills | Code implementation | Four principles: think before coding, simplicity first, surgical changes, goal-driven |
| Ponytail | DietrichGebert/ponytail | Code implementation | Write only necessary code, 53% less code, 45% fewer tokens |
| gstack | garrytan/gstack | Project engineering | Virtual eng team: product, design, eng, QA, security, release |
| GSD | open-gsd/gsd-core | Project execution | Spec-driven loop: discuss, plan, execute, verify, ship |
| BMAD Method | bmad-code-org/BMAD-METHOD | Architecture planning | Agile team roles: analyst, PM, architect, developer |

### Ignored Skills (22 of 30)

| Skill | Reason for Exclusion |
|---|---|
| Matt Pocock Skills | TypeScript-focused; RWX is Python |
| REA | Research already completed in P01–P05 |
| Graphify | Graph concepts already captured in P04–P05 |
| Agent Reach | Not needed for single-project competition |
| Understand Anything | Research synthesis already handled by A2 |
| Career Ops | Irrelevant to competition |
| Last 30 Days | Irrelevant to competition |
| Claude-Mem | Claude auto memory replaces this |
| Headroom | Context compression not needed at our scale |
| UI UX Pro Max | No UI component in RWX submission |
| Taste | Design-focused; not applicable |
| Archify | Architecture already defined in P04–P06 |
| Impeccable | Quality standards already defined |
| PPT Master | No presentations needed |
| Diagram Design | Documentation is sufficient |
| Anthropic Skills | General-purpose; not RWX-specific |
| OpenMontage | Not needed for single project |
| HyperFrames | Not needed for this competition |
| Humanizer | Not applicable |
| I Have ADHD | Not applicable |
| Marketing Skills | Not applicable |

### Skill Activation Rules
1. Agent requests skill activation for a task
2. A1 approves if skill is in the active list
3. Skill loads on demand (low context cost)
4. Skill description is available at session start; full content loads when used
5. `disable-model-invocation: true` can be set for skills that should not add to context

### Tool Registry

| Tool Category | Tools | Used By | Purpose |
|---|---|---|---|
| File operations | Read, Edit, Write, Glob, Grep | All agents | Code and document manipulation |
| Shell execution | Bash | A3, A5, A7 | Build, test, benchmark, validation |
| Web search | Web search, Web fetch | A2 | Research and documentation verification |
| Code execution | Python execution | A4, A5, A6 | Prototyping, analysis, map generation |
| Subagents | Agent tool | A1 | Parallel task delegation |
| MCP | MCP tool invocations | Optional | External tool access during development |

### Plugin and MCP Integration
- MCP servers provide external tool access (e.g., database, API clients)
- Only activate MCP servers when needed (low context cost until used)
- MCP tool names loaded at session start; full schemas on demand

### Interface
- Skill files in `~/.claude/skills/` or project-level skills
- CLAUDE.md references for skill activation
- Tool calls via Claude Code tool system

### State
- Active skills per session
- Skill usage history
- Tool call records

### Failure Handling
- If skill fails to load: fall back to manual instructions
- If tool call fails: retry with modified parameters or escalate to A1
- If MCP server unavailable: disable and use alternative approach

### Security Boundary
- Skills cannot override A1 decisions
- Tools respect approval settings (`--always-approve` in headless mode)
- MCP servers run with local permissions only

### Dependencies
- Layer 1 (A1 approves skill activation)
- Layer 3 (agents use skills)
- Claude Code skill system

### Implementation
- Claude Code skills directory
- CLAUDE.md skill references
- MCP server configuration (if needed)

---

## LAYER 5 — HARNESS AND EXECUTION ENVIRONMENT

### Responsibility
Provide a controlled environment for task execution, tool calling, failure recovery, and reproducible builds.

### Owner
A3 — Systems Engineer

### Development-Time Harness

| Mode | Use Case | Command |
|---|---|---|
| Interactive | Architecture, debugging, integration | `claude` |
| Headless (one-shot) | Scripted tasks, CI/CD | `claude -p "prompt" --allowedTools "..."` |
| Headless (continued) | Multi-step scripted workflows | `claude -p "prompt" --continue` |
| Subagent | Parallel research or implementation | Spawned via Agent tool |
| Agent SDK (Python) | Programmatic control | `from claude_code import Agent` |

### Execution Environment

| Environment | Purpose | Constraints |
|---|---|---|
| Local (MacBook M4 Pro) | Development, prototyping, local testing | 24GB RAM, ARM64, no network restrictions |
| Docker (linux/amd64) | Build-time environment, submission container | 4 CPU, 8GB RAM, 10min build limit, network available |
| Docker (linux/amd64, runtime) | Scoring environment | 2 CPU, 4GB RAM, 3min batch, no network, /tmp 64MB |

### Reproducibility Requirements
- All builds must be reproducible from clean state
- Docker build with `--no-cache` must succeed
- Selector output must be deterministic (same input → same output)
- All dependencies must be pinned

### Failure Recovery
- If build fails: inspect logs, fix issue, retry
- If selector crashes: capture traceback, fix, re-run on sample set
- If experiment produces unexpected results: document, analyze, adjust hypothesis
- If agent produces invalid output: reject, provide feedback, retry

### Interface
- `claude -p` for scripted execution
- `docker build` for container builds
- `docker run` for local scoring simulation
- Shell scripts for repeatable workflows

### State
- Build status (success/failure)
- Last build timestamp
- Build artifacts
- Execution logs

### Security Boundary
- Local execution has full machine access
- Docker build has network access but limited to build time
- Docker runtime has no network, restricted CPU/memory
- No secrets in repository (API keys, tokens)

### Dependencies
- Layer 1 (A1 approves build and submission)
- Layer 3 (agents execute tasks in harness)
- Layer 7 (task graph drives execution)

### Implementation
- Claude Code CLI (interactive and headless)
- Docker for build and runtime environments
- Shell scripts for repeatable workflows
- Git for version control and rollback

---

## LAYER 6 — MEMORY AND PROJECT STATE

### Responsibility
Persistent intelligence across sessions, agents, and workstreams. Every agent works from a known project state.

### Owner
A1 — Chief Orchestrator maintains authoritative state; Claude auto memory supplements

### Memory Architecture

#### Tier 1: Authoritative Git-Backed Markdown
**Purpose:** Human-readable, version-controlled, auditable source of truth
**Files:**
- `DECISIONS.md` — All architectural and algorithmic decisions
- `RISKS.md` — Risk register with mitigations and status
- `EXECUTION_HISTORY.md` — Protocol completion logs
- `MANIFEST.json` — File inventory with checksums
- `SOURCE_REGISTER.csv` — Source citations and verification status

**Properties:**
- Git version controlled (every change is tracked)
- Human and machine readable
- Survives session restarts
- Authoritative for project state

#### Tier 2: Claude Auto Memory
**Purpose:** Automatic accumulation of learnings, preferences, and project context
**File:** `MEMORY.md` (managed by Claude)
**Types:**
- `user`: role, expertise, working preferences
- `feedback`: corrections and confirmed approaches
- `project`: ongoing work, deadlines, decisions not in code
- `reference`: external information sources

**Properties:**
- First 200 lines or 25KB loaded at session start
- Managed automatically by Claude
- Supplementary to Tier 1 (not authoritative)

#### Tier 3: Structured JSON State
**Purpose:** Machine-readable state for programmatic access
**Files:**
- `MANIFEST.json` — File inventory
- Task queue JSON (if implemented)
- Experiment results JSON

**Properties:**
- Machine parseable
- Updated programmatically
- Used for status dashboards and automation

#### Tier 4: Research Dossier
**Purpose:** Persistent research intelligence
**Directory:** `11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE/`
**Content:** 18 files from P05

**Properties:**
- Reference material for all agents
- Updated when new research is conducted
- Not modified during implementation (read-only reference)

### Memory Update Rules
1. A1 (or designated agent) updates Tier 1 files
2. Claude updates Tier 2 (auto memory) based on session interactions
3. Tier 3 updated programmatically by scripts or agents
4. Tier 4 is append-only (new research added, old research preserved)
5. No agent modifies another agent's outputs without A1 approval
6. All Tier 1 changes are committed to git with descriptive messages

### Interface
- Markdown files for human-readable state
- JSON files for machine-readable state
- Git for version control and history

### State
- Current protocol phase
- Active and completed tasks
- Decision history
- Risk status
- Research inventory

### Failure Handling
- If memory files are corrupted: restore from git
- If auto memory grows too large: compact or archive old entries
- If agents have conflicting state: Tier 1 (git-backed) is authoritative

### Security Boundary
- Memory files contain no secrets
- Git repository is the source of truth
- Auto memory is supplementary, not authoritative

### Dependencies
- Layer 1 (A1 maintains authoritative state)
- Git for version control
- Claude auto memory system

### Implementation
- Markdown files in git repository
- `MEMORY.md` for Claude auto memory
- JSON files for structured state
- Git commits for change tracking

---

## LAYER 7 — TASK GRAPH AND EVENT ORCHESTRATION

### Responsibility
Coordinate execution of interdependent tasks with dependency resolution and critical path tracking.

### Owner
A1 — Chief Orchestrator

### Task Graph Design

For the RWX project, a full DAG engine is unnecessary. A simple task queue with dependency annotations is sufficient because:
1. The project has ~20 major tasks (not thousands)
2. Task dependencies are mostly linear with some parallel branches
3. The critical path is well-defined (build maps → develop selector → validate → submit)
4. Agent count is small (7 agents)

### Task Structure
Each task has:
- Task ID (e.g., T001)
- Name
- Owner (A1–A7)
- Objective
- Dependencies (list of task IDs)
- Required model tier (High/Specialist/Medium)
- Required skills
- Required tools
- Input files
- Output files
- Acceptance criteria
- Deadline (relative to Phase 2 start)
- Status (Pending/Active/Blocked/Complete/Failed)
- Retry policy
- Review requirement (who reviews)

### Task States
```
Pending → Active → Complete → Reviewed → Closed
   ↓         ↓
Blocked   Failed → Retry or Escalate
```

### Parallel Execution Rules
1. Tasks with no uncompleted dependencies can start
2. A3 (Systems) and A4 (Graph) can work in parallel during build-time
3. A5 (Performance) and A6 (Algorithm) can work in parallel during selector development
4. A2 (Research) and A7 (QA) can work in parallel on validation
5. Integration tasks (merging parallel workstreams) require A1 coordination

### Critical Path
```
E1: Coverage build feasibility → E4: Multi-layer fusion → E5: Risk calibration →
E10: Synthetic patch testing → E11: Output validation → E12: Docker reproducibility →
FIRST SUBMISSION
```

### Interface
- Task queue file (Markdown table or JSON)
- Status updates from agents
- A1 coordination messages

### State
- Task statuses
- Dependency graph
- Critical path
- Blocked task reasons

### Failure Handling
- If task fails: retry per retry policy, then escalate to A1
- If dependency fails: dependent tasks become blocked
- If critical path task is delayed: A1 evaluates schedule impact

### Security Boundary
- Only A1 can modify task assignments and priorities
- Agents update status of their own tasks only

### Dependencies
- Layer 1 (A1 authority)
- Layer 3 (agents execute tasks)
- Layer 6 (memory for state persistence)

### Implementation
- Markdown task queue table (simple, human-readable)
- Optional: JSON task graph for programmatic access
- No full DAG engine needed for this project scale

---

## LAYER 8 — EVALUATION AND OBSERVABILITY

### Responsibility
Measure every engineering iteration against objective criteria. The harness learns which workflows are reliable.

### Owner
A5 — Performance Engineer + A7 — QA/Compliance Engineer

### Metrics Tracked

| Metric | How Measured | Target | Owner |
|---|---|---|---|
| Sample set recall | Compare selector output to sample answers | > 90% | A5 |
| Sample set misses | Count commits with any missed failing test | 0 | A5 |
| Sample set simulated cost | Sum of per-commit costs | < 150s | A5 |
| Build time | `time docker build` | < 10 min | A3 |
| Map size | `du -sh maps/` | < 15 MB | A3 |
| Selector runtime | `time python selector.py` for 30 commits | < 30s | A6 |
| Docker image size | `docker images` | < 100 MB | A3 |
| Validation pass rate | Output validation on all test conditions | 100% | A7 |
| Task completion rate | Completed tasks / assigned tasks | > 90% | A1 |
| First-pass correctness | Accepted outputs / total outputs | > 80% | A7 |
| Regression rate | Previously passing tests now failing | 0 | A7 |

### Evaluation Process
1. After each experiment: record metrics in experiment log
2. After each submission: record leaderboard position and score
3. After each major integration: run full validation suite
4. Daily: review metrics dashboard and identify bottlenecks
5. Weekly (if competition continues): assess overall progress vs targets

### Observability Tools
- Experiment logs (Markdown files)
- Metrics dashboard (Markdown table or simple HTML)
- Git history (change tracking)
- Claude Code session history
- Docker build logs

### Interface
- Metrics files in `evaluation/` directory
- Experiment result files
- Leaderboard tracking

### State
- Current metrics values
- Historical metric trends
- Experiment results

### Failure Handling
- If metric degrades: investigate cause, revert if necessary
- If evaluation tool fails: fix and re-run
- If metrics are inconsistent: verify measurement methodology

### Security Boundary
- Metrics are read-only after recording
- No agent modifies past experiment results

### Dependencies
- Layer 3 (agent outputs to measure)
- Layer 5 (harness for execution)
- Layer 6 (memory for persistence)

### Implementation
- Markdown tables for metrics
- Shell scripts for automated measurement
- Git for historical tracking

---

## LAYER 9 — PRODUCT ENGINEERING AND INTEGRATION

### Responsibility
The actual RWX submission: selector program, dependency maps, Docker image. This is what gets submitted to the competition.

### Owner
A6 — Algorithm/Selector Engineer (primary) + A3 — Systems Engineer (Docker) + A7 — QA/Compliance (validation)

### Product Components

#### Component 1: Selector Program (`selector.py`)
- Language: Python 3 (standard library only)
- Input: `patch.diff`, `tests.json`, `maps/*.json`
- Output: `results.json` (valid per 8 rules)
- Responsibilities:
  1. Parse patch to identify changed files, lines, functions
  2. Load precomputed maps (import, coverage, name-based, call graph, fixture)
  3. Run multi-layer fusion to select tests
  4. Apply risk stratification fallback
  5. Schedule tests across workers using greedy LPT
  6. Validate output against all 8 rules
  7. Atomically write results.json

#### Component 2: Dependency Maps (`maps/`)
- `import_graph.json` — Module-level import dependencies
- `coverage_map.json` — Line or function-level coverage (test → code mapping)
- `name_rts_graph.json` — Name-based dependency propagation graph
- `call_graph.json` — Function-level call relationships (supplementary)
- `fixture_map.json` — Test-to-fixture relationships (optional)
- `risk_thresholds.json` — Calibrated risk stratification thresholds

#### Component 3: Docker Configuration
- `Dockerfile` — Build-time and runtime environment
- `requirements.txt` — Empty or minimal (stdlib only)
- `CLAUDE.md` — Not included in submission (development-only)

### Product-Time Constraints
- No network access at runtime
- No external dependencies (stdlib only)
- No AI/LLM at runtime
- Deterministic output
- < 3 minutes execution for 30 commits
- < 20 MB repository size
- < 64 MB /tmp usage

### Integration Process
1. A4 builds maps at build time (Docker build)
2. A6 develops selector algorithm
3. A3 packages into Docker image
4. A7 validates output against all rules
5. A1 approves submission
6. A3 submits to competition

### Interface
- `patch.diff` → `selector.py` → `results.json`
- Docker image as submission artifact

### State
- Selector version
- Map versions
- Docker image tag
- Submission history

### Failure Handling
- If selector crashes: fix and re-validate
- If output is invalid: fix validation logic or selector bug
- If Docker build fails: fix build configuration
- If submission is rejected: analyze rejection reason, fix, resubmit

### Security Boundary
- Product contains no secrets
- Product contains no development-time tools
- Product is deterministic and auditable

### Dependencies
- All layers contribute to the product
- Layer 5 (harness) for build
- Layer 8 (evaluation) for validation

### Implementation
- Python standard library
- JSON for maps
- Docker for packaging

---

## LAYER INTERCONNECTIONS

```
Layer 1 (Authority) ──controls──► All other layers
    │
    ├──► Layer 2 (Council) ──advises──► Layer 1
    │
    ├──► Layer 3 (Agents) ──executes──► Layer 9 (Product)
    │       │
    │       ├──► Layer 4 (Skills) ──enables──► Layer 3
    │       │
    │       ├──► Layer 5 (Harness) ──runs──► Layer 3, Layer 9
    │       │
    │       ├──► Layer 6 (Memory) ──informs──► Layer 1, Layer 3
    │       │
    │       ├──► Layer 7 (Tasks) ──coordinates──► Layer 3
    │       │
    │       └──► Layer 8 (Evaluation) ──measures──► Layer 3, Layer 9
    │
    └──► Layer 9 (Product) ──submits──► Competition
```

---

## KEY PRINCIPLES

1. **Layer 1 is the single source of truth.** No layer overrides A1 decisions.
2. **Development-time sophistication does not cross into product-time.** The submission is simple, deterministic Python.
3. **Skills load on demand.** Never activate all skills simultaneously.
4. **Memory is authoritative in Tier 1 (git-backed).** Auto memory is supplementary.
5. **Task queue is simple, not over-engineered.** No full DAG engine for ~20 tasks.
6. **Evaluation drives decisions.** Every iteration is measured against objective criteria.
7. **Agents are bounded.** Each agent owns a domain and hands off explicitly.
8. **Failure is expected and handled.** Retry, pivot, or escalate — never silently continue.
