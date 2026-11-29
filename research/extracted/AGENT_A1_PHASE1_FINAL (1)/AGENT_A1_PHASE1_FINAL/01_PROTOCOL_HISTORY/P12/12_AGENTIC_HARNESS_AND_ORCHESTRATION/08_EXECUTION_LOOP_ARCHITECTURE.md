# RWX Blast Radius — Execution Loop Architecture

**Protocol:** P06 — Core Mode 7
**Date:** 2026-11-21

---

## 1. Closed-Loop Engineering Process

The autonomous harness loop is the heartbeat of the development system. It connects observation, planning, execution, validation, and improvement into a continuous cycle.

---

## 2. Primary Loop: Engineering Execution Loop

### Step 1: Observe Project State
**Actor:** A1 (Chief Orchestrator) + harness automation
**Actions:**
- Read task queue (active, blocked, pending tasks)
- Read DECISIONS.md for current architecture
- Read RISKS.md for active risk status
- Read EXECUTION_HISTORY.md for completed work
- Check git status for uncommitted changes
- Review MEMORY.md for project context

**Output:** Current project snapshot with active workstreams, blockers, and next priorities.

### Step 2: Identify Outstanding Objective
**Actor:** A1
**Actions:**
- Compare current state to Phase 2 blueprint
- Identify highest-priority unblocked task on critical path
- Check if any experiments need execution
- Verify if any validations are pending
- Assess time budget and deadline pressure

**Output:** Next objective with priority justification.

### Step 3: Decompose the Task
**Actor:** A1 (with A2 or A6 for complex tasks)
**Actions:**
- Break objective into subtasks with clear inputs/outputs
- Identify dependencies between subtasks
- Estimate effort for each subtask
- Assign ownership (A1–A7)
- Define acceptance criteria

**Output:** Task decomposition document with subtask list.

### Step 4: Build or Update Task DAG
**Actor:** A1
**Actions:**
- Update task queue with new subtasks
- Mark dependencies
- Identify parallelizable subtasks
- Update critical path
- Set deadlines

**Output:** Updated task queue with dependency annotations.

### Step 5: Assign Responsibility
**Actor:** A1
**Actions:**
- Assign task to appropriate agent based on domain and availability
- Select model tier per model routing matrix
- Load relevant skills for the agent
- Provide task specification with inputs, outputs, acceptance criteria
- Set deadline

**Output:** Task assignment with full specification.

### Step 6: Select the Correct Model
**Actor:** A1 (harness automation)
**Actions:**
- Route task to appropriate model tier per model routing matrix
- Load relevant skills
- Configure tool access (allowedTools)
- Set context budget
- Spawn subagent if parallel execution needed

**Output:** Model configuration for task execution.

### Step 7: Load Relevant Skills and Tools
**Actor:** Harness (Claude Code)
**Actions:**
- Load skill descriptions for active skills
- Configure tool permissions
- Set up hook triggers
- Prepare MCP servers if needed

**Output:** Execution environment ready.

### Step 8: Execute the Task
**Actor:** Assigned agent (A2–A7)
**Actions:**
- Read inputs and context
- Execute using appropriate tools
- Produce output artifacts
- Self-validate against acceptance criteria
- Document decisions and reasoning

**Output:** Task deliverables + completion summary.

### Step 9: Capture Outputs and Traces
**Actor:** Harness (Claude Code) + agent
**Actions:**
- Save output artifacts to designated paths
- Record tool calls and execution trace
- Document completion summary
- Update task status

**Output:** Saved artifacts + execution trace.

### Step 10: Run Acceptance Tests
**Actor:** A7 (QA) or automated validation
**Actions:**
- Validate output against acceptance criteria
- Run automated tests if applicable
- Check for regressions
- Verify compliance with rules

**Output:** Pass/fail with specific findings.

### Step 11: Review the Result
**Actor:** A1 or designated reviewer
**Actions:**
- Review acceptance test results
- Evaluate output quality
- Check for integration issues
- Approve or request changes

**Output:** Approval or rejection with feedback.

### Step 12: Update Memory and Project State
**Actor:** A1 + harness
**Actions:**
- Update task queue (mark complete or failed)
- Update DECISIONS.md if new decisions made
- Update RISKS.md if risk status changed
- Update EXECUTION_HISTORY.md
- Commit changes to git
- Update MEMORY.md (auto or manual)

**Output:** Updated project state.

### Step 13: Refine the Next Task
**Actor:** A1
**Actions:**
- Analyze what was learned from completed task
- Adjust priorities if needed
- Identify any new tasks triggered by completion
- Update estimates based on actual effort

**Output:** Refined task queue and priorities.

### Step 14: Escalate or Recover on Failure
**Actor:** A1
**Actions:**
- If task failed: analyze root cause
- If blocked: remove blocker or reassign
- If time critical: cut scope or add resources
- If safety concern: halt and reassess

**Output:** Recovery action plan.

---

## 3. Specialized Loops

### Loop A: Research Loop
**Trigger:** New research question or algorithm gap identified
**Owner:** A2
**Steps:**
1. Define research question with success criteria
2. Search for papers, repositories, and documentation
3. Read and analyze sources
4. Extract findings and evidence
5. Compare with existing research dossier
6. Update research files with new findings
7. Translate findings into engineering hypotheses
8. Hand off to A1 for prioritization

**Bounded execution:** Max 2 hours per research cycle. If not complete, hand off partial findings.

### Loop B: Coding Loop
**Trigger:** Implementation task assigned
**Owner:** A6 (primary), A4 (for graph components), A3 (for Docker)
**Steps:**
1. Read specification and acceptance criteria
2. Design approach (document in comments)
3. Implement code
4. Self-test with sample inputs
5. Document functions and modules
6. Hand off to A7 for validation

**Bounded execution:** Max 1 hour per implementation cycle. If not complete, hand off partial implementation with notes.

### Loop C: Testing Loop
**Trigger:** Code ready for validation or experiment ready for execution
**Owner:** A7 (primary), A5 (for benchmarks)
**Steps:**
1. Read test specification
2. Prepare test environment
3. Execute tests/experiments
4. Record results with metrics
5. Compare to acceptance criteria
6. Report pass/fail with evidence
7. If fail: hand off to implementing agent with specific feedback

**Bounded execution:** Max 30 minutes per validation cycle.

### Loop D: Debugging Loop
**Trigger:** Test failure, build failure, or unexpected behavior
**Owner:** Agent who produced the failing code + A6 (algorithm) or A3 (systems)
**Steps:**
1. Reproduce the failure
2. Isolate the cause
3. Form hypothesis about root cause
4. Implement fix
5. Re-run validation
6. If fixed: document root cause and fix
7. If not fixed: escalate to higher-tier model

**Bounded execution:** Max 30 minutes per debugging cycle. If not resolved, escalate.

### Loop E: Performance Loop
**Trigger:** Benchmark results available or optimization opportunity identified
**Owner:** A5
**Steps:**
1. Run benchmark or collect metrics
2. Compare to baseline and targets
3. Identify bottlenecks
4. Propose optimizations
5. Implement and re-benchmark
6. Document improvement
7. Hand off to A1 for integration decision

**Bounded execution:** Max 1 hour per optimization cycle.

### Loop F: Architecture Review Loop
**Trigger:** Major architectural decision needed or significant code change proposed
**Owner:** A1 + A2 + A6
**Steps:**
1. Present proposed change with rationale
2. Review against research evidence
3. Evaluate safety and compliance implications
4. Assess impact on timeline and score
5. Make decision and record in DECISIONS.md
6. Update affected agents

**Bounded execution:** Max 30 minutes per review cycle.

### Loop G: Integration Loop
**Trigger:** Multiple parallel workstreams ready to merge
**Owner:** A1
**Steps:**
1. Review all incoming deliverables
2. Check for conflicts
3. Merge or sequence integration
4. Run integration tests
5. Validate combined output
6. Commit integrated state
7. Update task queue

**Bounded execution:** Max 30 minutes per integration cycle.

### Loop H: Adversarial Verification Loop
**Trigger:** Pre-submission or major milestone
**Owner:** A7 + A2 (research adversarial review)
**Steps:**
1. Review all code for rule compliance
2. Verify no prohibited patterns (lookup tables, AI at runtime)
3. Check for edge cases and failure modes
4. Run synthetic patch tests
5. Verify output validation passes
6. Confirm MIT licensing and attribution
7. Report findings to A1

**Bounded execution:** Max 1 hour per verification cycle.

---

## 4. Loop Control and Anti-Patterns

### Anti-Pattern 1: Uncontrolled Recursive Invocation
**Problem:** Agent spawns subagent which spawns another subagent, creating infinite or excessively deep chains.
**Prevention:**
- Subagents cannot spawn other subagents (Claude Code limitation)
- A1 approves all subagent spawning
- Max 3 subagents per session for parallel tasks

### Anti-Pattern 2: Loop Without Progress
**Problem:** Loop iterates without making meaningful progress (e.g., repeated research without implementation).
**Prevention:**
- Each loop iteration must produce a tangible artifact
- A1 reviews loop progress every 2 hours
- If no progress in 2 cycles, A1 intervenes

### Anti-Pattern 3: Loop Without Validation
**Problem:** Task completes but is never validated, leading to undetected errors.
**Prevention:**
- Validation is mandatory for all Tier 1–3 tasks
- A7 or automated validation runs after every task completion
- No task marked complete without validation evidence

### Anti-Pattern 4: Memory Loss Between Sessions
**Problem:** Important context is lost when sessions end.
**Prevention:**
- All decisions in DECISIONS.md
- All risks in RISKS.md
- All tasks in task queue
- All outputs in designated files
- Git commits after every significant change
- Auto memory supplements but is not authoritative

### Anti-Pattern 5: Parallel Workstream Collision
**Problem:** Two agents modify the same files or make conflicting decisions.
**Prevention:**
- File ownership: each agent owns specific files
- Write protection hooks for shared files
- Integration loop before merging parallel work
- A1 coordinates all integration points

---

## 5. Loop Metrics

| Metric | Target | Measurement |
|---|---|---|
| Task completion rate | > 90% | Completed / assigned tasks |
| First-pass correctness | > 80% | Accepted without revision / total outputs |
| Average task cycle time | < 1 hour | Sum of cycle times / completed tasks |
| Escalation rate | < 10% | Escalated tasks / total tasks |
| Validation pass rate | > 95% | Passed validations / total validations |
| Regression rate | 0% | Previously passing now failing / total |
| Research-to-implementation lag | < 2 hours | Research complete to implementation start |
| Integration success rate | > 90% | Successful integrations / total attempts |
