# RWX Blast Radius — Agentic Harness and Orchestration Executive Summary

**Protocol:** P06
**Date:** 2026-11-21
**Agent:** NAMAZU_RESEARCH_01

---

## 1. Mission Summary

P06 investigated the agentic ecosystem, harness engineering, and autonomous development architecture required to build the RWX Blast Radius submission efficiently and reliably. The objective was not to assemble every available AI tool, but to design a focused, practical operating environment that maximizes verified engineering output per unit of time.

**Core finding:** A lightweight, Claude Code-centric development harness with strategic use of subagents, skills, and persistent memory provides the best balance of capability, speed, and reliability for the remaining ~35 hours of competition time. Complex multi-model councils and experimental agent teams add coordination overhead that exceeds their value in a time-bounded single-project context.

---

## 2. Agentic Ecosystem Comparison

Four major agentic environments were investigated:

### Claude Code (Anthropic)
**Status:** PRIMARY DEVELOPMENT HARNESS
**Evidence:** Official documentation at code.claude.com; Agent SDK with CLI and Python/TS APIs; subagents; skills; hooks; MCP; auto memory; headless mode; parallel tool execution <source-chip title="Claude Code Docs" url="https://code.claude.com/docs/en/how-claude-code-works" />
**Strengths for RWX:**
- Headless mode (`claude -p`) for scripted/CI execution
- Subagents with isolated context for parallel research and implementation
- Skills load on demand (low context cost)
- Hooks have zero context cost
- Auto memory (MEMORY.md) persists across sessions
- Agent SDK available as Python package for programmatic control
- Parallel tool execution (read-only tools concurrent, write tools sequential)
- Five parallel execution modes: subagents, agent view, agent teams, dynamic workflows, projects
**Weaknesses:** Cloud features may not be available in all environments; agent teams are experimental
**RWX Fit:** EXCELLENT — Already the user's primary interface; headless mode enables scripted execution; subagents enable parallel workstreams

### Grok Build / xAI CLI
**Status:** SECONDARY REFERENCE
**Evidence:** Official docs at docs.x.ai/build; GitHub xAI-org/grok-build; ACP protocol; subagents in parallel; worktree integration; headless mode <source-chip title="xAI Docs" url="https://docs.x.ai/build/overview" />
**Strengths:** Subagents work in parallel; deep worktree integration; TUI and headless modes; skills/plugins/hooks/MCP
**Weaknesses:** Requires xAI API key; less mature ecosystem; control plane lives on a server (some operations require network)
**RWX Fit:** LIMITED — Good reference for subagent patterns, but not our primary harness

### Hermes Agent (NousResearch)
**Status:** REFERENCE ONLY
**Evidence:** Official docs at hermes-agent.nousresearch.com; open source; 70+ tools; SQLite sessions; 18+ providers; prompt caching; context compression <source-chip title="Hermes Agent Docs" url="https://hermes-agent.nousresearch.com/docs" />
**Strengths:** Open source; 70+ tools; multi-provider support; SQLite persistence; context compression
**Weaknesses:** More complex setup; not directly integrated with our current workflow; 18+ providers is overkill for single-project use
**RWX Fit:** LOW — Good architectural reference for harness design, but unnecessary for our scope

### DeepSeek Harness
**Status:** REFERENCE ONLY
**Evidence:** GitHub deepseek-ai/deepseek-harness; Cordis plugin architecture; tool execution pipeline with pre/post hooks; developer preview <source-chip title="DeepSeek Harness GitHub" url="https://github.com/deepseek-ai/deepseek-harness" />
**Strengths:** Sophisticated plugin architecture; tool execution pipeline (pre-execute, execute, post-execute); strong type safety
**Weaknesses:** Developer preview with breaking changes; TypeScript-focused; no direct relevance to Python RTS development
**RWX Fit:** LOW — Good reference for tool pipeline design, but not deployable for our use

---

## 3. Recommended Architecture: 9-Part Operating System

### Layer 1 — Command and Decision Authority (A1: Chief Orchestrator)
**Role:** Central authority controlling architecture, project state, task ownership, integration, and final decisions.
**Implementation:** Human operator + Claude Code main session with CLAUDE.md rules
**Key principle:** One central authority maintains coherence. No agent operates without defined ownership.

### Layer 2 — Multi-Model Intelligence Council
**Role:** Independent reasoning, adversarial review, and evidence-based synthesis for critical decisions.
**Implementation:** Claude Code main session for primary reasoning; subagents for parallel independent analysis when needed; external models for adversarial review on architectural decisions only.
**Key principle:** Majority voting is NOT the decision mechanism. Reproducible tests and engineering evidence are.
**Scope:** Used for 3–5 critical architectural decisions only. Not for routine implementation.

### Layer 3 — Hierarchical Agent Runtime
**Role:** Seven-agent hierarchy with defined responsibilities and handoff protocols.
**Implementation:** Claude Code subagents for parallel workstreams; main session for integration and synthesis.
**Agents:** A1 (Orchestrator), A2 (Research), A3 (Systems/Docker), A4 (Graph Engineer), A5 (Performance), A6 (Algorithm/Selector), A7 (QA/Compliance)
**Key principle:** Each agent owns a bounded domain. Handoffs are explicit and documented.

### Layer 4 — Skill and Tool Registry
**Role:** Reusable specialized procedures loaded on demand for specific responsibilities.
**Implementation:** Claude Code skills (load-on-demand, low context cost) + custom CLAUDE.md rules.
**Active skills:** 8 of 30 (Agent Skills, Superpowers, ECC, Karpathy Skills, Ponytail, gstack, GSD, BMAD Method)
**Key principle:** Only load skills relevant to the current task. Never activate all skills simultaneously.

### Layer 5 — Harness and Execution Environment
**Role:** Controlled environment for task execution, tool calling, and failure recovery.
**Implementation:** Claude Code CLI (interactive) + headless mode (`claude -p`, scripted) + Agent SDK (Python programmatic)
**Key principle:** Development-time harness is rich; product-time harness is minimal (Python standard library only).

### Layer 6 — Memory and Project State
**Role:** Persistent intelligence across sessions, agents, and workstreams.
**Implementation:** Git-backed Markdown memory (DECISIONS.md, RISKS.md, EXECUTION_HISTORY.md) + Claude auto memory (MEMORY.md) + structured JSON state (MANIFEST.json)
**Key principle:** Every agent works from a known project state. No agent independently invents contradictory architecture versions.

### Layer 7 — Task Graph and Event Orchestration
**Role:** Coordinated execution of interdependent tasks with dependency resolution and critical path tracking.
**Implementation:** Simple task queue with dependency tracking in Markdown/JSON. Full DAG only if complexity justifies it.
**Key principle:** A controlled system, not an uncontrolled swarm. Graph engine only where simple queue is insufficient.

### Layer 8 — Evaluation and Observability
**Role:** Measurable results for every engineering iteration.
**Implementation:** Sample set scoring, per-experiment metrics, regression detection, benchmark comparison.
**Key principle:** The harness learns which workflows are reliable, not blindly reinforcing every previous action.

### Layer 9 — Product Engineering and Integration
**Role:** The actual RWX submission: selector, maps, Docker image.
**Implementation:** Python standard library only. Deterministic. No AI at runtime.
**Key principle:** Development-time sophistication does not cross into product-time. The submission is a simple, fast, deterministic tool.

---

## 4. Development-Time vs Product-Time Boundary

| Component | Development-Time | Product-Time | Crosses Boundary? |
|---|---|---|---|
| Multi-model council | YES | NO | NO |
| Agent hierarchy | YES | NO | NO |
| Skills | YES | NO | NO |
| CLAUDE.md / MEMORY.md | YES | NO | NO |
| Subagents | YES | NO | NO |
| Import graph | Built at dev time | Used at runtime | YES (as JSON map) |
| Coverage map | Built at dev time | Used at runtime | YES (as JSON map) |
| NameRTS graph | Built at dev time | Used at runtime | YES (as JSON map) |
| Call graph | Built at dev time | Used at runtime | YES (as JSON map) |
| Risk thresholds | Calibrated at dev time | Applied at runtime | YES (as JSON config) |
| Selector algorithm | Designed at dev time | Executed at runtime | YES (as Python code) |
| Worker scheduler | Designed at dev time | Executed at runtime | YES (as Python code) |
| pytest / coverage.py | Used at dev time | NOT at runtime | NO |
| Docker | Used at dev time | Runtime environment | YES (as container) |
| Python stdlib | Used at dev time | Used at runtime | YES |
| External dependencies | Used at dev time | NOT at runtime | NO |

---

## 5. Implementation Priority (P0–P3)

### P0 — Essential for Immediate Engineering (Hours 0–8)
1. **Claude Code headless mode setup** — Scripted execution for reproducible builds
2. **CLAUDE.md rules** — Project-specific instructions for consistent behavior
3. **Skill activation** — 8 selected skills loaded on demand
4. **Memory system** — Git-backed Markdown + Claude auto memory
5. **Task queue** — Simple dependency tracking for parallel workstreams
6. **Subagent delegation protocol** — Bounded tasks with explicit outputs

### P1 — High-Value Accelerators (Hours 8–16)
7. **Dynamic workflow scripts** — JS orchestration for multi-subagent parallel execution
8. **Background agent monitoring** — Agent view for long-running tasks
9. **Hook automation** — PreToolUse hooks for safety gates
10. **Evaluation dashboard** — Per-experiment metrics tracking

### P2 — Optional Enhancements (Hours 16–24, if time permits)
11. **Agent teams (experimental)** — For large parallel research tasks
12. **MCP server integration** — For external tool access during development
13. **Custom skill development** — RWX-specific reusable skills

### P3 — Deferred (Not for this competition)
14. Full Hermes Agent or DeepSeek Harness integration
15. Multi-model council infrastructure beyond Claude Code subagents
16. Generalized agent platform development

---

## 6. Key Architectural Decisions

1. **Claude Code is the primary harness** — Best fit for our workflow, headless mode, subagents, skills, and memory
2. **Subagents over agent teams** — Subagents are stable and sufficient; agent teams are experimental and add coordination overhead
3. **Simple task queue over full DAG** — For a single project with ~20 tasks, a queue with dependency notes is sufficient
4. **8 skills activated, 22 ignored** — Only skills that directly improve RWX engineering productivity
5. **No external harnesses** — Hermes and DeepSeek are reference-only; Claude Code provides all needed capabilities
6. **Development-time sophistication, product-time minimalism** — The submission contains only deterministic Python with precomputed maps
