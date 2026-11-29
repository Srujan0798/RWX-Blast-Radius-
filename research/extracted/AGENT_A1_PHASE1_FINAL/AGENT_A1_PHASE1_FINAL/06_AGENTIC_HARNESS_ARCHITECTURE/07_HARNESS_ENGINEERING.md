# Harness Engineering

- **Primary Interactive Harness:** **Claude Code** (`CLAUDE.md` + `MEMORY.md`) wrapped via `headroom wrap claude` and `graphify claude install` hooks.
- **Secondary Batch Harness:** **DeepSeek Harness** (`dsh`) for isolated, repeatable synthetic-patch generation and `LPT` parameter sweeps.
- **Local M4 Pro Resource Allocator:** Cap concurrent Docker/pytest workers at `<= 4` (~10–12 GB RAM) inside 24 GB unified memory so macOS + harness + editor never swap.
