# Unresolved Questions — P06 Agentic Ecosystem

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Agent Coordination

Q1. How will the 7-agent hierarchy be practically implemented given that this is a single-instance conversation?
   - Status: UNRESOLVED
   - Impact: MEDIUM — The architecture assumes parallel agent execution, but actual execution is sequential within this conversation.
   - Mitigation: Simulate agent roles through structured prompts and context management. Use memory to maintain agent state.

Q2. What is the maximum practical context window for maintaining agent state across 35 hours?
   - Status: UNRESOLVED
   - Impact: HIGH — Context compaction may lose critical architectural decisions.
   - Mitigation: Use dossier files as external memory. Reload critical context at each turn.

## 2. Tool and Plugin Integration

Q3. Can the code sandbox be used for actual Docker builds and test execution?
   - Status: UNRESOLVED
   - Impact: HIGH — Build and experiment execution require the sandbox.
   - Mitigation: Test sandbox capabilities in Phase 2. Fallback to local execution if needed.

Q4. How will file uploads and downloads be managed for the submission process?
   - Status: UNRESOLVED
   - Impact: MEDIUM — Submission requires file transfer.
   - Mitigation: Use sandbox /home/user/outputs/ for deliverables. Verify delivery mechanism.

## 3. Execution Loop

Q5. What is the practical iteration frequency during Phase 2?
   - Status: UNRESOLVED
   - Impact: MEDIUM — Affects how many submissions can be attempted.
   - Mitigation: Target 3-5 submissions. Each iteration should be < 2 hours.

Q6. How will experiment results be preserved across context compactions?
   - Status: UNRESOLVED
   - Impact: HIGH — Experiment data is critical for decision-making.
   - Mitigation: Save experiment results as files in the dossier. Never rely on context memory for data.

## 4. Memory and Context

Q7. What is the maximum file size that can be written to the sandbox?
   - Status: UNRESOLVED
   - Impact: LOW — Maps are small (< 5 MB). Unlikely to hit limits.
   - Mitigation: Monitor file sizes during build.

Q8. How will the dossier be organized if the number of files grows beyond 200?
   - Status: UNRESOLVED
   - Impact: LOW — Current plan is ~120 files. Manageable.
   - Mitigation: Use consistent naming and directory structure.
