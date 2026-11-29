# Nine-part operating architecture

This file records the operating architecture supplied in the P01 charter. It is context for research planning, not proof that each capability is already implemented or available in every agent environment.

## Seven core modes

### 1. Council of Kangs — independent multi-model reasoning

Use multiple high-capability models (examples supplied: GPT, Claude, Kimi and other relevant models) to produce independent hypotheses, disagreement and evidence-based resolution. No blind majority vote.

### 2. Hierarchical multi-agent orchestration

Senior models own architecture, research, planning and critical decisions; specialist agents own domain analysis and algorithm design; execution agents perform bounded implementation, testing, data processing and documentation. A central authority manages dependencies and prevents duplicate/conflicting work.

### 3. Research-paper integration

Use arXiv, academic and technical publications, established algorithms, open-source implementations and official engineering documentation. Papers must translate into implementable, measurable hypotheses.

### 4. Specialized skills, tools and plugins

Use the supplied 30-repository catalogue as an inventory to audit for actual functionality, current availability, compatibility, installation requirements and relevance. It is not evidence that all repositories are installed.

### 5. Harness and loop engineering

Investigate agent execution environments, persistent context, tool control, subagents, feedback/evaluation loops, observability, failure recovery and iterative improvement.

### 6. Graph engineering

Use knowledge, dependency, task, relationship, state and execution graphs where they provide a genuine modelling or computational advantage. Do not force graph infrastructure where simpler structures are superior.

### 7. Dual-layer integration

- **Development-time:** AI models, research, skills, tools, harnesses and orchestration help build the system.
- **Product-time:** Only relevant algorithms/mechanisms enter the submitted artifact, consistent with offline execution and track runtime limits.

## Two control foundations

### 8. Memory and state engineering

Persistent agent/project memory, workflow state, cross-model context preservation, research ledgers, versioned decisions and knowledge continuity.

### 9. Deterministic orchestration and control

State machines, event systems, task execution graphs, delegation, resource management, retry/recovery, isolation, execution authority and observability.

## Strategic use in this agent's role

AGENT_01 uses the nine-part architecture as a selection lens: determine which elements can change probability of a competitive result, which only improve the development process, and which add overhead. It does not assume nine technologies must be deployed in every candidate solution.

## Operating distinction

**Development advantage is not automatically product advantage.** A cloud model council may accelerate architecture work while the final artifact must remain an offline, resource-bounded executable. Every later recommendation must identify the layer in which it operates.
