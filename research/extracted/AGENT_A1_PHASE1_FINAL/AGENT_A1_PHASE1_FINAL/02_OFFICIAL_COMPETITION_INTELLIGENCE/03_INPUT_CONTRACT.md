# Input Contract (`SRC-02`)

- **Patches:** `/data/commits/<id>.patch` — one standalone unified diff per commit against `sqlglot@eb11aec4be8cb2122afe713a4816662c3f0fb2fa` (`VERIFIED FACT`).
- **Test Metadata:** `/data/tests.json` — lists every test, numbered, with its file path and recorded runtime in seconds (`VERIFIED FACT`).
- **Unknowns Until Phase 2 (`UNRESOLVED`, `SRC-06`, `SRC-07`):** Exact JSON schema keys of `tests.json` (e.g., `id`, `nodeid`, `file`, `duration`, `skipped`), whether subtests appear as one entry or multiple, and exact `<id>` format.
