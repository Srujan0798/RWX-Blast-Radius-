# 07 — Failure and Fallback Flow
```mermaid
flowchart TD
  ST["stage error"] --> W{"which stage?"}
  W -->|patch parse| A["A file-level closure, else RUN_ALL"]
  W -->|apply for T1/XC| D["skip T1/XC; keep D answer"]
  W -->|unknown file / R8| A
  W -->|XC crash / timeout / __file__ mismatch| S["emit S (D/E answer)"]
  W -->|packer budget| L["LPT result"]
  W -->|validator| R["one-worker RUN_ALL line"]
  W -->|wall governor near limit| G["disable XC for remaining commits"]
  A & D & S & L & R & G --> OUT["valid line; worst case ≤ run-all cost"]
```
