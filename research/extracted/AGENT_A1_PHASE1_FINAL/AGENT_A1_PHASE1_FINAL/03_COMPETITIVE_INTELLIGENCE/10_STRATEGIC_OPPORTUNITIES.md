# Strategic Opportunity Register (Ranked)

1. **NameRTS Bytecode/AST Symbol Graph + Coverage Union:** Cuts file-level false positives in large `sqlglot` modules while keeping conservative safety (`HYPOTHESIS`, High impact, Medium complexity, Phase 2 gate: 0 misses on 30 samples).
2. **Exact Per-Commit $k^* \in [1..8]$ LPT/MULTIFIT Packing:** Eliminates unnecessary `2 s/worker` overhead on small commits (`INFERRED`, High impact, Low complexity).
3. **Source-Inspecting & Dynamic-Hook Test Detector:** Scans `sqlglot/tests` at build time for `inspect.getsource`, `__doc__`, metaclass/registry tests to prevent unseen comment/decorator misses (`HYPOTHESIS`, High impact, Low complexity).
4. **Low-CPU Static Map Precomputation (<5 MB):** Keeps selector CPU `< 0.5 s` (`VERIFIED` allowed, Medium impact, Low complexity).
