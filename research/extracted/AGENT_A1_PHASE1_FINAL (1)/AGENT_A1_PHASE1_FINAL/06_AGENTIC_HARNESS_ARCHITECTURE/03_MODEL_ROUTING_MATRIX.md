# RWX Blast Radius — Model Routing Matrix

**Protocol:** P06 — Core Mode 6
**Date:** 2026-11-21

---

## 1. Routing Philosophy

Tasks are assigned to models based on difficulty, responsibility, and cost-effectiveness. The routing system ensures that high-capability models handle complex reasoning while medium-tier models execute bounded tasks efficiently.

**Core principle:** Route to the minimum-capability model that can reliably complete the task. Reserve the highest-capability model for tasks where its reasoning quality materially affects the outcome.

---

## 2. Task Classification System

### Tier 1 — High-Capability Tasks
**Characteristics:**
- Require deep architectural reasoning
- Involve tradeoff analysis with incomplete information
- Affect the core algorithm or system design
- Require adversarial review or critical evaluation
- Have > 10-second impact on final score

**Examples for RWX:**
- Algorithm architecture decisions (selection strategy, layer fusion)
- Risk stratification threshold calibration
- Worker scheduling optimization strategy
- Safety vs precision tradeoff analysis
- Research synthesis and hypothesis evaluation
- Final code review before submission

### Tier 2 — Specialist Tasks
**Characteristics:**
- Require domain-specific knowledge (Python AST, graph algorithms, Docker)
- Are bounded in scope but technically complex
- Require careful analysis but not broad architectural reasoning
- Can be validated with objective criteria

**Examples for RWX:**
- Python AST parsing and name extraction
- Graph construction and reachability algorithms
- Coverage map processing and optimization
- Docker build configuration and optimization
- Performance benchmarking and profiling
- Security and compliance auditing

### Tier 3 — Medium-Tier Execution Tasks
**Characteristics:**
- Well-defined inputs and outputs
- Bounded scope with clear acceptance criteria
- Primarily implementation and documentation
- Can be verified with tests or inspection

**Examples for RWX:**
- Writing selector.py core functions
- Creating JSON map serializers
- Writing test cases for the selector
- Documentation of algorithms and maps
- Data preparation and format conversion
- Refactoring and code cleanup

### Tier 4 — Mechanical Tasks
**Characteristics:**
- Fully deterministic
- No reasoning required
- Repetitive or formulaic
- Can be scripted or templated

**Examples for RWX:**
- File validation (exists, size, format)
- JSON schema validation
- Running predefined test commands
- Generating boilerplate code from templates
- Counting lines, files, or tests
- Formatting and linting

---

## 3. Model Routing Matrix

| Task Type | Primary Model | Fallback Model | Escalation Trigger | Context Budget |
|---|---|---|---|---|
| **Tier 1: Architecture & Algorithm** | Claude 4 Opus | Claude 4 Sonnet | Disagreement on safety-critical decision | High (full reasoning) |
| **Tier 1: Research Synthesis** | Claude 4 Opus | Claude 4 Sonnet | Research findings conflict | High |
| **Tier 1: Final Code Review** | Claude 4 Opus | Claude 4 Sonnet | Critical bug found | High |
| **Tier 2: Python AST Analysis** | Claude 4 Sonnet | Claude 4 Opus | Complex dynamic feature handling | Medium-High |
| **Tier 2: Graph Algorithms** | Claude 4 Sonnet | Claude 4 Opus | Performance or correctness concern | Medium-High |
| **Tier 2: Docker/Systems** | Claude 4 Sonnet | Claude 4 Opus | Build failure or complex cross-platform issue | Medium |
| **Tier 2: Performance Analysis** | Claude 4 Sonnet | Claude 4 Opus | Unexpected benchmark results | Medium |
| **Tier 2: Security/Compliance** | Claude 4 Sonnet | Claude 4 Opus | License or rule ambiguity | Medium |
| **Tier 3: Implementation** | Claude 4 Sonnet | Claude 4 Haiku | Code structure is simple and well-defined | Medium |
| **Tier 3: Testing** | Claude 4 Sonnet | Claude 4 Haiku | Test logic is straightforward | Medium |
| **Tier 3: Documentation** | Claude 4 Sonnet | Claude 4 Haiku | Technical accuracy required | Low-Medium |
| **Tier 4: Validation** | Claude 4 Haiku | Claude 4 Sonnet | Validation reveals unexpected issue | Low |
| **Tier 4: Formatting** | Script/Tool | Claude 4 Haiku | Tool fails | Minimal |
| **Tier 4: Metrics Collection** | Script/Tool | Claude 4 Haiku | Script error | Minimal |

---

## 4. Escalation Rules

### Automatic Escalation Triggers
1. **Safety-critical disagreement:** If two models disagree on a decision that affects the 300-second miss penalty, escalate to A1 (Chief Orchestrator)
2. **Unexpected failure:** If a Tier 3 or 4 task fails twice, escalate to Tier 2 or 1
3. **Performance anomaly:** If benchmark results deviate > 20% from expected, escalate to Tier 2
4. **Compliance concern:** If any agent identifies a potential rule violation, escalate immediately to A1 and A7
5. **Build failure:** If Docker build fails after two attempts, escalate to A3 (Systems) + A1

### Escalation Process
1. Agent identifies escalation trigger
2. Agent documents the issue with specific evidence
3. Agent notifies A1 with task ID, failure reason, and attempted fixes
4. A1 assigns the escalated task to the appropriate higher-tier model
5. Higher-tier model produces resolution with reasoning
6. A1 records the resolution and any architectural implications in DECISIONS.md

---

## 5. Output Contracts

Every task, regardless of tier, must produce:
1. **Output artifact:** The primary deliverable (code, document, data)
2. **Completion summary:** What was done, key decisions made, any issues encountered
3. **Verification evidence:** How the output was validated (tests, inspection, comparison)
4. **Handoff notes:** What the next agent needs to know

### Tier-Specific Contracts

| Tier | Output Requirements | Review Required |
|---|---|---|
| Tier 1 | Full reasoning documented; alternatives considered; risks identified | A1 + A2 (Research) or A7 (Code) |
| Tier 2 | Technical approach documented; edge cases handled; tests included | A1 or domain peer (A4 for graph, A3 for Docker, etc.) |
| Tier 3 | Code follows project style; functions documented; unit tests included | A7 (QA) or automated tests |
| Tier 4 | Script runs successfully; output validated; error handling included | Automated validation or A7 spot-check |

---

## 6. Context Budget Management

### Context Allocation by Tier

| Tier | Max Conversation Turns | Skill Loading | Research Reference |
|---|---|---|---|
| Tier 1 | Unlimited (within model limits) | All relevant skills | Full dossier access |
| Tier 2 | 20–30 turns | Domain-specific skills | Relevant research files |
| Tier 3 | 10–20 turns | Task-specific skills | Implementation notes only |
| Tier 4 | 5–10 turns | None (scripted where possible) | None |

### Context Conservation Strategies
1. **Subagents for exploration:** When a task requires reading many files, use a subagent to explore and return a summary
2. **Compact before major decisions:** Use `/compact` to free context before architectural discussions
3. **Reference, don't paste:** Link to research files rather than pasting their contents
4. **Skill descriptions only:** Load skill descriptions at session start; full content loads on use
5. **Hooks for zero-cost automation:** Use PreToolUse hooks for validation that doesn't consume context

---

## 7. Concrete Routing Examples for RWX

### Example 1: Design the test selection algorithm
- **Task type:** Tier 1 — Architecture & Algorithm
- **Primary model:** Claude 4 Opus
- **Skills:** Agent Skills (spec, plan, build), Superpowers (planning methodology)
- **Context:** Full P05 research dossier, DECISIONS.md, RISKS.md
- **Output:** Algorithm design document with pseudocode, complexity analysis, and safety argument
- **Review:** A1 + A2 + A7

### Example 2: Implement the import graph parser
- **Task type:** Tier 2 — Python AST Analysis
- **Primary model:** Claude 4 Sonnet
- **Skills:** Agent Skills (build, test)
- **Context:** 06_STATIC_ANALYSIS_RESEARCH.md, sqlglot source structure
- **Output:** `import_graph.py` with AST parsing, graph construction, JSON serialization
- **Review:** A4 (Graph Engineer) + A7 (QA)

### Example 3: Write the worker scheduling function
- **Task type:** Tier 3 — Implementation
- **Primary model:** Claude 4 Sonnet
- **Skills:** Agent Skills (build)
- **Context:** 10_TEST_SCHEDULING_RESEARCH.md (LPT algorithm specification)
- **Output:** `scheduler.py` with greedy LPT implementation
- **Review:** A6 (Algorithm Engineer) + automated tests

### Example 4: Validate output JSON format
- **Task type:** Tier 4 — Validation
- **Primary model:** Script (Python validator)
- **Fallback:** Claude 4 Haiku
- **Context:** None (script is self-contained)
- **Output:** Pass/fail with specific rule violations
- **Review:** Automated

### Example 5: Calibrate risk stratification thresholds
- **Task type:** Tier 1 — Architecture & Algorithm
- **Primary model:** Claude 4 Opus
- **Skills:** Superpowers, ECC
- **Context:** 09_RISK_AND_SAFETY_MODELS.md, sample commit analysis, E5 experiment results
- **Output:** Calibrated `risk_thresholds.json` with justification
- **Review:** A1 + A5 (Performance) + A7 (QA)

---

## 8. Cost-Effectiveness Guidelines

### When to Use Claude 4 Opus
- Architectural decisions with > 10s score impact
- Safety-critical algorithm design
- Research synthesis requiring cross-paper reasoning
- Final review before submission
- Debugging complex, non-obvious failures

### When to Use Claude 4 Sonnet
- Most implementation tasks
- Specialist analysis (AST, graphs, performance)
- Code review
- Test design
- Documentation

### When to Use Claude 4 Haiku
- Simple validation tasks
- Format checking
- Routine documentation
- Mechanical transformations
- Quick clarifications

### When to Use Scripts/Tools
- File existence and size checks
- JSON validation
- Line counting
- Format conversion
- Deterministic data processing

---

## 9. Routing Decision Flowchart

```
Is the task fully deterministic and scriptable?
├── YES → Use script/tool (Tier 4)
└── NO → Does it require domain expertise beyond basic coding?
    ├── NO → Tier 3 (Sonnet)
    └── YES → Does it affect core architecture or safety?
        ├── NO → Tier 2 (Sonnet, escalate to Opus if complex)
        └── YES → Tier 1 (Opus, with Sonnet adversarial review)
```
