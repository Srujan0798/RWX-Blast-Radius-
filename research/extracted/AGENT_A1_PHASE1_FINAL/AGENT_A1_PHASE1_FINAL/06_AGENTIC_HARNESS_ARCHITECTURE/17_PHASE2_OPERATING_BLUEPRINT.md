# Phase 2 Operating Blueprint (Immediate Execution Plan)

1. **T+00:00–00:45 (P0 Bootstrap):** Unpack `blast-radius-sample.tar.gz`, verify `make sample` (`1614.1 s`), initialize `/governance/` ledgers and `CLAUDE.md`, install `headroom` + `graphify`.
2. **T+00:45–04:00 (Maps & Floor):** `A4` builds `eb11aec` coverage + import + fixture maps (`<5 MB`); `A7` submits first `0`-miss baseline checkpoint.
3. **T+04:00–14:00 (Core NameRTS + LPT):** `A5` + `A6` implement NameRTS symbol propagation + `k*` LPT on isolated worktrees; hourly submissions on every verified `0`-miss improvement.
4. **T+14:00–24:00 (Council Adversarial Loop):** Council (GPT/Claude/Grok) generates 30+ unseen-style `sqlglot` traps; prune only proven safe edges.
5. **T+24:00–28:30 (Freeze & Verify):** Full clean `linux/amd64` rebuild, `--network none --user nobody` check, `<20 MB` repo check, lock final commit.
