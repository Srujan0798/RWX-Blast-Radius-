# Evidence Standard

## Evidence Classification System

Every significant finding in this dossier must carry one of the following labels:

### [VERIFIED FACT]
**Definition:** Information supported by an official or directly inspectable source.
**Examples:**
- Competition scoring formula from official track page
- Repository structure from direct GitHub inspection
- Leaderboard scores from official leaderboard page
**Confidence:** HIGH

### [INDEPENDENTLY VERIFIED]
**Definition:** Information confirmed through multiple credible sources or independent reproduction.
**Examples:**
- A paper claim confirmed by both the paper itself and an independent blog analysis
- A repository feature confirmed by both README and source code inspection
**Confidence:** HIGH

### [TECHNICAL HYPOTHESIS]
**Definition:** A plausible technical approach awaiting experimental validation.
**Examples:**
- "Static call-graph reverse walk will achieve 85% recall on sqlglot test selection"
- "DuckDB will outperform Polars for Shopping Sessions at 60M events"
**Confidence:** MEDIUM to LOW
**Requirement:** Must include rationale and validation plan.

### [ASSUMPTION]
**Definition:** An unverified premise used for planning.
**Examples:**
- "The final unseen commits will follow similar patterns to the sample set"
- "Coverage map recorded on unmodified commit is sufficient for patched commits"
**Confidence:** LOW to MEDIUM
**Requirement:** Must be documented and revisited.

### [EXPERIMENTALLY VALIDATED]
**Definition:** A claim demonstrated through reproducible execution or benchmark.
**Examples:**
- "Selector v1 achieves 450s on sample set with 0 misses" (backed by make sample output)
- "Import graph covers 98% of source modules" (backed by script output)
**Confidence:** HIGH
**Requirement:** Must include reproduction steps.

### [REJECTED]
**Definition:** An approach or claim found unsuitable, with documented reason.
**Examples:**
- "Reinforcement learning for Mech Royale rejected: insufficient training time and evaluation mismatch"
**Confidence:** HIGH (for rejection)
**Requirement:** Must include reason for rejection and conditions for reconsideration.

## Documentation Format

For each significant finding, record:
1. **Claim:** The statement being made
2. **Evidence Type:** One of the six labels above
3. **Sources:** URLs, paper citations, or experiment identifiers
4. **Confidence:** HIGH / MEDIUM / LOW
5. **Date:** When the finding was recorded
6. **Rationale:** Why this conclusion was reached

## Example Entry

```
Finding: Blast Radius scoring formula is:
  sum over commits of (max_worker_test_time + 2*num_workers + 300*missed)
  plus total CPU seconds, middle of 3 runs.

Evidence Type: [VERIFIED FACT]
Sources: https://www.joinbuilders.org/buildathon/tracks/blast-radius (accessed 2026-11-21)
Confidence: HIGH
Date: 2026-11-21
Rationale: Directly quoted and verified from official rules section.
```
