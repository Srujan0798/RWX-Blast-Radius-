# Data Structure Architecture

Expected `sqlglot@eb11aec` scale (`UNRESOLVED` exact count until Phase 2): estimated `~200–450` Python files, `~1,000–6,000` tests, `~10,000–40,000` symbols.

| Structure | 1. Stored Info | 2. Access Pattern | 3. Build Cost | 4. Query Cost | 5. Memory Cost | 6. Serialization | 7. Expected Scale | 8. Simpler Alternative |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`TestCatalog` Bijection** | `test_id <-> dense_idx` (`0..N-1`) | `O(1)` dict/list lookup | `O(N)` at M1 | `O(1)` | `< 1 MB` | From `tests.json` | `1k–6k` tests | Direct string IDs everywhere (rejected: 10x slower sets) |
| **Coverage Line Bitsets** | `(file_id, line) -> Python int bitmask` | Exact line hit OR-union | `O(L * T_avg)` build-time | `O(1)` big-int `\|` | `~5–25 MB` | `zlib` delta-encoded JSON/bin (`<2 MB`) | `~40k` lines | `set[int]` per line (5–10x more RAM) |
| **Symbol Span Index** | `file_id -> sorted [(s, e, sym_id)]` | `bisect` on hunk line range | `O(S log S)` build-time | `O(log S)` | `< 2 MB` | JSON list | `~10k–40k` spans | Linear scan per file (`O(S)`) |
| **NameRTS CSR Graph** | `sym_id -> [name_ids]`, `name_id -> [(sym, ctx)]` | 1-hop / bounded BFS | `O(V + E)` build-time | `O(deg)` | `~5–15 MB` | Compact JSON | `~50k–200k` edges | NetworkX `DiGraph` (rejected: heavy RAM/startup) |
| **Import & Fixture Bitsets** | `mod_id -> test_bitset`, `fix_id -> test_bitset` | `O(1)` lookup on Tier 3/4 | `O(M + F)` build-time | `O(1)` | `< 2 MB` | JSON hex strings | `~300` modules | Runtime AST traversal (slow) |
| **Test Durations Array** | `dense_idx -> float seconds` | Indexed read in `M8` | `O(N)` at M1 | `O(1)` | `< 100 KB` | From `tests.json` | `1k–6k` floats | Dict lookup per comparison |
| **Critical Name Filter** | `set[int]` of `name_id`s with `deg > N=500` | `O(1)` membership test | `O(V)` build-time | `O(1)` | `< 100 KB` | JSON list | `< 1k` names | Hardcoded stopword list (less adaptive) |
