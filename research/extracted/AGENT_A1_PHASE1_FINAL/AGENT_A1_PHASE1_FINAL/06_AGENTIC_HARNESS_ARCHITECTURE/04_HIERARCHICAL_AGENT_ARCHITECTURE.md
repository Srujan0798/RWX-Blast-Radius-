# Four-Tier Hierarchical Agent Architecture

- **Tier 1 — Chief Architect (`A1`):** Owns scope, `TASK_GRAPH`, merge gates, and hourly `joinbuilders.org` submission lock. Never writes boilerplate.
- **Tier 2 — Senior Specialists (`A2` Algorithm/Research, `A3` Adversarial Reviewer, `A4` Graph/Coverage, `A5` Static Analysis, `A6` Scheduler):** Design and implement bounded modules on dedicated git worktrees (`wt-maps`, `wt-selector`, `wt-scheduler`).
- **Tier 3 — Execution Workers (`A7` & sub-workers):** Generate synthetic `sqlglot` patches, unit tests, and docs. Supervised via diff review (`mattpocock/code-review`) and `make sample`—never redoing their work manually unless 2 retries fail.
- **Tier 4 — Verification Agents:** Run clean-room `linux/amd64` container checks (`nobody`, read-only root, `64 MB /tmp`, `<= 2 MB` stdout, `0` misses) before any merge to `main`.
