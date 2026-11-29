# 10 — DEVELOPMENT-TIME vs PRODUCT-TIME

The mandatory separation. **Nothing in the left column ships.** The right
column is the whole submission.

| Capability | Development-time | Product-time | Note |
|---|---|---|---|
| **High-tier LLM reasoning** | ✅ the council, the mechanism designs, the adversarial review, the final pick | ❌ **none** | the container has no model, no weights, no API client |
| **Multi-agent council** | ✅ three independent seats ran (A2/A3/A4) | ❌ none | |
| **Research papers** | ✅ they supplied the *decision rule* | ⚠️ the **rule's implementation** (the threshold `P(fail) > τ/300 000`) | an algorithm, not a paper |
| **Skills / plugins** | ✅ 12 recommended for the dev loop | ❌ none | |
| **MCP / plugins** | ✅ if any | ❌ **no runtime network dependency** | the container has no network at all |
| **Harness** | ✅ the ~250-line orchestrator, the golden gate, the five state files | ⚠️ **only the deterministic parts**: the partition optimiser, the selection policy | |
| **Graphs** | ✅ the task DAG, the delegation graph, the memory graph | ✅ **the selection/dependency graphs**: coverage, def-use/statement-start, fixture, dialect | the product *is* the graph cut |
| **Memory** | ✅ `GOVERNANCE.md`, the ledgers, the dossier | ⚠️ **only the necessary precomputed information**: the four maps | |
| **Orchestration** | ✅ managing agents and tasks | ✅ **deterministic execution control**: the per-commit optimal worker partition | |
| **The map *build*** | ✅ a 40-minute pytest run on the pinned tree | ❌ **not in the build** — the map is committed | the organiser's build limit is 10 minutes; a build-time map is a coin flip |
| **The pinned sqlglot source** | ✅ a checkout with the test suite | ✅ **the source only** (3.5 MB), read-only, for AST work at run time | the test suite is NOT shipped |
| **The mutation generator / oracle runner** | ✅ | ❌ none | they exist to *measure* us, not to run |
| **The leaderboard snapshotter** | ✅ | ❌ none | |
| **The research briefs (5)** | ✅ | ❌ none | |
| **Any network call** | ✅ (research) | ❌ **forbidden** | |

## 10.1 The compliance test we apply to every proposed product-time component

> **1.** Can every fact in it be reproduced from the pinned commit alone? **No ⇒ prohibited.**
> **2.** Is any key derived from a patch, a patch id, or an edit-category? **Yes ⇒ prohibited** (with the open question of runtime *derivations*, which is what the P12-a email asks the organisers about).
> **3.** Does any value assert an *outcome* ("this breaks") rather than a *dependency* ("this exercises / reads")? **Yes ⇒ prohibited.**
> **4.** Otherwise ⇒ a permitted map, provided its generation command, its pinned inputs and its SHA-256 are in the repository.

*(This is seat A3's four-question procedure; it is now our standing rule.)*

## 10.2 The product, exactly

```
product/
├── Dockerfile          # python:3.13-slim by digest; copies app/; runs the selector
└── app/
    ├── selector.py     # the product — ~300 lines, STANDARD LIBRARY ONLY
    ├── patchparse.py   # unified-diff parser
    ├── applydiff.py    # applies a patch to the pinned source
    ├── map.json.gz     # 1.13 MB — coverage + import-time + reader→tests
    ├── symbols.json.gz # 0.73 MB — scopes, def→use, statement-start
    ├── fixture_map.json# exact fixture → pytest function
    ├── dialect_map.json# dialect → candidate tests
    ├── model.json      # 0.10 MB — the repo model (precomputed, not scanned)
    └── src/sqlglot/    # 3.5 MB — the pinned source, read-only
```

**Total ≈ 5.4 MB of a 20 MB cap.** No network, no writes, one process,
~1.8 s of CPU (scored), ~2.6 s of wall clock for 30 commits.

## 10.3 The one item still in dispute

**Our semantic-equivalence rules (Mechanism A and its generalisation) are
keyed on the *shape* of an edit.** Under a strict letter-reading of *"no
table from a kind of edit to the tests it breaks"*, that could be read as the
prohibited shape. Two pieces of evidence say it is not: (i) a top-3 team's
public README states the same compliance position for the same kind of
rule; (ii) our rules are **runtime derivations**, not precomputed tables —
they compute a property of the *patched file*. **But it is a human judgement,
so the P12-a email goes out in hour one**, and the fallback (over-select
instead of under-select) costs ≈43 s scaled.
