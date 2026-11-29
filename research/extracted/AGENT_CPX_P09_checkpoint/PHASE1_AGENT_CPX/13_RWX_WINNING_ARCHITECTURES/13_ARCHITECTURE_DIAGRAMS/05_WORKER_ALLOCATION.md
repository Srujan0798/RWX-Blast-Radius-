# 05 — Worker Allocation Architecture
```mermaid
flowchart TD
  S["S with durations"] --> T{"T = Σd ≤ 4 s?"}
  T -->|yes| K1["k = 1: one worker"]
  T -->|no| SW["for k = 1..8"]
  SW --> SM{"|S| ≤ 20?"}
  SM -->|yes| BB["exact branch-and-bound (node budget)"]
  SM -->|no| LPT["LPT (≤ 4/3 − 1/3k of optimal)"]
  BB & LPT --> C["cost_k = max load + 2k"]
  C --> BEST["pick min cost_k"]
  K1 & BEST --> SL["slack fill borderline tests into non-max workers"]
  SL --> V["validator: unique ints, ≤ 8 non-empty workers"]
```
