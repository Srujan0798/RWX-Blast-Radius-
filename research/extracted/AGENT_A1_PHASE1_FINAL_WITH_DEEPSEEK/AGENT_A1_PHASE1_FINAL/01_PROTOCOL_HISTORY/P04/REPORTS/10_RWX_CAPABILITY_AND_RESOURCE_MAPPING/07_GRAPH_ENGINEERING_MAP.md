# Graph Engineering Map for RWX

## 1. Proposed graph families

| Graph | Nodes | Directed edges | Source/provenance | Proposed use | Main risk |
|---|---|---|---|---|---|
| Module/import graph | Python modules/files | `imports` / `imports_from` | Pinned base source | Propagate possible module impact | Dynamic imports, relative/package semantics |
| Symbol graph | Functions, classes, module-level symbols | `defines`, statically resolved `calls`, inheritance | Pinned base AST | Narrow diff impact below file granularity | Reflection, decorators, dynamic dispatch, aliases |
| Test coverage graph | Test IDs, source files/lines/symbols | `covers` | Allowed baseline coverage run | Select tests that executed changed regions or related code | Coverage only describes observed execution, not all semantic dependency |
| Fixture graph | Test IDs, fixture definitions, fixture dependencies | `uses_fixture`, `depends_on_fixture` | Baseline test metadata / pytest collection | Include tests whose shared fixtures or setup paths may be affected | Dynamic fixture selection/plugins |
| Change-impact query | Diff hunk/file/symbol references (runtime ephemeral) | `changes`, `touches`, `reaches` | Current input patch parsed at runtime | Query static base graph for impacted tests | Incorrect diff→symbol resolution creates false negatives |
| Test scheduling graph | Selected test nodes | weighted assignment/precedence only if needed | `tests.json` durations and selector result | Distribute selected tests among workers | Overengineering a simple partitioning problem |
| Agent task DAG | Engineering tasks | `depends_on` | Development task tracker | Parallel implementation and merge ordering | Not part of submitted product |

## 2. Representation

Start with a compact indexed representation rather than a graph database:
- Stable integer IDs for module, file, symbol, test and fixture nodes.
- `path → file_id`, `(module, qualified_name) → symbol_id`, `test_number → test_id` maps.
- Forward/reverse adjacency arrays; sparse edge lists.
- Test coverage stored as test ID ↔ source-location/symbol IDs.
- Serialize baseline indices as compact JSON/binary files within repository limits.

Do not add a graph DB, vector database or network service unless data volume/queries prove it necessary. A Python dictionary/list adjacency representation may be enough; benchmark memory, startup and query cost in Phase 2.

## 3. Baseline graph construction

Candidate allowed build-time process (validate exact current rules after starter opened):
1. Checkout the pinned sqlglot commit.
2. Parse Python sources and build import/definition relationships.
3. Collect test metadata.
4. Run permitted baseline tests/coverage collection to build per-test coverage map.
5. Extract fixture use/dependency data where inspectable.
6. Store map provenance: pinned commit, exact command, tool versions, input hashes, output schema.

The official RWX page explicitly allows baseline-derived coverage, import and fixture maps and running base tests at build time. It forbids answers precomputed by patch or edit class. The current official track page and P02 spec are authority.

## 4. Runtime query

For each independent patch:
- Parse file path and changed line spans.
- Map changed locations to base symbols when available; added/removed/renamed structures need conservative handling.
- Traverse direct import/call/fixture relationships according to a tested rule.
- Find tests whose baseline coverage overlaps affected locations, plus structural fallback tests for uncertain cases.
- Deduplicate and emit test IDs.

This is a candidate design only. It is not yet proven complete or fully compliant for each generated map. No patch-to-failing-test mapping may be stored or queried.

## 5. Confidence and fallback

Every edge type needs provenance and confidence class:
- Certain syntactic fact (e.g. direct import statement).
- Baseline-observed fact (e.g. test covered line during collection run).
- Static inference (e.g. resolvable direct call).
- Unknown (dynamic dispatch, reflection, generated imports).

When resolution is ambiguous, expand candidate selection or fall back to a broader safe set. Do not convert “no edge found” into “no impact” unless the method proves that absence is meaningful.

## 6. What not to build

- Do not use an LLM at runtime to reason on each patch.
- Do not cache sample `answers.json` or map patch hashes/kinds to failed tests.
- Do not create an elaborate general knowledge graph platform.
- Do not persist a dynamic patch result as a reusable answer.
- Do not assume graph traversal will increase score until scorer metrics demonstrate it.
