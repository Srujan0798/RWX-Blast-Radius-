# 02 — Data Flow (integrated candidate CPX-1)
```mermaid
flowchart TB
  subgraph Inputs
    TJ["/data/tests.json<br/>numbers, ids, seconds, skipped"]
    PC["/data/commits/*.patch<br/>diff vs pinned commit"]
  end
  subgraph Shipped_maps["Shipped maps (built from pinned commit)"]
    ML["M_line"]; MO["M_once"]; MM["M_module_users"]; MP["M_open"]; MD["M_dialect"]; SX["span index"]; HV["heavy-test fine evidence"]; XE["XC eligibility + flaky list"]
  end
  PC -->|hunks| SEL["Selector (rules R1–R8, T1)"]
  SX --> SEL
  ML & MO & MM & MP & MD & HV --> SEL
  SEL -->|S + tiers| POL["Policy E"]
  TJ -->|durations| POL
  POL -->|S| XC["XC-lite (gated)"]
  XE --> XC
  XC -->|S or ∅| PK["Packer F"]
  TJ -->|durations| PK
  PK -->|workers| VAL["Validator R"] -->|JSON line| OUT["stdout"]
```
