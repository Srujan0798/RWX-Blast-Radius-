# Competing End-to-End Architecture Portfolio

1. **Arch A — Conservative File/Coverage Baseline:** Changed files -> transitive import + `conftest.py` + file coverage -> $k=3$ or $k^*$ LPT.
2. **Arch B — Static AST & Symbol Selector:** Diff hunks -> AST defs/refs -> static module/class/function lookup -> $k^*$ LPT.
3. **Arch C — NameRTS-Inspired Graph Selector:** Clean-room bipartite `CodeElement`–`Name` graph (`dis.hasname`), `non-attr`/`sure-attr`/`amb-attr` pruning, build-time critical probes -> $k^*$ LPT.
4. **Hybrid 1 — Coverage + Import Safety Floor:** Test-body `coverage.py` (excluding import-time lines) + transitive import/fixture expansion + 4-tier guard -> $k^*$ LPT.
5. **Hybrid 2 — Incremental Hybrid Intelligence (Preferred):** Hybrid 1 + NameRTS symbol propagation + source-inspecting test guard + $k^*$ LPT + 1-swap refinement.
