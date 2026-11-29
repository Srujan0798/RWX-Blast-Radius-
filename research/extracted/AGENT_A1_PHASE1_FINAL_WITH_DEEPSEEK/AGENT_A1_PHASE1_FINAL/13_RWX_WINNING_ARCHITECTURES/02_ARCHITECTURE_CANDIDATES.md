# 02 — Architecture Candidates and Design Space

## Taxonomy

The seven requested architecture families are meaningfully different in where they derive candidate relevance and how they treat uncertainty:

- **A:** coarse, permitted baseline maps and changed-file scope.
- **B:** parse the patch to Python AST elements and use static symbol relationships.
- **C:** use a NameRTS-style bipartite name/code-element graph.
- **D1:** safety-oriented union of independent positive evidence sources.
- **D2:** selective corroboration/pruning variant; experimental and riskier.
- **E:** categorical uncertainty controller that governs how broadly to select.
- **F:** worker scheduling optimizer applied after the test set is chosen.
- **G:** staged incremental combination of maps, AST/name information, fallback and scheduler.

F is orthogonal, not a standalone affected-test detector. It must be evaluated with a fixed selected test set so it does not confound selection safety.

## Candidate comparison at a glance

| Architecture | Evidence source | Selection logic | Safety stance | Primary limitation |
|---|---|---|---|---|
| A | Changed paths + permitted file coverage/import/fixture maps | Union reverse postings | Conservative coarse | Low selectivity |
| B | AST, symbols, imports, lexical scope | Resolve changed spans; reverse symbol references | Expand on unresolved constructs | Incomplete dynamic semantics |
| C | Code-element/name graph, optionally test-accessed names | Reverse reachability from changed elements | Conservative name propagation; pruning only if validated | Runtime metadata and dynamic behavior |
| D1 | A + B/C positive evidence | Union candidate test sets; broaden on risk | Safety-first | Union can approach full suite |
| D2 | Independent map corroboration | Prefer tests with multiple strong signals | Selectivity-first, not formally safe | Intersection/pruning can miss |
| E | Evidence classes and change-kind flags | Monotone categorical widening | Explicit fallback | Conservative fallback may be expensive |
| F | Test durations and selected set | LPT and k-sweep | Preserves selected union | Does not find missing tests |
| G | Compact precomputed maps + incremental diff mapping + E + F | Staged candidate generation and fallback | Safety-first hybrid | Implementation and compliance complexity |

## Architecture design rule

No architecture may claim formal safety merely because it has a graph or high recall in a paper. A proof of safety requires the assumptions and dependency model to cover the evaluated program semantics. In dynamic Python, reflection, dynamic imports, monkey-patching, registration decorators, metaclasses, global/shared state, import-time effects and callbacks can invalidate simplistic static relations.

## Two hybrid variants

### D1 — Safety union hybrid
Take the union of candidates discovered by each enabled source. If coverage identifies a test, static graph analysis cannot remove it. If import or fixture analysis finds additional consumers, they are included. Any unsupported or ambiguous change invokes a broader scope. This maximizes complementary recall but may over-select.

### D2 — Selective corroboration hybrid
Use fine-grained AST/name/coverage evidence to identify strong candidates, then experiment with context-aware pruning of broad relations. It must preserve direct changed-file and authoritative map hits. Any pruning is isolated behind flags and evaluated against held-out commits. It is not accepted as safe until zero misses on representative, held-out validation and review of the actual assumptions.

## Integration candidate

G-Lite is not “all graph types plus all tools.” It is a staged selection policy:

- Baseline A first.
- Add selected B extraction for safe changed-span mapping.
- Add C-like name relations only if measured useful and permitted.
- Add D1 union.
- Govern with E.
- Schedule with F.
- Optimize CPU only after end-to-end measurements.

## Required rejection principle

If a sophisticated layer does not improve the official score on a held-out sample, improve robustness in a documented edge case, or materially clarify the safety envelope, remove or disable it.
