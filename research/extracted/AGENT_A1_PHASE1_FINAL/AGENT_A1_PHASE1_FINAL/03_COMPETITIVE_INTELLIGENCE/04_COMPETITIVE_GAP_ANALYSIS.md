# Competitive Performance Gap & Target Scenarios

| Scenario | Target Score (Practice) | What Must Improve | Evidence / Status |
| --- | --- | --- | --- |
| **Baseline-Beating** | `< 1,614.1 s` | Basic file/import filter + 3–8 workers | `VERIFIED`: 138/141 teams already beat this (`11:40 IST`). |
| **Zero-Miss Competitive** | `175–210 s` | Sound coverage + import + fixture graph with 0 misses + 8-worker LPT | `INFERRED`: 35+ teams sit in `170–210 s`. |
| **Top-5 Contender** | `145–155 s` | Fine-grained symbol/AST pruning + optimal `k*` worker count per commit | `VERIFIED`: Ranks #3–#5 at `15:02 IST` (`146.3–151.5 s`). |
| **First-Place Challenge** | `<= 136.0 s` | Tightest sound NameRTS/dynamic-probe pruning + minimal CPU overhead (`< 1 s`) | `HYPOTHESIS`: `#1 1212` reached `136.1 s` at `15:02 IST`. |
