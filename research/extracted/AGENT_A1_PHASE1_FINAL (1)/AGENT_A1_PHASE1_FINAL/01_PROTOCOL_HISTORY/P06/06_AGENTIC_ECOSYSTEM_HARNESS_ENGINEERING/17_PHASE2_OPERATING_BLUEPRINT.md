# Phase 2 Operating Blueprint

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Phase 2 Mission

Phase 2 is the implementation and submission phase. The goal is to build, validate, and submit a first-place competitive RWX Blast Radius solution using the architecture and experiments defined in P07.

**Time budget: ~35 hours remaining**
**Target: First submission within 3-4 hours, iterative improvement thereafter**

---

## 2. Operating Modes

### Mode 1: Build and Experiment (Hours 0-7)
**Focus:** Build maps, run experiments, validate architecture decisions
**Active Agents:** A3 (Submission), A4 (Implementation), A6 (Orchestration), A7 (System)
**Key Outputs:** Working selector, experiment results, calibrated thresholds

### Mode 2: Submit and Iterate (Hours 7-35)
**Focus:** Submit, analyze results, iterate, resubmit
**Active Agents:** A3 (Submission), A4 (Implementation), A5 (Debugging), A6 (Orchestration)
**Key Outputs:** Multiple submissions, score improvements, final optimized solution

---

## 3. Agent Responsibilities During Phase 2

### A1 — Research Intelligence
- Monitor for new research or techniques that could improve the solution
- Provide technical guidance on algorithm choices
- Review experiment results and suggest optimizations
- **Active:** Throughout Phase 2, especially during iteration

### A2 — Quality Gate
- Review all code changes before merge
- Run validation suite on every candidate submission
- Approve/reject submissions based on compliance and safety
- **Active:** Before every submission

### A3 — Submission and Infrastructure
- Manage Docker builds
- Execute submissions
- Monitor build and runtime constraints
- Handle infrastructure failures
- **Active:** Throughout Phase 2

### A4 — Core Implementation
- Implement selector modules
- Build maps and run experiments
- Fix bugs and optimize performance
- **Active:** Hours 0-10 primarily, then as needed for iteration

### A5 — Debugging and Edge Cases
- Investigate test failures and selector misses
- Develop synthetic test cases
- Fix edge cases and corner cases
- **Active:** After first submission, during iteration

### A6 — Orchestration and Strategy
- Manage task queue and priorities
- Analyze experiment results
- Decide on architecture changes
- Coordinate between agents
- **Active:** Throughout Phase 2

### A7 — System and Validation
- Run validation suite
- Monitor system resources
- Ensure deterministic output
- Handle synthetic patch testing
- **Active:** Throughout Phase 2

---

## 4. Decision Gates

### Gate 1: Foundation Complete (Hour 1)
**Criteria:**
- sqlglot cloned and tests pass
- Coverage map built successfully
- Patch parser implemented and tested
- Output validator implemented
**Go/No-Go:** Must pass to proceed to core selection implementation

### Gate 2: Core Selector Working (Hour 3)
**Criteria:**
- Selector runs on 3 sample commits without crashes
- Output validation passes
- Synthetic patch testing passes (no crashes)
- Docker build succeeds
**Go/No-Go:** Must pass to proceed to first submission

### Gate 3: First Submission (Hour 4)
**Criteria:**
- Selector runs on all 30 sample commits
- Output validation passes for all commits
- Docker build completes within 10 minutes
- No crashes, no invalid output
**Go/No-Go:** Submit even if score is not optimal. First submission establishes baseline.

### Gate 4: Enhanced Selector (Hour 7)
**Criteria:**
- NameRTS layer implemented and tested
- Risk thresholds calibrated
- Worker scheduling optimized
- E4, E5, E7 experiments complete
**Go/No-Go:** Submit enhanced version for score improvement

### Gate 5: Optimized Selector (Hour 10)
**Criteria:**
- E6, E8, E9 experiments complete
- Unnecessary layers dropped
- Thresholds refined
- Score improvement confirmed on sample set
**Go/No-Go:** Submit optimized version

### Gate 6: Final Polish (Hour 15+)
**Criteria:**
- No known bugs
- All experiments validated
- Score within competitive range
- Time remaining for additional iterations
**Go/No-Go:** Continue iterating until time runs out or diminishing returns

---

## 5. Risk Response Plan

### Risk: Coverage build fails or exceeds time limit
**Response:** Switch to import + NameRTS-only architecture (C + E + F). Coverage is the primary precision layer but not the only path to competitiveness.
**Time to pivot: < 30 minutes**

### Risk: NameRTS graph is too large or slow
**Response:** Drop NameRTS layer, use coverage + import + fallback only (A + E + F). This is the simplified fallback architecture.
**Time to pivot: < 15 minutes**

### Risk: First submission scores poorly (many misses)
**Response:** Make fallback more conservative. Increase risk thresholds. Add more tests by default. Safety over precision.
**Time to pivot: < 30 minutes**

### Risk: Docker build fails
**Response:** Pre-build maps locally and commit them. Simplify build script. Remove unnecessary dependencies.
**Time to pivot: < 30 minutes**

### Risk: Selector crashes on unseen patches
**Response:** Add exception handling. Default to full suite on any error. Ensure validator catches all invalid output.
**Time to pivot: < 15 minutes**

### Risk: Time running out with no competitive submission
**Response:** Submit the simplest working selector (coverage + import + fallback + scheduling). Even a basic submission is better than none.
**Time to pivot: < 10 minutes**

---

## 6. Communication Protocol

### During Phase 2, agents communicate via:
1. **Dossier updates:** All decisions, risks, and findings recorded in real-time
2. **Execution history:** All actions logged with timestamps
3. **Experiment results:** Stored in structured format for analysis
4. **Code comments:** All code changes documented with rationale

### Escalation Path
1. **Agent-level issue:** Agent attempts to resolve independently
2. **Module-level issue:** Escalate to A4 (Implementation) or A6 (Orchestration)
3. **Architecture-level issue:** Escalate to A6 with research support from A1
4. **Submission-level issue:** Escalate to A3 (Submission) with A7 (Validation)
5. **Critical failure:** All agents convene for emergency response
