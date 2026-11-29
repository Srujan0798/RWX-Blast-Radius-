# Development-Time Architecture (MacBook Pro M4 Pro + Cloud Models)

```
[Tier 1: Chief Architect A1 + Council (GPT / Claude / Grok)]
         |  (Reads/Writes Git Ledgers + Claude-Mem)
         v
[Control Plane: TASK_GRAPH DAG + Worktree Locks + Pre-Merge Gate]
         |
   +-----+--------------------+--------------------+
   v                          v                    v
[wt-maps: A4]          [wt-selector: A5]    [wt-scheduler: A6]
(Graphify + coverage)  (Superpowers/Ponytail)(DeepSeek Harness)
   +-----+--------------------+--------------------+
         |
         v
[Tier 4 Verification: A7 Docker linux/amd64 + make sample + Headroom]
```
