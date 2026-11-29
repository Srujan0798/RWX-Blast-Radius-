# RWX Blast Radius — Resource Risk Register

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Purpose

This document identifies risks specific to our development resources, capabilities, and architecture. These are distinct from competition risks (documented in 06_RISK_REGISTER/RISKS.md) and focus on whether our planned approach can be successfully executed with available resources.

---

## 2. Resource Risk Matrix

### R15: Build-Time Coverage Recording Exceeds 10-Minute Limit

**Description:** Running the full sqlglot test suite with per-test coverage recording during the Docker build may take longer than 10 minutes, causing build failure.

**Impact:** CRITICAL — Without coverage map, we lose our most precise analysis layer. This could drop us from elite tier to competitive tier.

**Likelihood:** MEDIUM — sqlglot has many dialect tests. Full test suite execution with coverage is typically slow.

**Mitigation:**
1. Use pytest-xdist for parallel execution across 4 build CPUs
2. Run only essential test modules if full suite is too slow
3. Use function-level coverage instead of line-level (faster, smaller)
4. Pre-build coverage map locally and commit it (bypasses build-time execution)
5. Fallback: Use import graph + call graph only (still competitive)

**Owner:** A3 (Systems Engineer) + A4 (Graph Engineer)

**Contingency:** If coverage recording fails after optimization, immediately pivot to import + call graph approach and adjust score target to < 160s.

---

### R16: Apple Silicon → amd64 Cross-Compilation Issues

**Description:** Docker Desktop on Apple Silicon uses QEMU emulation for linux/amd64 containers. This may cause build or runtime issues that don't appear on native amd64 hardware.

**Impact:** MEDIUM — Could cause unexpected build failures or runtime behavior differences.

**Likelihood:** LOW — Python is architecture-independent. Issues would likely be with compiled extensions, which our selector shouldn't need.

**Mitigation:**
1. Use pure Python for the selector (no compiled extensions)
2. Test builds early and frequently
3. If issues arise, use `--platform linux/amd64` with explicit base images
4. Consider using a cloud x86 instance for final validation if local emulation fails

**Owner:** A3 (Systems Engineer)

---

### R17: Multi-Agent Coordination Overhead

**Description:** The seven-agent architecture may introduce coordination overhead, conflicting outputs, or duplicated effort that slows development.

**Impact:** MEDIUM — Inefficient coordination wastes valuable development time.

**Likelihood:** MEDIUM — Multi-agent systems require clear interfaces and ownership. Without discipline, agents may work at cross-purposes.

**Mitigation:**
1. Clear task ownership (each component has one responsible agent)
2. Explicit handoff protocols (documented in 04_AGENT_RESPONSIBILITY_MATRIX.md)
3. Shared state via dossier documents (single source of truth)
4. A1 (Central Orchestrator) resolves conflicts and prioritizes tasks
5. Daily (or per-protocol) synchronization on current state and blockers

**Owner:** A1 (Central Orchestrator)

---

### R18: Model Rate Limits or Availability Issues

**Description:** High-tier model usage for architecture decisions and code review may be rate-limited or unavailable at critical moments.

**Impact:** MEDIUM — Could delay important decisions or reviews.

**Likelihood:** LOW-MEDIUM — Depends on the specific model provider and usage patterns.

**Mitigation:**
1. Cache model outputs for repeated queries
2. Batch multiple questions into single queries
3. Use medium-tier models for implementation tasks (less rate-limited)
4. Pre-compute architecture decisions during low-usage periods
5. Maintain decision records so agents can work from written specifications without re-querying models

**Owner:** A1 (Central Orchestrator)

---

### R19: Insufficient Local Testing Before Submission

**Description:** Pressure to submit early and often may lead to insufficient local validation, resulting in rejected submissions or missed optimizations.

**Impact:** HIGH — Rejected submissions waste the 1-per-hour limit. Suboptimal submissions waste tie-breaking opportunities.

**Likelihood:** MEDIUM — With ~35 hours remaining and ~25 submission opportunities, there is temptation to submit prematurely.

**Mitigation:**
1. Mandatory pre-submission checklist (A7 responsibility)
2. Minimum local validation requirements before submission:
   - Selector runs successfully on sample set
   - Output passes validation harness
   - Score improves over previous best (or is first valid submission)
3. A1 approval required for all submissions
4. Regression harness prevents submission of degraded solutions

**Owner:** A7 (QA/Compliance) + A1 (Central Orchestrator)

---

### R20: Coverage Map Exceeds 20 MB Repo Limit

**Description:** The line-level coverage map for all sqlglot source files may exceed the 20 MB repository limit when serialized as JSON.

**Impact:** HIGH — Cannot commit the coverage map = cannot build the selector with coverage layer.

**Likelihood:** LOW-MEDIUM — Depends on test count and source file count. Line-level coverage for a large project can be verbose.

**Mitigation:**
1. Measure map size during first build
2. Compress JSON with gzip (may save 50–80%)
3. Use function-level instead of line-level granularity (reduces size by ~10x)
4. Filter to source files only (exclude tests/ from coverage map)
5. Use integer test IDs instead of full test names

**Owner:** A4 (Graph Engineer)

---

### R21: Agent Outputs Become Inconsistent or Contradictory

**Description:** Multiple agents working on different aspects of the system may produce inconsistent code, documentation, or decisions.

**Impact:** MEDIUM — Inconsistencies cause integration bugs and confusion.

**Likelihood:** MEDIUM — Without strong coordination, divergent approaches can emerge.

**Mitigation:**
1. Single source of truth for all decisions (DECISIONS.md)
2. Interface contracts between components (documented in code and docs)
3. Code review by A1 or A7 before integration
4. Regular reconciliation of agent outputs against the dossier

**Owner:** A1 (Central Orchestrator) + A2 (Research Lead)

---

### R22: Over-Engineering Beyond Time Budget

**Description:** The comprehensive multi-layer architecture may take longer to implement than the remaining ~35 hours, especially if unexpected issues arise.

**Impact:** HIGH — Could result in an incomplete or untested submission.

**Likelihood:** MEDIUM — The full architecture has 10+ components with integration costs of 21–37 hours. With ~35 hours remaining, there is limited buffer.

**Mitigation:**
1. Prioritize components by impact (coverage map > call graph > fixture map)
2. Define a "minimum viable selector" milestone that can be submitted if full architecture is delayed
3. Time-box each component (e.g., call graph gets 4 hours max; if not working, drop it)
4. A1 makes explicit "continue vs cut" decisions for each component

**Owner:** A1 (Central Orchestrator)

---

### R23: Local Docker Performance Masks Competition Performance

**Description:** Docker emulation on Apple Silicon is slower than native amd64. A selector that works locally may have different performance characteristics (CPU time, runtime) on competition hardware.

**Impact:** LOW-MEDIUM — Could lead to unexpected CPU overhead or timeout issues.

**Likelihood:** LOW — Python is architecture-independent. CPU-bound operations should scale similarly. I/O-bound operations (map loading) may differ but are unlikely to cause timeouts.

**Mitigation:**
1. Profile selector CPU usage locally
2. Ensure significant headroom under the 3-minute limit (target < 2 minutes locally)
3. The 4.5-minute final limit provides additional margin
4. If concerned, add timing telemetry to the selector output (to stderr)

**Owner:** A5 (Performance Engineer)

---

### R24: Skill Activation Failure or Incompatibility

**Description:** Some of the 30 skills may not be available, incompatible with the environment, or fail to activate as expected.

**Impact:** LOW — The skills are accelerators, not blockers. Our architecture does not depend on any specific skill.

**Likelihood:** MEDIUM — The catalogue lists skills but does not guarantee availability.

**Mitigation:**
1. Only 14 skills are marked as relevant; 8 are recommended for activation
2. Core functionality (selector, graphs, harness) uses standard Python tools
3. No skill is on the critical path
4. If a skill fails, fallback to manual implementation

**Owner:** A2 (Research Lead)

---

## 3. Risk Summary

| Risk ID | Risk | Impact | Likelihood | Overall | Owner |
|---|---|---|---|---|---|
| R15 | Build-time coverage exceeds limit | CRITICAL | MEDIUM | HIGH | A3 + A4 |
| R16 | Cross-compilation issues | MEDIUM | LOW | LOW | A3 |
| R17 | Multi-agent coordination overhead | MEDIUM | MEDIUM | MEDIUM | A1 |
| R18 | Model rate limits | MEDIUM | LOW-MEDIUM | LOW-MEDIUM | A1 |
| R19 | Insufficient testing before submission | HIGH | MEDIUM | HIGH | A7 + A1 |
| R20 | Coverage map exceeds repo limit | HIGH | LOW-MEDIUM | MEDIUM-HIGH | A4 |
| R21 | Inconsistent agent outputs | MEDIUM | MEDIUM | MEDIUM | A1 + A2 |
| R22 | Over-engineering beyond time | HIGH | MEDIUM | HIGH | A1 |
| R23 | Local performance masks competition | LOW-MEDIUM | LOW | LOW | A5 |
| R24 | Skill activation failure | LOW | MEDIUM | LOW | A2 |

**Highest priority risks:** R15 (build-time coverage), R19 (insufficient testing), R22 (over-engineering). These are the three risks most likely to derail the project.
