# Research Plan

## Overview

This plan defines how I will conduct independent technical intelligence gathering across all three candidate tracks for the Builders Buildathon 2026. The plan is structured by protocol phase and covers evidence collection, verification, and documentation.

## Phase-Based Research Plan

### P02 — Official Competition Intelligence
**Objective:** Deep-dive into official rules, constraints, and scoring mechanics for each track.
**Methods:**
- Direct fetch of all three track pages
- Analysis of scoring formulas and edge cases
- Identification of hidden constraints and anti-patterns
- Documentation of submission requirements and failure modes

**Deliverable:** Per-track constraint analysis and scoring optimization notes.

### P03 — Competitive Intelligence and Leaderboard Analysis
**Objective:** Understand the competitive landscape, score distributions, and what separates top performers.
**Methods:**
- Leaderboard fetch and analysis (score gaps, team counts, submission rates)
- Identification of score compression (how close is the top field?)
- Analysis of which tracks reward differentiation vs. correctness
- Assessment of time pressure based on submission frequency

**Deliverable:** Competitive gap analysis with evidence-backed first-place feasibility assessment.

### P04 — Capability and Resource Mapping
**Objective:** Map our seven-mode architecture and 30-skill inventory to each track's requirements.
**Methods:**
- Relevance matrix construction per track
- Hardware/runtime feasibility assessment
- Identification of which modes provide genuine competitive advantage
- Assessment of implementation complexity vs. time remaining

**Deliverable:** Capability-to-track mapping with activation recommendations.

### P05 — Research Paper and Algorithm Investigation
**Objective:** Identify and evaluate relevant academic and technical literature.
**Methods:**
- arXiv search for test impact analysis, regression test selection, call graph analysis
- Search for high-performance data processing (Shopping Sessions)
- Search for real-time game AI and battle royale bot strategies (Mech Royale)
- Evaluation of each paper: problem, technique, advantage, compatibility, cost, validation

**Deliverable:** Annotated bibliography with implementation recommendations.

### P06 — Agentic Ecosystem and Harness Investigation
**Objective:** Evaluate agent runtime designs, tool calling, and execution frameworks.
**Methods:**
- Review of Hermes Agent, DeepSeek Harness, Claude Code capabilities
- Assessment of transferable patterns for our harness engineering
- Identification of minimal effective harness architecture
- Documentation of evaluation loop design

**Deliverable:** Harness architecture recommendation with justification.

### P07 — Track-Specific Winning Hypotheses
**Objective:** Develop at least two technically distinct candidate approaches per track.
**Methods:**
- Synthesis of research findings into concrete technical approaches
- Risk assessment for each hypothesis
- Generalization analysis for final unseen evaluation
- Implementation complexity estimation

**Deliverable:** 2+ winning hypotheses per track with evidence support.

### P08 — Architecture and Integration Design
**Objective:** Design how the seven modes integrate into a coherent system.
**Methods:**
- Development-time vs product-time separation
- Agent hierarchy and task routing design
- Graph representation selection
- Submission architecture planning

**Deliverable:** Integrated architecture document.

### P09 — Proof-of-Work and Evaluation Strategy
**Objective:** Define minimal proof-of-feasibility experiments for the selected track.
**Methods:**
- Identify smallest valid experiment per track
- Define success/failure criteria
- Design benchmark methodology
- Plan iteration strategy

**Deliverable:** Proof-of-work experiment design with acceptance criteria.

### P10 — Adversarial Council and Red-Team Challenge
**Objective:** Challenge the preferred selection with independent critical analysis.
**Methods:**
- Identify overlooked risks and structural disadvantages
- Assess competitor advantages
- Evaluate generalization failure modes
- Argue against the primary selection

**Deliverable:** Red-team verdict with documented challenges.

### P11 — Final Selection and Phase 2 Handoff
**Objective:** Produce final track recommendation with weighted evidence.
**Methods:**
- Synthesize all prior findings
- Apply weighted scoring framework
- Document primary, backup, and switch conditions
- Hand off to implementation agents

**Deliverable:** Final selection report with full evidence trail.

## Research Disciplines

### For Blast Radius
- Static program analysis
- Call graph construction and traversal
- Test impact analysis and regression test selection
- Python AST parsing and import resolution
- Coverage analysis and line-level mapping
- Risk stratification and commit classification
- Worker scheduling and bin-packing optimization

### For Shopping Sessions
- High-performance data processing
- Columnar execution engines (DuckDB, Polars)
- CSV parsing and dialect handling
- Union-find / connected components for identity resolution
- Sessionization algorithms (gap-based, timeout-based)
- Click attribution models (last-click, multi-touch)
- Parquet write optimization

### For Mech Royale
- Real-time decision systems
- Pathfinding and navigation
- Finite state machines and behavior trees
- Opponent modeling and threat assessment
- Weapon selection and tactical positioning
- Survival strategies in battle royale formats
