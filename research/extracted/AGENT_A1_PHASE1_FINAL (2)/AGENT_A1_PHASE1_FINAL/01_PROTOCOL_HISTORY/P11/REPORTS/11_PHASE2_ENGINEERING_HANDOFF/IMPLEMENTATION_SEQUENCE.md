# Phase 2 — implementation sequence

1. **Freeze starter contracts.** Create inventory, schemas, version manifest and exact baseline.
2. **Wrap the existing interface.** Keep the starter's entrypoint and implement strict input parsing / output serialization contract tests.
3. **Metadata loader.** Verify base fingerprint and load explicitly permitted coverage/import/fixture maps.
4. **Patch parser.** Parse every path and hunk; represent add/delete/rename; strict unsupported state.
5. **A+E+F conservative selector.** Build candidate union; preserve evidence; monotone widening; full-suite fallback when inventory valid.
6. **Output validator.** Validate every commit, every test ID, all uniqueness and worker constraints before stdout.
7. **Scheduler baselines.** Run all selected tests on one worker; compare LPT, stable greedy and round-robin; sweep k=1..8.
8. **Official sample safety gate.** Zero omitted known failing tests across all public sample commits; diagnose any miss before optimization.
9. **Performance/total-score gate.** Measure selector CPU, system CPU, simulated cost and wall/RSS in official container.
10. **Generalization/adversarial gate.** Run structural synthetic holdouts from P09/P10.
11. **Optional enrichment.** Only after written permission and ablation; one feature at a time (AST, symbols, NameRTS).
12. **Clean-room release.** Build from public repo with no local caches or credentials; verify MIT notices and final score.

Do not parallelize contract decisions or shared module ownership. Parallelize independent test fixtures, static analysis experiments, graph experiments and scheduler benchmarks after interfaces are frozen.
