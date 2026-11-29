# Architectures A–G Overview
```mermaid
flowchart LR
  Patch[Unified Diff Patch] --> A[Arch A: File Import/Cov]
  Patch --> B[Arch B: AST Diff]
  Patch --> C[Arch C: NameRTS Graph]
  A & B --> D[Arch D: Hybrid Cov+AST]
  C & D --> E[Arch E: 4-Tier Uncertainty Guard]
  E --> F[Arch F: k* LPT+1-Swap]
  F --> G[Arch G: Integrated Hybrid Output]
```
