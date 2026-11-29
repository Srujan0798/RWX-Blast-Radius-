# Development-Time vs Product-Time Separation Matrix

| Capability | Development-Time (M4 Pro + Cloud) | Product-Time (`linux/amd64` Container) | Compliance Check |
| --- | --- | --- | --- |
| **Frontier LLMs** | Architecture, Council, adversarial patch gen | **Excluded** (offline, no network) | Compliant |
| **Multi-Agent Council** | 7-agent worktrees & review | **Excluded** | Compliant |
| **Research Papers** | Algorithm selection & verification | **Implemented** as deterministic Python/Rust | Compliant |
| **30 Skills & MCP** | `Superpowers`, `Graphify`, `Headroom`, etc. | **Excluded** | Compliant |
| **Harnesses** | Claude Code + DeepSeek Harness | **Excluded** (single CLI entrypoint) | Compliant |
| **Graphs** | Full codebase exploration | **Precomputed `<5 MB` `eb11aec` maps only** | Permitted (`SRC-02`) |
| **Memory** | `Claude-Mem` + Git ledgers | **Excluded** (no patch history/lookup) | Compliant |
