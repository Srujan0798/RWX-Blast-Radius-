# Validation Stage F — Controlled Ablation Studies (`EXP-F01`..`EXP-F12`, Status: `PLANNED`)

Every ablation removes **one** component $X$ from **Hybrid 2** while holding commits, `tests.json`, hardware (`linux/amd64`), and 3-run middle scoring constant. Any expensive component that fails to improve `OFFICIAL_SCORE` or safety is pruned.

| Exp ID | Removed Component $X$ | Question Answered | Rejection / Removal Criterion |
| --- | --- | --- | --- |
| **EXP-F01** | AST Symbol Spans (`M3`) | Does hunk-to-symbol mapping beat file-level line mapping? | Remove if `OFFICIAL_SCORE` delta `< 1.0 s` and `0` misses without it. |
| **EXP-F02** | Symbol-Level Granularity | Does class/function granularity beat module granularity? | Remove if selection ratio reduction `< 5%`. |
| **EXP-F03** | NameRTS Name Graph (`M4`) | Does clean-room NameRTS beat Hybrid 1? | Switch to Backup (**Hybrid 1**) if delta `< 3.0 s` or any miss occurs. |
| **EXP-F04** | Import Graph (`Visible[t]`) | Does import closure prevent misses on new/moved symbols? | Retain if removing causes any miss or unsafe drop. |
| **EXP-F05** | Test-Body Coverage Bitsets | Does dynamic coverage catch edges missed by static NameRTS? | Retain if removing causes any miss (expected: critical). |
| **EXP-F06** | Fixture Map (`conftest.py`) | Does fixture tracking prevent setup-level misses? | Retain if removing misses any fixture-bound test. |
| **EXP-F07** | Transitive Propagation | Is 1-hop/multi-hop transitive closure needed beyond direct hits? | Adjust hop depth if `> 1` hop adds FPs without recall gain. |
| **EXP-F08** | Context Pruning (`non-attr`/`sure-attr` + `N=500`) | How much FP time does context pruning cut without misses? | Disable `sure-attr` pruning if it causes any miss. |
| **EXP-F09** | 4-Tier Uncertainty Guard (`M7`) | Does `M7` prevent `+300 s` penalties on adversarial edits? | Mandatory retain if any adversarial miss occurs without it. |
| **EXP-F10** | $k^*$ LPT+1-Swap (`M8`) | How much does adaptive $k^*$ save vs fixed `k=3`? | Simplify to pure LPT if 1-Swap saves `< 0.2 s`. |
| **EXP-F11** | In-Memory Bitset Caching | Does bitset caching cut `cpu_s`? | Measure `cpu_s` delta; keep if `cpu_s` drops `> 0.1 s`. |
| **EXP-F12** | Precomputed Layer A Metadata | What is the runtime `cpu_s` penalty if built at runtime? | Mandatory precompute if runtime build approaches `3m` limit. |
