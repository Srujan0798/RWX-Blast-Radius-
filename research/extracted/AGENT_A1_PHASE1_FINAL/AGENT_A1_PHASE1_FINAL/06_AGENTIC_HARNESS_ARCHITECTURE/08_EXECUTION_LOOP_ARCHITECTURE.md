# Autonomous Execution Loop Architecture

## Core Closed Loop (Bounded to <= 3 Retries)
`1. Observe PROJECT_STATE` -> `2. Pick Next Ready Task in TASK_GRAPH` -> `3. Assign Tier & Model` -> `4. Load Scoped Skills` -> `5. Execute in Isolated Worktree` -> `6. Capture Logs (Headroom)` -> `7. Run make sample + Unit Tests` -> `8. Adversarial Review (Council/Matt Pocock)` -> `9. Update BENCHMARK_LEDGER & DECISION_LEDGER` -> `10. Merge to main (if misses==0 and score improves) or Escalate to A1 after 3 failures`.

## Specialized Sub-Loops
- **Debugging Loop:** Triggered on any `missed_commit > 0`; requires root-cause symbol trace before touching pruning rules.
- **Performance Loop:** Triggered only after `misses == 0`; optimizes `k*` LPT packing and selector CPU `< 1.0 s`.
