# RWX Blast Radius — Capability & Resource Mapping Executive Summary (P04)

**Protocol:** P04 — RWX Capability, Resource & Skill-to-Engineering Mapping
**Agent:** NAMAZU_RESEARCH_01
**Status:** COMPLETE
**Date:** 2026-11-21

---

## Key Findings

### 1. Nine-Part Architecture Mapped to RWX
All nine architectural capabilities have been mapped to concrete RWX engineering responsibilities:

| Core Mode | RWX Responsibility | Primary Agent |
|---|---|---|
| Council of Kangs | Architecture review, adversarial evaluation, algorithm selection | A1 (Strategic Architect) |
| Hierarchical Orchestration | Task delegation, dependency management, integration gates | A1 (Central Orchestrator) |
| Research Integration | Academic paper synthesis, algorithm validation, approach selection | A2 (Research Lead) |
| 30-Skill Inventory | Tool audit, capability activation, integration decisions | A2 (Research Lead) |
| Harness & Loop | Local build/test/eval loop, benchmark automation, regression tracking | A3 (Systems Engineer) |
| Graph Engineering | Import graph, coverage map, call graph, fixture map construction | A4 (Graph Engineer) |
| Dual-Layer Integration | Development-time AI → product-time deterministic selector | A1 + A3 + A4 |
| Memory & State | Decision records, source traceability, architecture knowledge | A2 (Research Lead) |
| Deterministic Orchestration | Protocol sequencing, state machines, execution gates | A1 (Central Orchestrator) |

### 2. Thirty-Skill Audit Results

**HIGH RELEVANCE (8 skills):**
- REA (research synthesis)
- Graphify (graph construction and analysis)
- Agent Reach (agent orchestration)
- Understand Anything (technical comprehension)
- gstack (project scaffolding)
- Caveman (build system management)
- Headroom (resource optimization)
- GSD (execution discipline)

**MEDIUM RELEVANCE (6 skills):**
- Superpowers (general engineering)
- Karpathy Skills (systems thinking)
- Agent Skills (agent design)
- Claude-Mem (memory management)
- BMAD Method (methodical development)
- Archify (architecture design)

**LOW/NO RELEVANCE (16 skills):**
- UI/UX, design, marketing, career, humanizer, ADHD, PPT, etc. — not applicable to a backend test-selection system

**VERDICT:** Only ~14 of 30 skills have meaningful RWX relevance. The rest are domain-mismatched.

### 3. Model Allocation

| Task Tier | Model Role | Examples |
|---|---|---|
| HIGH-INTELLIGENCE | Architecture design, algorithm selection, adversarial review | Overall selector design, risk model design, compliance review |
| MEDIUM-TIER | Implementation, documentation, test creation, static analysis | Patch parsing, graph construction, worker scheduling, output validation |
| LOW-COST | Formatting, file organization, mechanical validation | JSON formatting, CSV generation, checklist maintenance |

**Principle:** Route complex architectural and algorithmic decisions to high-capability models. Route implementation to medium-tier models. Avoid wasting premium model capacity on mechanical tasks.

### 4. Hardware & Compute Plan

**MacBook Pro M4 Pro (24 GB RAM, 512 GB SSD, Apple Silicon):**
- Local Docker builds with `--platform linux/amd64` for competition compatibility
- Parallel local testing with `make sample` for rapid iteration
- Memory budget: 4 GB per Docker container (matches competition runtime)
- Storage budget: 20 MB repo limit enforced locally
- No CUDA required; no GPU dependency

**Key constraint:** Apple Silicon → linux/amd64 cross-compilation required. Docker Desktop handles this.

### 5. Development-Time vs Product-Time Separation

| Capability | Development-Time | Product-Time |
|---|---|---|
| High-tier LLM reasoning | Architecture, review, debugging | NOT embedded — all reasoning precompiled to maps |
| Multi-agent council | Design decisions, risk analysis | NOT embedded — deterministic selector only |
| Research papers | Algorithm selection, validation | Relevant algorithms implemented in code |
| Skills | Agent capabilities, tool use | NOT embedded — only generated artifacts used |
| MCP/plugins | Development automation | NOT embedded — no runtime network |
| Harness | Build/test/eval loop | Only deterministic output generation |
| Graphs | Design, construct, validate | Precomputed maps loaded at runtime |
| Memory | Decision records, knowledge | Only necessary precomputed data |
| Orchestration | Protocol sequencing | Simple deterministic execution flow |

**CRITICAL PRINCIPLE:** The submitted product must be a lightweight, deterministic, network-free container that loads precomputed maps and applies them to patches. All AI/agent infrastructure stays in development.

### 6. Phase 2 Resource Blueprint

**Immediate priorities (Hour 02):**
1. Download starter kit, establish baseline score
2. Test build-time coverage recording (critical path)
3. Build import graph from sqlglot source

**Short-term priorities (Hour 2–8):**
4. Build call graph (if coverage succeeds)
5. Implement patch parser
6. Implement test selector (union of map lookups)
7. Implement worker scheduler
8. Validate on sample set, measure recall and precision

**Medium-term priorities (Hour 8–20):**
9. Add risk stratification
10. Optimize CPU usage
11. Optimize worker scheduling
12. Iterate and submit

**Final priorities (Hour 20–35):**
13. Generalization testing on synthetic patches
14. Output validation hardening
15. Final submission selection and tie-breaking optimization
