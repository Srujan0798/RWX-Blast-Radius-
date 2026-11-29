# Architecture Portfolio (Seven Distinct Candidates)

1. **Arch A — Conservative Baseline Selector:** Diff -> changed files -> transitive `import` + `conftest.py` closure -> fixed/simple worker split.
2. **Arch B — Python AST Static Analysis:** Diff -> changed AST defs/refs -> static module/class/function lookup -> worker split (no unsound call graph).
3. **Arch C — NameRTS-Inspired Dependency Graph:** Bipartite `CodeElement`–`Name` graph (`dis.hasname` / `co_names`), `non-attr`/`sure-attr`/`amb-attr` pruning, build-time critical-function invocation traces.
4. **Arch D — Hybrid Coverage + Static Graph:** Union/intersection of `eb11aec` test-body `coverage.py` and static AST/import edges.
5. **Arch E — Uncertainty-Aware Conservative Selection:** 4-tier confidence ladder expanding scope on `__init__.py`, `conftest.py`, metaclasses/registries, and source-inspecting tests.
6. **Arch F — Score-Aware Worker Scheduling:** Orthogonal optimizer choosing $k^* = \arg\min_{k \in 1..8}(\text{makespan}_k + 2k)$ via Graham LPT + 1-swap refinement.
7. **Arch G — Incremental Hybrid Intelligence (Preferred):** Precomputed `<5 MB` `eb11aec` hybrid graph (Arch D) + 4-tier uncertainty guard (Arch E) + $k^*$ LPT+1-swap scheduler (Arch F).
