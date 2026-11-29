# 09 — SELECTION AND IMPACT ALGORITHM (CONSOLIDATED)

P08 FILE 09 | AGENT A1 | 2026-11-21 | Protocol §3 M5/M6/M7 + §6: the single selection algorithm the
system implements, consolidating P07's resolved designs. Pseudocode is normative for AG-6; policy
constants are injected (AD-09/AD-10). Deterministic and auditable (protocol requirement).

## 1. Final selection algorithm (PRIMARY = INTEGRAL, BULWARK core)

```
def select_and_plan(env, intel, graphs, calib, policy):
    S      = 0               # candidate bitset
    audit  = {}              # provenance

    # -- Stage 0: unconditional structural rules (M7 R-rules, ordered) --
    if intel.config_changed or not intel.parse_ok:
        return FinalPlan(SUITE, reason="config_or_unparseable")
    if intel.docs_only and not importers_exist(intel):
        return FinalPlan(candidate_empty(intel, calib))          # analysis-derived; gate still applies

    # -- Stage 1: L1 coverage-hash union (behavioral baseline; authoritative) --
    for f in intel.changed_source_files:
        if content_hash_changed(f):                              # A6
            S |= graphs.coverage_hits([f.id]);        audit |= tag(L1)
        S |= self_test_file_hits(f)                  # changed test file -> itself
    # -- Stage 2: L1b function refinement INSIDE L1-selected files only (advisory precision) --
    for f in intel.changed_source_files:
        S |= graphs.symbol_hits(f, hunks)            # adds evidence-backed tests; never shrinks
    # -- Stage 3: L2 name-graph reachability (skip when no changed elements: e.g. pure '#'-comment edits) --
    if intel.changed_element_ids:
        names  = graphs.reachable_names(intel.changed_element_ids)     # reverse Def/Use BFS, Visible-scoped
        S     |= graphs.tests_for_names(names)                          # AN[t] ∩ reachable
    # -- Stage 4: L2b import backstop + import-failure insurance (AD-11) --
    for m in modules_of(intel.changed_source_files):
        if intel.structural_change or not intel.import_safe:
            S |= graphs.importers([m], whole_file=True)                 # whole importing test files
        elif no_evidence_for_module(m, S):
            S |= graphs.importers([m], whole_file=True)                 # orphan rule
    # -- Stage 5: L1f fixtures --
    S |= graphs.fixture_hits(intel.changed_fixture_ids)
    # -- Stage 6: L3 triggers --
    for target, tier in graphs.trigger_targets(intel):
        S |= expand(target, tier)                    # MODULE / DIR / SUITE
    # -- Stage 7: dedupe + validate (M6) --
    S = normalize(S, env)                            # bitset union already deduped; assert ids valid
    # -- Stage 8: empty-plan gate (M7; AD-09) --
    return finalize(S, intel, calib, policy)         # EMPTY iff S==0 and gate passes; else DEFENSIVE_FLOOR/SUITE
```

**LANCE variant (AD-10, OFF by default)**: replace Stage 1–4 union with the gated rule — include t iff
(direct coverage of changed function) OR (≥2 signals from DIFFERENT evidence families) — then orphan
rule, Stage 5–8 unchanged. Corpus-gated: OFF until E-14 AND E-17 are perfect.

**Backup variant (SENTINEL+PIVOT)**: Stages 1, 4(whole-file), 5, 6, 8 only — no L1b, no L2, no
checksums; hash compare via committed file hashes (subset of A6).

## 2. Direct vs transitive impact (protocol §3 M5 required distinction)

- **Direct**: test covered a changed function (function-range ∩ hunk); test file IS changed; test
  file top-level-imports a changed module. → tier T1.
- **Transitive**: name-graph reachability within Visible[t]; module-granularity coverage hits;
  fixture closure; import-closure beyond direct. → tier T2.
- **Weak**: cross-module name collisions; string-literal-only edges; trigger sites; negative-evidence
  elements touched by the patch. → tier T3.
- **None**: T4 — excluded, subject only to the empty-plan gate.
Tiers are computed memberships (masks precomputed at build from the same layers), not estimates
(D-041). All tiers T1–T3 are INCLUDED (insurance economics: T3 tests are ms-scale vs 300 s miss).

## 3. Safety envelope (what makes omission defensible)

1. Union (never intersection) across behavioral + structural + topological + dynamic evidence.
2. Import-failure insurance: unsound-refinement cases (structural/import-risk) select whole files.
3. Never-prune rules: shared-variable name paths; external-callback sites (NameRTS failure classes).
4. R-rules catch-alls: config/unparseable → SUITE; docs → analysis-derived empty candidate (gate still
   applies); unknown file classes → conservative.
5. Fail-safe: any internal exception → SUITE plan (AD-12) — an analysis failure degrades to cost, not
   to invalidity.
Empirical framing (unchanged from P07): this is layered over-approximation with a corpus backstop —
empirical risk reduction, NOT a formal guarantee (07_/09_ §6 distinction maintained).

## 4. What each P07 §6 algorithm family contributes (protocol §6 A–J mapping)

A conservative file-level → Stage 1/4 whole-file paths · B import-based → Stage 4 · C AST changed-symbol
→ M3/A6 · D NameRTS name dependencies → Stage 3 · E baseline coverage → Stage 1 · F fixture analysis →
Stage 5 · G graph reachability → Stage 3/4 · H context-aware pruning → Visible scoping (retained in
weakened form; runtime-context pruning REJECTED — needs runtime evidence) · I risk-based fallback →
Stage 0/6/8 + M7 · J score-aware scheduling → M8 (11_). Nothing from the P07 portfolio was dropped
without a recorded disposition (18_ §4).
