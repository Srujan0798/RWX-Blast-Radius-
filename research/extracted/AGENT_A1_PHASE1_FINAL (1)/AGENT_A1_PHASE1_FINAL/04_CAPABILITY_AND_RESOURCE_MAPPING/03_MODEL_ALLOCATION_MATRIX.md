# RWX Blast Radius — Model Allocation Matrix

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Allocation Principle

Not all tasks require frontier-model intelligence. Allocate model capacity based on task complexity, consequence of error, and need for creative reasoning.

**Routing rules:**
1. HIGH-INTELLIGENCE tasks go to the most capable available model
2. MEDIUM-TIER tasks go to capable but cost-effective models
3. LOW-COST tasks go to the fastest/cheapest appropriate option
4. All architectural decisions receive multi-model review (Council of Kangs)
5. Implementation code is reviewed by at least one higher-tier model before submission

---

## 2. Task Classification

### HIGH-INTELLIGENCE TASKS

**Definition:** Tasks requiring deep reasoning, creative problem-solving, adversarial thinking, or high-consequence decisions.

**RWX Examples:**
- Overall selector architecture design (which analysis layers, how they fuse)
- Risk stratification strategy (thresholds, features, conservative vs aggressive)
- Compliance review (ensuring no prohibited lookup tables, auditable architecture)
- Adversarial evaluation (red-team analysis of approach weaknesses)
- Algorithm selection (bin-packing strategy, graph traversal optimization)
- Final submission strategy (which commit to select, when to stop iterating)
- Complex debugging (why is the selector missing tests on specific commits?)
- Research synthesis (interpreting academic papers for practical application)

**Model Requirements:**
- Strong code reasoning
- Ability to hold complex system state
- Adversarial/critical thinking
- Understanding of software engineering principles
- Familiarity with Python, static analysis, graph algorithms

**Recommended Allocation:** Highest-capability model available (e.g., Claude 3.5 Sonnet, GPT-4o, or equivalent)

**Frequency:** ~10–20% of total tasks

---

### MEDIUM-TIER TASKS

**Definition:** Tasks requiring solid technical competence but bounded scope. Implementation, analysis, and documentation within defined constraints.

**RWX Examples:**
- Patch parser implementation (unified diff parsing)
- Graph construction code (import graph, call graph)
- Coverage map processing (parsing coverage.py output)
- Worker scheduler implementation (greedy bin-packing)
- Output generator (JSON formatting, validation)
- Test selector logic (union of map lookups)
- Dockerfile and build script creation
- Local benchmark automation
- Documentation of specific components
- Code review of implementation (first pass)

**Model Requirements:**
- Solid Python coding ability
- Understanding of data structures and algorithms
- Ability to follow architectural specifications
- Attention to detail (correctness matters)

**Recommended Allocation:** Capable coding model (e.g., Claude 3.5 Sonnet, GPT-4o-mini, or equivalent)

**Frequency:** ~60–70% of total tasks

---

### LOW-COST TASKS

**Definition:** Mechanical, repetitive, or low-consequence tasks. Formatting, organization, simple transformations.

**RWX Examples:**
- JSON/CSV formatting and validation
- File organization and naming
- Checklist maintenance
- Simple data transformations (sorting, filtering)
- Template filling (documentation from templates)
- Mechanical code generation (boilerplate, data class definitions)
- Log parsing and summary

**Model Requirements:**
- Basic text processing
- Following explicit instructions
- Consistency

**Recommended Allocation:** Fast, cost-effective model (e.g., Claude 3 Haiku, GPT-3.5-turbo, or equivalent)

**Frequency:** ~15–25% of total tasks

---

## 3. RWX-Specific Task Routing

| Task | Tier | Primary Model | Review Model | Rationale |
|---|---|---|---|---|---|
| Selector architecture design | HIGH | Frontier | Council of Kangs | High-consequence decision; multi-model review prevents blind spots |
| Compliance review | HIGH | Frontier | Second frontier | Rules violation = disqualification; needs rigorous review |
| Risk stratification design | HIGH | Frontier | Council of Kangs | Threshold selection affects miss rate; needs adversarial evaluation |
| Patch parser implementation | MEDIUM | Capable coder | Frontier (review) | Must be fast and correct; parser errors cause invalid output |
| Import graph construction | MEDIUM | Capable coder | Frontier (review) | Graph correctness is foundational |
| Coverage map construction | MEDIUM | Capable coder | Frontier (review) | Most important analysis layer |
| Call graph construction | MEDIUM | Capable coder | Frontier (review) | Supplementary layer; correctness matters |
| Test selector logic | MEDIUM | Capable coder | Frontier (review) | Core algorithm; correctness = zero misses |
| Worker scheduler | MEDIUM | Capable coder | Capable coder (review) | Well-understood bin-packing; lower risk |
| Output validation | MEDIUM | Capable coder | Frontier (review) | Invalid output = rejected submission |
| Dockerfile/build scripts | MEDIUM | Capable coder | Frontier (review) | Build failure = no score |
| Benchmark automation | MEDIUM | Capable coder | Capable coder (review) | Development tooling; correctness important but recoverable |
| Score analysis | MEDIUM | Capable coder | Capable coder (review) | Data analysis; errors are detectable |
| Documentation | MEDIUM | Capable coder | Capable coder (review) | Important for compliance but not score-critical |
| JSON formatting | LOW | Fast model | Capable coder (spot check) | Mechanical; low consequence |
| File organization | LOW | Fast model | None | Mechanical; errors easily fixed |
| Checklist maintenance | LOW | Fast model | None | Administrative |
| Log summarization | LOW | Fast model | None | Informational only |

---

## 4. Council of Kangs Activation Rules

The Council of Kangs (multi-model review) is activated for:

**ALWAYS (Critical Decisions):**
- Final architecture approval before implementation begins
- Compliance review before each submission
- Final submission selection (which commit to score)
- Any decision to change the core approach (e.g., dropping a map layer)

**CONDITIONALLY (Significant Decisions):**
- Risk stratification threshold selection (if evidence is ambiguous)
- Algorithm change with > 5s expected score impact
- Response to unexpected benchmark results (e.g., selector missing tests)
- Build-time coverage recording failure (pivot decision)

**NEVER (Routine Tasks):**
- Code implementation of approved architecture
- Mechanical testing and validation
- Documentation generation
- File management

---

## 5. Model Quality vs Cost Tradeoff

### When to Use the Most Capable Model
1. The decision affects the entire approach (architecture, algorithm selection)
2. The decision has compliance implications (prohibited vs permitted approaches)
3. The decision is irreversible or expensive to change (build-time map generation strategy)
4. The problem requires creative reasoning (novel optimization, unexpected failure analysis)

### When to Use a Medium-Tier Model
1. The task is well-specified with clear requirements
2. The output will be reviewed before use
3. Errors are detectable and fixable
4. The task is implementation, not design

### When to Use a Low-Cost Model
1. The task is purely mechanical
2. The output has low consequence
3. Errors are obvious and easily corrected
4. Speed is more important than quality

---

## 6. Context Management

**High-intelligence tasks** require full context:
- Competition rules and constraints
- Current architecture decisions
- Known risks and mitigations
- Research findings
- Competitive landscape

**Medium-tier tasks** require bounded context:
- Specific component requirements
- Interface contracts
- Acceptance criteria
- Relevant code examples

**Low-cost tasks** require minimal context:
- Explicit instructions
- Input data
- Expected output format

**Context compression strategy:**
- Maintain a "briefing document" with essential context for each agent
- Reference dossier sections rather than duplicating content
- Use structured prompts with clear sections (MISSION, CONSTRAINTS, ACCEPTANCE)
