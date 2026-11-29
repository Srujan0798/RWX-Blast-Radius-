# Research Area E — Graph Algorithms & Program Slicing

- **Bipartite Name-Element Graph + Bitset Reachability:** Representing `test_id -> reachable_elements` or `symbol -> test_bitset` via Python `int` bitsets (or roaring/numpy bitmasks) makes BFS/reachability across ~2,000–5,000 `sqlglot` tests take **< 5 milliseconds** per commit.
- **Program Slicing:** Full backward/forward PDG slicing in Python is unnecessary when AST hunk-to-enclosing-symbol mapping + NameRTS propagation + per-test coverage intersection achieves symbol granularity cleanly.
