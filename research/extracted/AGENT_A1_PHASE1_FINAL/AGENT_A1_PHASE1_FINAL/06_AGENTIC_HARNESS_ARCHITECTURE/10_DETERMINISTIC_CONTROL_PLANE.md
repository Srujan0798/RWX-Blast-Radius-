# Deterministic Orchestration & Control Plane

- **State Machine:** `PENDING -> READY (deps satisfied) -> IN_PROGRESS (worktree locked) -> VERIFYING (make sample) -> REVIEWING (A3) -> MERGED | FAILED (retry <= 3 -> ESCALATED)`.
- **Pre-Merge Gate:** Automated script verifies `misses == 0`, `stdout <= 2 MB`, `repo <= 20 MB`, and `--network none` exit `0`.
