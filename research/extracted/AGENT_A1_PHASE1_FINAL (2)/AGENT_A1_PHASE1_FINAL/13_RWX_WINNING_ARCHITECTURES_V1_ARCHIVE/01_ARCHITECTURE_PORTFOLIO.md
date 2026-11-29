# Architecture Portfolio — Seven Distinct RWX Hypotheses

## Common input/output boundary

**Input:** one unified diff per commit, commit identifier, `/data/tests.json` inventory (number, test id, file, recorded seconds, plus skipped tests), and allowed baseline-derived artifacts.  
**Output:** one JSON line per commit, exactly `{ "commit": string, "workers": [[test_number, ...], ...] }`, with each test number assigned at most once and at most eight nonempty workers.  
**Product boundary:** deterministic, offline, small image, fixed pinned sqlglot base. No LLM or remote API in the scored runtime.

The seven designs below are intentionally distinct. They are hypotheses, not tested outcomes.

## A — Conservative baseline selector

**Method:** patch file/hunk identification → file-level coverage/import/fixture reverse indexes → union of affected test IDs → fallback to a broad package or full suite when parsing/path resolution is uncertain.

- **Strength:** simple, explainable, inexpensive and useful as a robust comparator.
- **Weakness:** file-level relations can be broad; coverage absence is not proof of no impact; file-level import scope may approach the full suite.
- **Data structures:** path-to-test postings; file import adjacency/reverse adjacency; fixture-to-test postings; line-to-test postings if allowed.
- **Best role:** baseline and conservative fallback, not necessarily best score.

## B — Python AST structural selector

**Method:** parse pinned source into module/class/function definitions with source spans; parse diffs; map changed old/new spans to enclosing elements; derive import, reference and selected call relationships; propagate reverse impact to tests.

- **Strength:** finer change mapping than file-only analysis; source-level and deterministic.
- **Weakness:** Python dynamic dispatch, monkey patching, reflection, decorators, descriptors, callbacks, runtime imports, module `__getattr__`, and metaprogramming create unresolved edges.
- **Rule:** AST/call graph evidence may add tests; unresolved dynamic semantics must widen selection. Do not use absence of a static edge as proof that a test is safe to skip.
- **Best role:** low-cost structure extractor and graph input.

## C — NameRTS-inspired bipartite dependency graph

**Method:** nodes are code elements (module/class/function/shared variable) and names; definition edges `name → element`; usage edges `element → name`; add module visibility/import relations. Start from names visible/used by a test, propagate to definitions and their used names, and select if a modified element is reachable.

- **Strength:** addresses Python's difficulty with complete call graphs and can be more precise than file-level dependency.
- **Weakness:** name collisions produce dependency cascades; context pruning can become unsound if it removes a real dynamic relationship. NameRTS's accessed-name and critical-function invocation metadata are additional runtime-derived inputs; permission for analogous RWX artifacts remains unresolved.
- **Conservative adaptation:** use AST-extracted names and explicit imports; preserve ambiguous attribute possibilities; do not require observed invocation to exclude a candidate; newly added/renamed/ambiguous constructs widen.
- **Best role:** high-value static dependency layer inside a hybrid, not sole selector.

## D — Coverage + static graph hybrid

**Method:** build permitted per-test coverage mappings and combine them with AST/name/import/file/fixture relations. Selection is a union of positive evidence: direct covered changed source, statically reachable changed elements, imports, fixtures and conservative file fallbacks.

`S_D(c) = S_cov(c) ∪ S_ast/name(c) ∪ S_import(c) ∪ S_fixture(c) ∪ S_file_fallback(c)`.

- **Strength:** independent evidence channels can compensate for missing edges in one representation.
- **Weakness:** unions can over-select; coverage is dynamic evidence and only describes exercised baseline paths; added code has no baseline line coverage.
- **Rule:** do not intersect evidence channels to reduce selection. Coverage absence must not subtract a test selected by static or file/fixture evidence.
- **Best role:** core selective candidate.

## E — Uncertainty-aware conservative selector

**Method:** assign categorical impact states, not invented probabilities. Strong direct evidence, indirect evidence, ambiguous/dynamic evidence, and unknown/parse-failure evidence trigger progressively broader selections.

- **Tier 1:** direct changed-line/element coverage, explicit import/fixture relation.
- **Tier 2:** statically reachable symbol/name or transitive dependency.
- **Tier 3:** ambiguous attribute, dynamic import, callback, decorator registration, monkey patch, shared mutable state, inheritance change, reflection-like use, or unresolved symbol → widen to enclosing module/package and related tests.
- **Tier 4:** malformed/unsupported diff, unresolved path, parser error, broad configuration/entry-point change → full suite.

- **Strength:** aligns policy with the 300-second miss penalty.
- **Weakness:** full/package fallback may erase savings on common changes if trigger rules are too broad.
- **Best role:** mandatory safety controller around B/C/D/G.

## F — Score-aware worker scheduler

**Method:** accepts a fixed selected test set and assigns it to virtual scorer workers (it does not launch test runners), then for each feasible worker count `k=1..min(8, |S|)` computes deterministic assignments (LPT, plus alternative greedy order), estimates simulated cost `max(loads)+2k`, and chooses based on calibrated container CPU overhead and repeatability.

- **Strength:** independently improves score without changing selection or miss risk.
- **Weakness:** LPT's classical makespan objective omits worker fee and container CPU; must compare actual complete score.
- **Best role:** orthogonal module attached after selection.

## G — Incremental conservative hybrid (preferred Phase 2 candidate)

**Method:** build-time permitted baseline index: compact file/import/fixture maps, per-test coverage postings, AST code-element/name graph and source-span index. At runtime parse the patch, map changed spans to indexed elements, query reverse postings/reachability, combine evidence by union, invoke E's widening policy, then pass the fixed selected set to F.

- **Strength:** layered evidence; incremental patch processing; compact IDs/arrays; explicit fail-safe behavior; separate selection and scheduling.
- **Weakness:** highest integration complexity; build artifact size and baseline analysis time require measurement; dynamic Python cases remain uncertain; NameRTS-style runtime metadata may be prohibited/unconfirmed.
- **Best role:** leading integrated hypothesis, progressively activated only after each layer beats its ablation under the official scorer.

## Architectural discipline

Do not implement all layers simultaneously. Establish A first, then add each layer under ablation. G is the destination hypothesis; Phase 2 results determine the retained subset.
