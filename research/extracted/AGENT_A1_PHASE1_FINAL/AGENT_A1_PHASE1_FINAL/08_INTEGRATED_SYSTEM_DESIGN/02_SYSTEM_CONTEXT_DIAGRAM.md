# System Context Diagram

```mermaid
flowchart TB
    subgraph DEV["Dev-Time Environment (M4 Pro + Agentic Harness — NOT Shipped)"]
        H["Claude Code + Headroom + Graphify + Superpowers"]
        MS["make sample / Local Evaluation Harness"]
    end

    subgraph BUILD["Layer A: Build-Time Pipeline (linux/amd64, 4 CPU, 8 GB, <=10m)"]
        SG["Pinned sqlglot @ eb11aec (Pure Python)"]
        BA["Layer A Analyzer (AST + Coverage + NameRTS + Fixtures)"]
        META["Compact Artifacts (/app/meta/*, <5 MB)"]
        SG --> BA --> META
    end

    subgraph RUNTIME["Layer B: Final Runtime Engine (linux/amd64, 2 CPU, 4 GB, 0-Net, RO Disk, /tmp<=64MB)"]
        IN1["/data/tests.json"]
        IN2["/data/commits/*.patch"]
        ENG["Modules M1-M10 (Deterministic Selector + k* LPT Scheduler)"]
        OUT1["stdout: 1 JSONL line/commit (<=2 MB)"]
        OUT2["stderr: Diagnostics & Audit Logs"]
        IN1 --> ENG
        IN2 --> ENG
        META --> ENG
        ENG --> OUT1
        ENG --> OUT2
    end

    DEV -. "Builds & Verifies" .-> BUILD
    DEV -. "Tests Parity" .-> RUNTIME
```
