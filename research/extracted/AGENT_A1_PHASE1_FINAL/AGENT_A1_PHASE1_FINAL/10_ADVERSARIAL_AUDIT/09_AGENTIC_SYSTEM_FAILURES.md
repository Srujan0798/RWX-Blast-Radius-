# Adversarial Attack H — Product & Development Boundary Failures

1. **Over-Orchestration Risk (`HIGH-CONFIDENCE RISK`):** With `~26 hours` remaining, coordinating 7 agents across 16 tasks with heavy ceremony (`graphify`, `headroom`, `claude-mem`, worktree merges) can create merge conflicts, stale memory, and wasted hours.
2. **Sycophantic / Superficial Agent Code:** Medium-tier agents writing code that passes unit mocks but fails `make sample` or `SCORING.md` edge cases (`HIGH-CONFIDENCE RISK`).
3. **Minimum Effective Agentic System (Recommended Simplification):**
   - **Drop for Sprint:** Custom multi-agent daemons, `hermes`, `graphify` runtime hooks, and P3 optimizations.
   - **Keep Only:** `1` Architect/Verifier (`A1`/`A7` high-tier) + `2–3` focused implementation streams (`Layer A`, `Layer B Selector`, `Scheduler/Docker`) + automated `make sample` + `pytest` gate (`superpowers` TDD).
4. **Strict Boundary:** Zero agentic harness files, `.claude/`, or `PHASE1_AGENT_01/` may enter the submitted `< 20 MB` product repo.
