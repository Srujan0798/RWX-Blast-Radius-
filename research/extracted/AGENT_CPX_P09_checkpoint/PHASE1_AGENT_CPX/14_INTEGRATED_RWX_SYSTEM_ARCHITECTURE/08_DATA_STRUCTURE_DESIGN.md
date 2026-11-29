# 08 — Data Structure Design
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

Measured numbers are from **E-P8-1/E-P8-2/E-P8-3**: sandbox x86, Python 3.14.8, the P05 coverage DB and the kit sample `tests.json`. The product targets Python 3.13 on the grader's amd64 runner, so these numbers indicate **shape and order of magnitude only** [VF for the measured quantity; HY for transfer to the grader].

## 1. Core choice: a Python `int` as a bitset over test indexes
- A selection over N ≈ 1,620 tests is a 203-byte bitset (E-P8-1).
- Union is `a | b` (C-speed big-int OR). Membership is `bits >> i & 1`. Expansion to a list is a single pass at emit time.
- The 100-line union-and-expand probe ran under the 10 ms clock resolution (E-P8-1).
- **Simpler alternative:** `set[int]`. It is 10–50× larger in memory for big sets and slower to union. It is kept only for the final `frozenset[int]` of catalog numbers given to M8.

## 2. Structures
| # | Structure | Stored information | Access pattern | Construction cost | Query cost | Memory | Serialization | Scale | Simpler alternative (and why not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DS-1 | `TestCatalog` (tuple + 2 dicts) | number, id, ms, file | by id (map translation), by number (ms) | 1 pass over tests.json (E-P8-2: < 10 ms clock resolution) | O(1) | ~0.5 MB | n/a (input) | 1,620 (sample); final count unknown | — |
| DS-2 | map-index → number table (`list[int]`, −1 if absent) | translation from map test index to catalog number | per selected bit | O(N) once per batch | O(popcount) | ~13 KB | n/a | N ≈ 1,620 | ship numbers (rejected: numbering may differ, D-09) |
| DS-3 | **bitset table** (`list[int]`) | distinct coverage bitsets | by bitset id | decode 0.01 s CPU for 6,958 rows (E-P8-1) | O(1) | ≈ 1.4 MB raw ints | `bytes` rows of ⌈N/8⌉, little-endian, zlib-9 | 6,958 line-level / 2,414 function-level | JSON lists (12.1 MB raw, 0.24 s decode, E-P8-1) |
| DS-4 | per-file line array (`bytes`, struct `<II` (line, bitset_id), sorted) | line → bitset id | binary search, lazily per touched file | decoded only for touched files | O(log L) | 8 B per covered line (38,220 lines → 306 KB) | raw bytes in the same zlib blob | 170 files | dict per file (≈ 100 B/entry in CPython) |
| DS-5 | span index per file: sorted `tuple[(start, end, span_id, kind, flags)]` | lexical scopes and their function-level bitset id | bisect by line; parent walk | build-time `ast` walk | O(log s) | ≈ 3,386 function spans (E-P8-1) + classes | compact JSON arrays, zlib | 184 sqlglot .py files (pinned tree) | recompute at runtime from source (rejected: CPU on every commit) |
| DS-6 | name → reader-span ids (`dict[str, tuple[int,…]]`) + hub set | bytecode name readers | dict lookup | `compile` + `dis` at build | O(1) + O(readers) | planned ≤ 1 MB decoded | JSON {name: [ids]}, zlib | P05: 1.87 MB name graph | AST-only names (misses attribute reads in comprehensions; bytecode is exact for compiled code) |
| DS-7 | def-graph adjacency (`list[tuple[int,…]]` by node id) + `dict[(module,cls,name)] → id` | definition dependencies | BFS | build-time AST | O(V+E) bounded by 2,000 nodes | small (planned < 0.5 MB) | JSON arrays, zlib | module/class-level bindings | none needed beyond this; a graph library is unjustified (P08 rule) |
| DS-8 | class hierarchy (`dict[cls_id] → tuple[sub_ids]`) + MRO-bases-defining index | inheritance | BFS / lookup | build-time | O(subclasses) | small | JSON | hundreds of classes | — |
| DS-9 | fixture maps: `dict[path] → bitset_id`, `dict[dir] → bitset_id`, `source_readers: dict[path] → bitset_id` | open/listdir traces | lookup | build-time audit-hook run | O(1) | planned ≤ 0.3 MB | JSON, zlib, bitsets shared with DS-3 | 252 files under tests/ (pinned tree) | static string search for paths (incomplete: paths are built at run time, tests/helpers.py:35, S-185) |
| DS-10 | test structure: `dict[test_file] → tuple[(start, end, test_idx)]`, test-class hierarchy | R4 | lookup | build-time AST | O(log) | small | JSON | 1,620 tests | parse test files at runtime (rejected: CPU) |
| DS-11 | flags: `dict[span_id] → frozenset[str]`, `flaky` and `blind` bitsets | import-time-only, memoized, order-dependent, flaky, blind | lookup | build-time | O(1) | small | JSON | — | — |
| DS-12 | **run-all packing** (`Assignment`) | precomputed fallback line | once per batch | one k-sweep LPT over all tests (E-P8-3: run-all cost 36,817 ms at k = 4 on the sample) | O(1) reuse | ~7 KB serialized | built at runtime from the actual tests.json | 1 per batch | — |
| DS-13 | stdout buffer (`bytearray`) + byte counter | output lines | append | — | — | ≤ 2 MB (official cap) | ASCII JSON | ≈ 7,027 B per run-all line → 90 commits ≈ 0.63 MB worst case [VF arithmetic] | print per line (fine too; one flush keeps syscalls low) |

## 3. Artifact file format (single container, schema v1)
- `maps/MANIFEST.json`, uncompressed and small. It holds:
  - `schema`: 1;
  - `sqlglot_commit`: "eb11aec4be8cb2122afe713a4816662c3f0fb2fa";
  - `base_image`: the kit digest;
  - `requirements_lock_sha256`;
  - `coverage_version`;
  - `builder_git_sha`;
  - `source_tree_sha256`;
  - `test_ids_sha256`;
  - and, per artifact, `{file, sha256, bytes, rows}`.
- `maps/cov.bin.z`: a zlib blob made of a header, the bitset table (DS-3) and the per-file line arrays (DS-4) with a per-file offset index.
- `maps/*.json.z`: one zlib-compressed compact-JSON artifact per graph (DS-5 … DS-11).
- `maps/tests_index.json`: the ordered list of test ids, which defines the map test index.

**Why not pickle or marshal?** Both are stdlib and fast. But marshal is CPython-version-specific, and pickle executes code on load and is opaque in review. Compressed compact JSON plus one binary bitset blob is auditable, version-independent, and decodes in ≈ 0.01 s for the dominant artifact (E-P8-1) [AD].

**Why not SQLite?** The coverage DB is 7.4 MB (P05) and needs a query engine. The derived bitset form is 221 KB compressed (E-P8-1). "Avoid adding databases … if lightweight in-memory representations suffice" (P08 §5).

## 4. In-memory caching policy
- One process per batch (D-47). Artifacts are decoded lazily on first use and cached for the batch.
- A per-commit AST cache is not kept: patches are independent, and at most a few files are touched per commit.
- **No cross-commit memoization of results** keyed by patch content. A cache keyed by patch → tests would be the prohibited lookup table in spirit, even if it were built at runtime [AD; compliance note, 14].
