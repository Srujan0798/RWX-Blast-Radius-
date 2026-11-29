# TOOL AND LICENSE AUDIT (PROPOSED TOOLING — NOTHING CLAIMED INSTALLED)

Legend: Role = where the tool would serve (component letters per
`07_WINNING_TECHNICAL_ARCHITECTURE/PRIMARY_ARCHITECTURE.md`). Status: recommended / deferred /
rejected for the Phase 2 start. All licenses must be re-verified against the pinned version at
Phase 2 adoption ("verify Day 1" notes). Sources: standard upstream distributions; no vendored
copies exist in this archive.

| Tool / library | License (verify Day 1) | Role | Status | Rationale |
| --- | --- | --- | --- | --- |
| Python 3.11+ stdlib: `ast`, `difflib`, `json`, `sqlite3`, `argparse`, `hashlib` | PSF | B, C, D, E, G, I, J, K, L, M | **recommended** | Zero CPU/licence overhead at runtime; deterministic |
| `sqlglot` @ eb11aec4 (pinned target) | MIT (verify LICENSE at pinned commit) | subject of the challenge | required | It is the repository under test; we analyze it, we do not modify it |
| `coverage.py` | Apache-2.0 (verify) | F (build-time only) | **recommended** | Line-map collection at build time if rules allow executing tests at build (Q13) |
| `pytest` | MIT | F, metadata collection (build-time) | **recommended** | Test collection/node-id ground truth; matches tests.json `id` format |
| `networkx` | BSD-3 | G, H | deferred | Graph is small; plain adjacency dicts likely suffice; avoid runtime pull |
| `LibCST` | MIT | C, D | deferred | Lossless transforms unnecessary; stdlib `ast` is enough and lighter |
| `tree-sitter` (+ Python grammar) | MIT | C, D | rejected (Phase 2 start) | Native builds on Apple Silicon = fragility for no proven gain |
| `jedi` / `rope` | MIT | C, D | deferred | Resolve-vs-overapprox tradeoffs unproven for this task |
| `orjson` / `msgpack` | MIT / Apache-2.0 | A (metadata serialization) | deferred | stdlib `json` + `sqlite3` adequate at our scale |
| Docker / Dockerfile | Apache-2.0 (tool itself) | O | required by rules | Dockerfile at repo top is a submission requirement [S01] |
| Local scorer (from starter kit) | per starter (inspect Day 1) | M (oracle) | required | Ground-truth replica target for Gate G0.2 |
| LLM/agent frameworks (dev-time) | various | development only | dev-only | Never in the shipped image (ADR-002/ADR-007) |

## Compliance notes

- Our submission repository must be MIT-licensed with third-party attribution retained
  (`12_SOURCE_AND_EVIDENCE/LICENSE_AUDIT.md`).
- sqlglot upstream license must be recorded at the pinned commit; do not assume.
- No third-party repository trees are vendored into this archive (P11 §14 check 8).
