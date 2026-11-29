# Council Disagreement Register (Stage B)

*Governance Note:* Peer agent dossiers (`AGENT_02`–`AGENT_07`) are not present in this workspace; per P08/P10 rules, no peer conclusions are invented. Instead, `AGENT_01` challenges its own prior P07–P09 claims below.

| ID | Original Claim (P07/P08) | Counterclaim (P10 Red-Team) | Evidence & Reasoning | Required Experiment | Status | Recommended Action |
| --- | --- | --- | --- | --- | --- | --- |
| **DIS-01** | Lock **Hybrid 2** (NameRTS) as default Primary (`P07`/`P08`) | **Hybrid 1** should be built first; Hybrid 2 must earn promotion | `NameRTS` had `0.4%` commit misses (`arXiv:2605.25356v1`); `+300 s` penalty dominates `<3 s` precision gains | `EXP-E05` vs `EXP-E06` | **RESOLVED (Conditional)** | Build Hybrid 1 first; promote Hybrid 2 only on `EXP-E06` `0`-miss & `>=3s` win |
| **DIS-02** | Line-level coverage bitset hits are sufficient for direct impact (`P08`) | Line-level hits miss new lines (`+`) & unexecuted `else` branches | Added lines have no `eb11aec` coverage; enclosing-function union closes this gap | `ADV-EXP-C` | **MODIFIED** | Upgrade `M4`/`M5` to enclosing-function coverage union |
| **DIS-03** | Prune `N=500` high-degree names in NameRTS (`P07`/`P08`) | `N=500` pruning drops `sqlglot` `TRANSFORMS`/`FUNCTIONS` registries | Shared registries have `>500` references and cause silent misses | `ADV-EXP-B` | **REJECTED PRUNING** | Exempt `SharedVariable` & module dicts from `N=500` pruning |
| **DIS-04** | Use 6-layer Dependency Graph (`P08` `10_GRAPH_ARCHITECTURE.md`) | 6 coupled graphs add complexity with zero benefit over 3 flat bitset indexes | Bitwise OR (`|`) over 3 flat indexes is `O(1)` and bug-resistant | `EXP-F01..F07` | **SIMPLIFIED** | Replace 6-graph abstraction with 3 flat bitset/CSR indexes |
