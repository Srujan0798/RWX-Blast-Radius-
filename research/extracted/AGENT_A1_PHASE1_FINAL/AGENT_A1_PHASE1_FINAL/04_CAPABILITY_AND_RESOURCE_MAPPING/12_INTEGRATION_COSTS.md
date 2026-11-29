# Integration Costs & Additional Capabilities Ranking

## Additional Capabilities Ranked
1. **Adversarial Synthetic Patch Testing** — Impact: Very High | Cost: Low (2h) | Risk: Low (catches unseen-edit misses before final).
2. **Profiler (`cProfile` / `py-spy`) on Selector** — Impact: Medium | Cost: Low (30m) | Risk: Low (keeps CPU `< 1 s`).
3. **Structured JSONL/Stderr Telemetry** — Impact: Medium | Cost: Low (30m) | Risk: Low.
4. **Mutation Testing on `sqlglot`** — Impact: Medium-High | Cost: High (too slow for 30h sprint; use targeted synthetic mutants instead).
