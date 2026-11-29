# Novel Combinations and Simplification Opportunities

## Combination 1 — Coverage-supported NameRTS-style graph

Use per-test coverage to map executed baseline lines/elements and static name-graph reachability to represent semantic dependencies. Combine by union, not intersection. Coverage can add tests where direct execution evidence exists; graph reachability can add tests when baseline coverage has not exercised the changed path. Added code maps to enclosing elements and uncertainty widening.

**Potential value:** coverage supplies empirical evidence; name graph supplies structural breadth.  
**Risk:** combined union may grow toward file-level/full-suite sizes.  
**Experiment:** compare coverage-only, name-only, union and union+fallback for score/misses/CPU.

## Combination 2 — Context-sensitive static graph with uncertainty-preserving pruning

Use lexical scope and explicit import context for high-confidence name resolution. For `self`/`cls` accesses, include class hierarchy candidates. For ambiguous object attributes, preserve candidate definitions rather than aggressive pruning. Dynamic or runtime-dependent name operations force wider selection.

**Potential value:** reduce name graph cascades without treating uncertain edges as false.  
**Risk:** context inference itself may be wrong under descriptors/metaclasses/dynamic MRO.  
**Experiment:** no pruning vs only high-confidence lexical pruning vs class-context pruning; measure misses and extra selected tests.

## Combination 3 — Change-to-element index + reverse test postings

At build time, index source spans to code-element IDs and each relevant element to tests. At runtime, changed hunk ranges map to element IDs, then reverse postings produce candidate tests. Store compact IDs/arrays and incrementally traverse only the affected subgraph.

**Potential value:** reduce per-commit parsing/traversal overhead.  
**Risk:** larger build artifact; interval mapping edge cases.  
**Experiment:** full graph traversal vs precomputed reverse postings vs bitsets; measure CPU, RSS, artifact bytes, exact selected set.

## Combination 4 — Risk tiers + exact score-aware worker sweep

First determine a conservative selected set via D/E. Then sweep worker count 1..8 and deterministic assignment methods without changing selection. A scheduler cannot justify a more aggressive selector; it is a separate optimization.

**Potential value:** improve makespan while preserving miss behavior.  
**Risk:** CPU and worker overhead can make highest concurrency worse.  
**Experiment:** same set across k and algorithms; compare official full score, not only worker loads.

## Combination 5 — Incremental static hybrid with selective fallback

Maintain baseline indexes. Recompute only changed element mappings and reachable subgraph. If parsing, symbol resolution or dynamic semantics are uncertain, fall back broadly. This is the proposed G implementation path.

**Potential value:** best balance between per-commit analysis speed and structural selection.  
**Risk:** caches become stale if they depend on any commit-specific answer; artifact correctness/versioning is essential.  
**Experiment:** deterministic rebuild vs incremental update; verify identical decisions for same patch and artifact version.

## Methods not promoted

- **Machine learning classifier:** no adequate labelled training volume or calibration evidence is established; a model could hide false negatives and add runtime overhead. Keep out of initial candidate.
- **Historical failing-test lookup:** prohibited by rules; reject.
- **Aggressive call-graph-only pruning:** PyCG's benchmark recall is not complete, and Python dynamic behavior remains; reject as sole selector.
- **Test prioritization solely for early fail detection:** RWX scores selected set and worker makespan; if order does not change selected set, worker load or measured CPU, no direct score benefit. One reorder-only experiment is enough.
- **Heavy generic graph database:** unnecessary for a small immutable build artifact and 3-minute runtime; prefer integer adjacency/postings unless benchmarks justify more.
