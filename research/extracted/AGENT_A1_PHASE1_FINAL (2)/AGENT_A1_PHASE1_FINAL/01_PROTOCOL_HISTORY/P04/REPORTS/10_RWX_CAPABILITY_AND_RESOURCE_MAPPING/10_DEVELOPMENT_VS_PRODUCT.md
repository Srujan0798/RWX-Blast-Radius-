# Development-Time vs Product-Time Integration and Compliance

## Hard boundary

The nine-part operating architecture is mainly a development system. The RWX submission is an offline, resource-bounded program. A feature being useful to agents does not make it suitable or permitted inside the product.

| Capability | Development-time use | Product-time candidate | Product-time default |
|---|---|---|---|
| GPT / Claude / Kimi / other high-tier models | Design alternatives, explain code, research, red-team | None required | Exclude remote model calls |
| Council of Kangs | Independent design/review | None | Exclude |
| Hierarchical agents | Parallel investigation and implementation | None | Exclude |
| Research papers | Inform methods and assumptions | Implement the selected algorithm | No paper/framework runtime dependency |
| Skills/repositories | TDD, debugging, source exploration, review | None; only authored code may enter | Exclude skill runtime |
| MCP/plugins | Git/docs/IDE integrations | None | Exclude network plugin clients |
| Harness | Worktree/task/test/score/review loop | Minimal deterministic executable control flow | Keep product small; no agent framework |
| Code graphs | Source map and impact reasoning | Compact baseline import/coverage/fixture index and traversal | Candidate, subject to rules and Phase 2 measurement |
| Persistent memory | Git-backed project and research state | Static baseline map files | No external memory service |
| Event/state systems | Govern development task flow | Deterministic finite state of one run | No generic distributed orchestration |
| CI/remote compute | Linux/amd64 builds, tests and measurements | Docker image only | Product must run offline |

## Fairness boundary

The current RWX rules as documented in P02 allow baseline-derived maps such as coverage, imports and fixtures and permit running tests against the pinned base during build to generate such maps. They prohibit precomputed lookup tables mapping patches or classes/kinds of edits to the tests they break. The final contains unseen changes.

Safe design principles:
- Every committed map should be derivable from pinned baseline source/test behavior and record its source commit and command.
- Do not persist sample `answers.json` mappings as an algorithm input.
- Do not hash patches or classify edit patterns and use a precomputed known-failure answer.
- Do not memorize `patch → failing test set` or `edit kind → failing tests`.
- Runtime analysis must derive candidates from the actual current patch and generic base-derived structural maps.
- If an edge type or map's permissibility is unclear, stop and request organizer clarification or exclude it until confirmed.

## Product output/runtime constraints

- One output JSON line per input commit.
- Exactly the allowed top-level fields and known test numbers; no duplicates.
- No more than eight non-empty workers.
- Strict UTF-8 and stdout cleanliness; diagnostics to stderr.
- No runtime network, no assumption of writable root filesystem, run as `nobody`, respect temp/process/output limits.
- No secrets, model keys or credentials in image/repository.

All code, data maps, dependencies and build steps must comply with event licensing and repository requirements. Inspect every third-party license and transitive dependency before incorporating source code. Skill markdown copied into a public submission may carry its own licensing obligations; prefer treating skills as developer instructions rather than copying them into the product.

## Compliance verification gate

Phase 2 must inspect the actual starter and current rules, then make a checklist with a source link for each permitted/prohibited operation. A7 (red-team) reviews map provenance. No feature ships solely because this document proposes it.
