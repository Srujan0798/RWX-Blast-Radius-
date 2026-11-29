# 08 — Integrated Candidate Architecture (CPX-1, ARCHITECTURE HYPOTHESIS)
```mermaid
flowchart TB
  IN["in: tests.json, patches"] --> PP["A. patch parsing → B. file identification"]
  PP --> NO["S. T1 no-op detector<br/>(C. AST + bytecode)"]
  NO -->|no-op| E0["[]"]
  NO -->|not no-op| RU["D. span index → I. coverage lookup, F. module users, K. fixtures, R5 overrides, R6 registry"]
  RU --> J["J. relevance + N. dedup"]
  J --> L["L. tier policy (E)"]
  L -->|T4| M["M. fallback"]
  L -->|S| XC["T. XC-lite (gated by X-01)"]
  XC -->|all pass| E1["[]"]
  XC -->|else| P["O. k sweep + P. LPT/exact + U. slack fill"]
  M --> P
  P --> R["R. output validation"] --> OUT["stdout"]
```
Letters refer to the algorithm portfolio rows in `09_ALGORITHM_COMPARISON.csv`.
