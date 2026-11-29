# Verification rules

1. **Direct-source requirement:** For a competition rule, inspect the official page/rulebook directly. Search snippets are discovery aids, not final evidence.
2. **Traceability:** Every material claim gets an evidence ID and a source URL. Preserve the access date and the source section or line/page reference when available.
3. **Versioning:** Record scorer version, starter-kit version/commit, rules-file version and repository commit when visible. A changed source may invalidate an earlier inference.
4. **Dynamic facts:** Timestamp leaderboard, status, team-count, queue and score observations. Do not describe a live snapshot as current later without refreshing it.
5. **Metric discipline:** Identify metric direction (higher/lower better), baseline, tie rule, penalties, aggregation, hidden-data role and any final re-scoring process before comparing teams.
6. **No metric blending:** A placement score, runtime score and simulated-CI-time score are not directly comparable. Normalize only through an explicitly justified decision framework.
7. **Cross-checks:** When multiple official pages describe the same event schedule/rule, compare them and document differences. Do not silently repair conflicts.
8. **Experiment standard:** A result is experimentally validated only with reproducible command, code/version, input, environment, output and measurement. The word “tested” is not enough.
9. **No fabricated evidence:** Never invent scores, paper citations, repository behavior, installed tools or experiment outcomes.
10. **Uncertainty:** Use `UNKNOWN`, `UNVERIFIED`, or `CONFLICTING` rather than filling gaps with plausible guesses.
11. **Security and licensing:** Inspect repository license and install scripts before executing external skills. Never expose API keys, tokens, credentials or user-private information.
12. **Offline-product distinction:** Verify whether a capability is permitted at build time versus runtime. Do not assume internet/model access exists inside the scored product container.
13. **Reproducibility:** Save raw outputs where allowed, hashes for artifacts, and concise interpretation separately.
14. **Independent reasoning:** During P01–P08, do not copy other agents' unpublished judgments.
