# Evaluation & Observability

- **Tracked Metrics per Commit (`BENCHMARK_LEDGER.md`):** `missed_commits` (must be `0`), `simulated_ci_s`, `cpu_s`, `peak_ram_mb`, `selector_runtime_ms`, `repo_size_mb`.
- **Harness Telemetry:** Track first-pass test pass rate, review rejection rate, and token cost per task via `Headroom` / `DeepSeek Harness` trace logs.
