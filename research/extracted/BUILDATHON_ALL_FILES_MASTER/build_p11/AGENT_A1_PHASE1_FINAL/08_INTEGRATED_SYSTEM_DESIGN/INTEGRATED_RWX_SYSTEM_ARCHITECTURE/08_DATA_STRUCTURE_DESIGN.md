# 08 — DATA STRUCTURE DESIGN

P08 FILE 08 | AGENT A1 | 2026-11-21 | Protocol §5: precise representations; per-structure: stored
information, access pattern, construction cost, query cost, memory cost, serialization cost, expected
scale, simpler alternative. Verdict first: **no database, no graph framework, no numpy — dicts,
arrays, and int bitsets suffice** (AD-05/AD-07; protocol §5 final line honored).

## 1. Structure register

### DS-1 Duration table — `list[int]` (ms), index = test number
Stored: d(n) for n ∈ 0..1619. Access: random by index (M8 hot loop). Build: parse tests.json once
(≈20 ms). Query: O(1). Memory: ~13 KB (small-int list) → tuple for immutability. Serialize: none
(runtime input). Scale: 1,620. Simpler alternative: none needed.

### DS-2 Test bitsets — Python `int`
Stored: membership over 1,620 tests → 203 bytes/int. Access: OR/AND/iteration via `m & -m` bit tricks.
Build: free. Query: O(words)=O(26). Memory: 203 B per set. Serialize: n/a (in-memory). Scale: any
layer set. Simpler alternative: set[int] (works, ~10× memory, slower unions) — bitsets chosen for
M5 hot path (AD-07).

### DS-3 Coverage reverse index (A1) — `dict[file_id -> int bitset]` + string table
Stored: per source file, the tests whose recorded run covered it. Access: by file id (M5 L1).
Build: B4 labeled run → aggregate (build-time). Query: O(1) + bitset ops. Memory: ≈ size of
artifact (0.3–0.8 MB). Serialize: columnar binary. Scale: ~400 source files × tests.
Simpler alternative: JSON dict of lists — rejected on integrity+size grounds (AD-05).

### DS-4 Function-range table (A2) — `{file_id: array[(start, end, symbol_id)]}` + `symbol_id -> bitset`
Stored: def line ranges + covering tests. Access: hunk-range intersection per changed file (M5 L1b).
Build: B4 AST join. Query: binary search per file O(log k). Memory: 0.5–1 MB. Scale: ~10⁴ symbols.
Simpler alternative: line-level only (lose function granularity; kept as E-06 fallback).

### DS-5 Import graph (A3) — `dict[module_id -> list[module_id]]` + reverse `dict[module_id -> int bitset of tests]`
Stored: import edges (incl. flagged conditional/dynamic sites) + transitive importing-test masks.
Access: by module id (M5 L2b, M7 insurance). Build: B3 (closure precomputed at build — runtime does
NO transitive traversal for imports). Query: O(1). Memory: ~0.1 MB. Scale: ~100 modules.
Simpler alternative: runtime closure — rejected (CPU charged; build is free).

### DS-6 Fixture map (A4) — `dict[fixture_id -> int bitset]`
Stored: fixture/conftest node → dependent tests. Access: by fixture id (M5 L1f). Build: B5. Query:
O(1). Memory: ~0.1 MB. Scale: ~100 fixtures. Alternative: conftest-directory rules only (kept as
fallback when fixture semantics exceed the recorded map — R7-class scenario, 13_ §2).

### DS-7 Name graph (A5) — parallel arrays: `elem_def_names[]`, `elem_use_names[]`, `name_users: dict[name_id -> bitset(elem)]`, `AN: list[int] (per test)`, `Visible: list[int]`
Stored: bipartite Def/Use edges (incl. string-literal edges), per-test used-name masks, per-test
visible-name masks. Access: M4 `reachable_names` (reverse BFS over name_users ∩ def edges),
`tests_for_names` (mask AND over AN). Build: B3+B4. Query: O(reachable edges) BFS, ms-class.
Memory: 3–8 MB artifact; RSS est. ≤ 200 MB total process. Scale: ~10⁴ elements, ~10⁵ edges.
Simpler alternative: module-level matching only (module-granularity L2 — the demotion ladder target).

### DS-8 Checksum tables (A6) — `dict[file_id -> uint64]`, `list[uint64]` per element, `dict[file_id -> TopSymbol tuple]`
Stored: content fingerprints + top-level symbol tables. Access: M3 changed-element diff + structural
delta + import-safety proof. Build: B3 compile+hash (seconds). Query: O(changed files). Memory:
~0.5 MB. Scale: ~400 files, ~10⁴ elements. Alternative: text-diff-based change detection (weaker:
comment-insensitivity lost).

### DS-9 Trigger registry (A7) — `dict[target_id -> tier]` + site-kind list
Stored: dynamic-construct sites with expansion tier. Access: membership + expansion (M7 L3).
Build: B3 audit. Query: O(1). Memory: ~0.05 MB. Alternative: none (this IS the simple form).

### DS-10 Calibration record (A8) — small struct: `theta0: float|None`, `p_hat`, `wilson`, `provenance`
Access: single read (M7 gate). Build: B6. Memory: ~1 KB.

### DS-11 Selection audit — `dict[test_number -> list[str]]`
Stored: per-test provenance (06_ §3). Access: E-13/E-18 measurement + audit. Memory: bounded by
|S| (typically ≤ few hundred). Alternative: none — required for auditability (protocol §3 M6).

## 2. Cross-cutting decisions

- **Integer identifiers everywhere** at runtime (file_id, module_id, elem_id, name_id interned in the
  artifact string tables) — strings only at I/O boundaries.
- **No in-memory caches beyond loaded artifacts** — the batch is one pass; a cache would be dead weight.
- **No /tmp state** — ≤ a few KB scratch if a debug dump is requested (64 MB cap, read-only disk rule).
- **Serialization**: only A1..A8 (build→image). Runtime serializes nothing except output lines.

## 3. Scale sanity (why lightweight suffices)

Worst-case live sets: full suite = 1,620 tests (bitset 203 B); name masks ~10³ bits; edges ~10⁵.
Total RSS estimate ≤ 200 MB including interpreter — 5% of the 4 GB envelope. The elaborate
infrastructure the protocol warns against (databases, graph engines) has no scale justification here.
