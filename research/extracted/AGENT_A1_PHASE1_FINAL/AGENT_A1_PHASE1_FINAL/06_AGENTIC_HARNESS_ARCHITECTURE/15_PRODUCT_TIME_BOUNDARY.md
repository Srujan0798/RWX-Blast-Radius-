# Product-Time Boundary (`linux/amd64` Offline Container)

```
/data/tests.json + /data/commits/*.patch (Read-Only)
         |
         v
[Selector Binary / Python CLI (user: nobody, --network none)]
   |-- Loads precomputed <5 MB eb11aec maps (coverage, imports, fixtures, NameRTS)
   |-- Parses unified diff -> AST changed symbols + conservative fallback
   |-- Runs k* in 1..8 Graham LPT + 1-swap packing
         |
         v
stdout: 1 JSONL line per commit (<= 2 MB) | stderr: logs
```

- **Crosses Boundary:** Precomputed `eb11aec` static maps (`<5 MB`), deterministic Python/Rust selector & LPT packer.
- **Stays Outside:** All LLMs, Council, MCP, skills, harnesses, `Claude-Mem`, `Headroom`, `Graphify`, and any network/patch-history lookup.
