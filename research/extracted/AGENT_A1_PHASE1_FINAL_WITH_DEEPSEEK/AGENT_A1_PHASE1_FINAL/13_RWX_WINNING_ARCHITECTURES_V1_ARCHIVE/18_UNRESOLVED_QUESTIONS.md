# Unresolved Questions — P07

1. Exact Python interpreter and minor version in official build/runtime images?
2. Is test execution/instrumentation at build time explicitly permitted beyond coverage, import and fixture maps listed by the rules?
3. Are per-test accessed-name sets or runtime invocation metadata allowed? Do not use until confirmed.
4. Is line-level coverage available per pytest test ID under the official environment, and what is its overhead?
5. What exact pytest plugins, import hooks, conftest fixtures and environment setup are used?
6. How should `pytest` node IDs mapping to file-level NameRTS test identities be normalized?
7. How are renamed/deleted files represented in patch inputs and does the scorer normalize them?
8. What are the official Docker image's architecture and filesystem paths? Confirm in Phase 2.
9. Can a package-level fallback be bounded without missing tests that import a shared package initializer?
10. What fraction of sqlglot source uses dynamic dispatch, decorators, registries or module-level side effects?
11. What is actual build-time budget consumed by permitted instrumentation and index generation?
12. What artifact size and startup cost result from coverage/name graph indexes?
13. Does the official scorer's `CPU time` include all forked process CPU as documented, and how do chosen worker mechanisms change it?
14. Does test order within one worker have any indirect effect on runtime or CPU, beyond makespan formula? Test once; do not assume.
15. How representative are the 30 sample commits of the final unseen change categories?
16. Are any precomputed data derived from test execution other than named allowed maps subject to organizer restrictions?
17. Are third-party parser/dependency licenses compatible with the event's required MIT release and repository/image constraints?

## Required organizer clarification

Ask specifically whether the following are allowed baseline-derived artifacts: per-test accessed-name sets, critical-function invocation sets, dynamic import observations, and test-specific symbol/bytecode-use traces. The existing rules clearly identify coverage, import and fixture maps, but do not automatically authorize every runtime trace technique used by a research paper.
