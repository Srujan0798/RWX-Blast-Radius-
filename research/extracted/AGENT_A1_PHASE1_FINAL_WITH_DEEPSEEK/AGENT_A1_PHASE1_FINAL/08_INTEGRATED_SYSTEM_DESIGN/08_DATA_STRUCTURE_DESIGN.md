# P08 — Data Structure Design

Use standard-library structures first. Current evidence does not justify a graph database, vector database or external runtime service.

| Structure | Representation | Access pattern | Cost / notes |
|---|---|---|---|
| Test inventory | `list[TestMeta]` indexed by number | O(1) lookup | Convert seconds to integer ms once |
| Tests by file | `dict[str, tuple[int,...]]` | candidate file → test numbers | Built at runtime from tests.json |
| Source coverage | `dict[source_path, tuple[test_file,...]]` | changed source → test files | Explicit map category; file granularity is coarse |
| Import graph | `dict[module, tuple[imported_module,...]]` plus reverse index | changed module → importer closure | BFS/DFS O(V+E) in reachable region |
| Fixture graph | `dict[fixture_path, tuple[test_file,...]]` | changed fixture → consumers | Include conftest/autouse/config where discoverable |
| Path normalization | canonical repository-relative POSIX `str` | hash lookup | Reject absolute paths and `..` traversal |
| Candidate tests | `set[int]`, sorted tuple at boundary | union/dedup | Deterministic output |
| Risk flags | `frozenset[str]` | membership | Categorical; no invented probabilities |
| Reason trace | `dict[int, set[str]]` or file-level reasons | debugging | Internal only; not stdout |
| Import traversal | adjacency lists + `deque` + visited set/bitset | reverse BFS/DFS | Avoid cycles with visited set |
| Optional AST span index | sorted interval records per path | hunk → enclosing element | Permission-gated |
| Optional name graph | integer node IDs + adjacency arrays | definition/use propagation | Add only if allowed and measured useful |
| Worker loads | `list[int]` | least-load assignment | At most eight |
| LPT queue | `heapq[(load_ms, worker_index)]` | assign next longest test | O(n log k) per k |
| Artifact manifest | deterministic JSON + SHA-256 | startup validation | Compact and versioned |

## Path and test-number strategy

Prefer repository-relative, case-sensitive POSIX paths. Preserve Python/module semantics. Build artifacts reference test-file paths; runtime indexes `/data/tests.json` to map each path to its official numbered tests. More granular per-test coverage contexts require compliance clarification; do not assume generic coverage permission automatically covers every trace format.

## Size and memory targets

- Official repo cap: 20 MB. Design target: ≤16 MB to reserve 4 MB headroom; this is a target, not a measured artifact size.
- Runtime memory cap: 4 GB. Provisional peak RSS target: ≤2 GB; measure on official-like amd64.
- `/tmp`: target zero runtime writes; if required, design for ≤8 MB of 64 MB.
- Keep maps as sorted postings/compact JSON or TSV; avoid large Python object graphs if integer-coded adjacency is sufficient.

## Import-to-test linkage

`import_reverse` should include the complete baseline import relation across production and test modules where the map generator can establish it. Keep a `test_module_to_file` index derived from test paths. Given a changed module, reverse traversal yields dependent modules; intersecting visited modules with `test_module_to_file` produces test-file candidates. Coverage and fixture maps remain separate positive evidence sources. If the import graph is incomplete or dynamic imports are detected, widen rather than treating missing reverse edges as proof of no impact.
