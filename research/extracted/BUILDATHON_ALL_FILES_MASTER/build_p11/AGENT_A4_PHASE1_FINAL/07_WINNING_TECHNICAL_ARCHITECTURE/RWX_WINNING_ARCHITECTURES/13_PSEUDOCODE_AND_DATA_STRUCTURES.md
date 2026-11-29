# 13 — PSEUDOCODE AND DATA STRUCTURES

P07 FILE 13 | AGENT A1 | 2026-11-21 | Protocol refined §17 C–E (algorithm pipeline, pseudocode, data
structures) for the recommended configuration (INTEGRAL with BULWARK-core defaults). All structures
stdlib-only; determinism is structural. This is design specification, not implementation.

---

## 1. Runtime data structures (loaded once per batch)

```python
# durations: list[int]  # ms, index == test number (from tests.json; skipped have no number)
# A1 cov_of: list[frozenset[int]]   # per source-file id -> set of test numbers (or dict file->bitmask int)
# A2 fn_ranges: {file_id: [(start, end, symbol_id)]};  fn_tests: {symbol_id: bitset}
# A3 imports: {module_id: [module_id]};  importers_tests: {module_id: bitset}   # transitive test-file union
# A4 fixtures: {fixture_id: bitset}
# A5 name graph: elem_def_names: [ [name_id, ...] ] ; elem_use_names: [ [name_id, ...] ]
#    name_users: {name_id: bitset(elem_ids)};  AN: [bitset(name_id) per test];  visible: [bitset(name_id) per test]
# A6 file_hash: {file_id: uint64};  elem_csum: [uint64 per element];  top_symbols: {file_id: [(kind, qualname, arity)]}
# A7 triggers: {elem_id_or_file_id: tier}   # tier in {MODULE, DIR, SUITE}
# A8 gate: theta0: float  # None if gate disabled
```

Set representation: Python `int` bitsets over test numbers (1,620 bits = 203 bytes); union `a|b`,
dedupe implicit; iteration via `while m: b = m & -m; i = b.bit_length()-1; ...` or stored lists for
emit. Graphs stored as parallel int arrays (packed varint) — no object graph at runtime.

## 2. Selection pipeline pseudocode (BULWARK core; LANCE switches noted)

```python
def select(commit_patch):
    files = parse_patch(commit_patch)                       # [(path, hunks)] ; unparseable -> None
    if files is None: return FULL_SUITE                     # R-rule
    classes = classify(files)                               # source/test/fixture/config/docs
    if classes.has_any(CONFIG): return FULL_SUITE           # setup.py, pyproject, requirements...
    if classes.only_docs():                                 # non-source, non-importable
        return EMPTY_IF_NO_IMPORTERS(files)                 # analysis-derived, not kind-derived

    S = bitset()
    # L1: coverage-hash union
    changed_src = [f for f in files if classes[f] == SOURCE and f.endswith('.py')]
    for f in changed_src:
        if file_hash[f.id] != patch_hash(f): S |= cov_of[f.id]          # includes test-file self-inclusion
    # L1b: function refinement inside L1-selected files ONLY (advisory in BULWARK core)
    S_fn = union(fn_tests[sid] for f in changed_src for sid in hit_symbols(f, files.hunks(f)))
    S |= S_fn        # BULWARK: union (refinement only ADDS evidence-backed tests when hunks miss ranges)
                     # LANCE: S = (S_fn if S_fn else S) -- gated behind corpus evidence
    # structural delta + import-safety rule
    structural = any(top_symbols_delta(f) for f in changed_src) or any(not parses(f) for f in changed_src)
    if structural:
        for m in modules_of(changed_src): S |= importers_tests[m]       # whole importing test files
    # L2: name-graph reachability (skip when no changed elements, e.g. comment-only .py edits)
    elems = changed_elements(files)                                     # via elem_csum + AST recompile compare
    if elems:
        names = reverse_closure(elems)                                  # reverse Def/Use BFS, scoped
        for t, an in AN_items(): S |= (an & name_test_mask(names))      # AN[t] ∩ reachable names
    # L2b: import backstop for orphans
    for m in modules_of(changed_src):
        if not (S & cov_of_module_tests[m]): S |= importers_tests[m]    # no evidence -> importers
    # L1f: fixture closure
    S |= union(fixtures[x] for x in changed_fixture_ids(files))
    # L3: triggers
    S |= expand_triggers(changed_src, elems)                            # MODULE/DIR/SUITE tiers
    # structural-risk catch-alls
    if classes.has_any(CONFTEST_OR_TESTDIRS) and fixture_rules_risky(files): S |= FULL_SUITE_mask
    return S

def empty_gate_decision(S, stats):
    if S: return S
    if gate_enabled and stats.p_hat_miss < theta0: return EMPTY          # calibrated (E-08)
    return DEFENSIVE_FLOOR        # minimal plan: importers of any touched module, else FULL_SUITE
```

## 3. Scheduler pseudocode (PIVOT, exact W evaluation)

```python
def schedule(S, durations):                        # durations: ms ints
    if not S: return []
    items = sorted(S, key=lambda n: (-durations[n], n))          # LPT order, deterministic tie
    best = None
    for W in range(1, 9):
        loads = [0]*W; assign = [[] for _ in range(W)]
        for n in items:
            w = min(range(W), key=lambda i: (loads[i], i))       # least load, lowest index
            assign[w].append(n); loads[w] += durations[n]
        cost = max(loads) + 2000*W
        if best is None or cost < best.cost or (cost == best.cost and W < best.W): best = Result(W, cost, assign)
    # optional upgrade: best-of-3 heuristics + <=2 swap-improvement passes, same determinism rules
    return best.assign
```

Determinism: no wall-clock, no randomness, no dict-order dependence (sorted everywhere); identical
outputs across the 3 scoring runs.

## 4. Emitter contract (validity-gate compliance)

```python
def emit(commits):
    out = []
    for c in commits:                                  # every commit gets exactly one line
        try:  workers = schedule(empty_gate_decision(select(c.patch)))
        except Exception: workers = schedule(FULL_SUITE_mask)       # fail-safe: valid beats optimal
        out.append(json.dumps({"commit": c.id, "workers": workers}, separators=(",",":")))
    sys.stdout.write("\n".join(out) + "\n")            # UTF-8, <=2 MB, no BOM, ints only (no 3.5/true)
```

Worker lists contain numbers 0..N-1 only, never skipped-test references (they have no numbers), never
duplicated (bitset construction guarantees it), ≤8 non-empty workers (PIVOT W ∈ 1..8).

## 5. Complexity and memory summary

| Step | Time | Memory |
| --- | --- | --- |
| Load artifacts (once) | < 0.5 s target | ≤ ~11 MB disk; ≤ 200 MB RSS est. |
| parse_patch | O(patch bytes) | small |
| checksum diff / AST re-parse | O(changed bytes) | small |
| L1/L1b/L1f/L2b lookups | O(hits) | bitsets |
| L2 reverse BFS | O(reachable edges) | visited sets |
| PIVOT | O(8·n log n) | O(n) |
| Overall (60-commit batch, est.) | CPU ≤ 10 s target / 20 s hard cap | within 4 GB trivially |

Correctness assumptions (each with its failure mode and Phase 2 check): coverage relation behaviorally
complete on baseline (E-14/E-17); checksums identify all semantic element changes (E-12 vs known diffs);
AN[t] capture complete (E-11); import-safety rule sound (E-17 structural corpus); durations exact
(VERIFIED — official); gate calibrated (E-08) or disabled.
