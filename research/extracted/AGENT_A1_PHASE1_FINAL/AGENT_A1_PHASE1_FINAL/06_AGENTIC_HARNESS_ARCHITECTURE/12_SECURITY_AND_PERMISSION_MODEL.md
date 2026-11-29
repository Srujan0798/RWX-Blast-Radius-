# Security & Permission Model

- **Worktree Isolation:** Specialists edit only their owned directories (`/maps/`, `/selector/`, `/scheduler/`, `/tests/`).
- **Main Branch Protection:** Only `A1` merges verified commits to `main`.
- **No Destructive Commands / No Secret Leakage:** Never commit tokens, private keys, or non-MIT Apache-2.0 source code; keep all submitted commits public on GitHub.
