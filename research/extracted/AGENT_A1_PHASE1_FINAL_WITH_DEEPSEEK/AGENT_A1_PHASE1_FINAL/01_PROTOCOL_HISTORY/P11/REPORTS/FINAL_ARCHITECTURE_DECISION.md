# Final technical architecture decision — A1

**Verdict: SIMPLIFY PRIMARY.** Initial candidate = permitted baseline metadata + strict patch/input handling + conservative selection/fallback + virtual scheduling. Optional AST/symbol/NameRTS enrichment is disabled pending permission and measured ablation. The table specifies an implementation-ready design, not a tested implementation.

## Component contract

| ID / component | Responsibility; inputs → outputs | Dependencies / algorithm / data structure | Complexity (expected) | Weakness / acceptance |
|---|---|---|---|---|
| A. Build-time metadata | Generate allowed baseline evidence from pinned tree/tests → versioned coverage, import, fixture maps | Official build context; deterministic extraction; canonical paths, integer test IDs, compact adjacency lists | O(source + tests + coverage records) | Metadata stale or nondeterministic; accept only if base SHA, schema, hashes and regeneration match |
| B. Patch parser | Parse every independent unified diff → changed paths/hunks/status and parse confidence | Input reader; state-machine diff parser; records preserve old/new paths, add/delete/rename and binary/unsupported flags | O(patch bytes) | Unsupported syntax; never silently skip—widen selection and log reason |
| C. Python static analysis | Optional syntax/semantic checks of changed files → syntax/import/name uncertainty | AST parser, Python-version matching, bounded visitors | O(changed source bytes) | Dynamic semantics cannot be complete; gated, cannot be a negative exclusion oracle |
| D. AST and symbol extraction | Optional function/class/definition/use index → symbol relations | C + exact permitted Python version; stable symbol IDs | O(source AST nodes + references) | Permission unclear and aliases/dynamic binding unresolved; disabled until clearance + ablation |
| E. Import relationships | Build/use reverse import map → impacted importer candidates | A; normalized module/path names; alias/re-export metadata only where reliable | O(V+E) build; query O(reachable subgraph) | Dynamic/conditional imports; ambiguity widens |
| F. Baseline coverage | Map test ID to observed files/lines (only as official data supports) → positive execution evidence | A; sparse integer postings or sorted lists | O(records) build; intersection proportional to postings | Noncoverage does not imply irrelevance; test must prove it never prunes by absence |
| G. Dependency/index construction | Keep file/import/fixture/coverage/symbol/name relations separate → provenance-bearing indexes | A, E, F; per-edge kind/source/base hash, sorted compact adjacency | O(V+E) storage/build | Merging unrelated semantics causes spurious edges; acceptance includes graph fixture tests |
| H. Impact propagation | Query tests connected to changed paths/evidence → conservative candidate set | B + G; union of positive evidence, cycle-safe BFS on permitted relations | O(V_r+E_r) per query; bounded by reached subgraph | Expansion may be broad; never prune unresolved path to improve score |
| I. Test selection | Convert change evidence into selected test IDs → deterministic set | B, H and test inventory; set union plus policy tiers | O(candidate IDs log n) or O(n) bitmap | Sample failures do not give semantic affected set; acceptance: no sample failing IDs omitted |
| J. Uncertainty / safety fallback | Detect unsupported/ambiguous input and widen → full tests or broader package candidate | B–I; explicit confidence/reason flags and monotonic widening | O(1) flag plus O(n) to materialize fallback | Full fallback costs time; it is preferable to unverified narrow output when metadata valid |
| K. Worker-count selection | Choose k among 1..min(8,n) → count | Test durations; integer-ms; evaluate objective per k | O(8n log n) if sorting each k; lower with shared order | Scheduler CPU enters official score; must compare complete total |
| L. Test-to-worker scheduling | Assign selected tests → list of worker ID lists | K; deterministic LPT, stable sort duration desc/test ID asc, assign next to least load | O(n log n + 8n) | LPT not globally optimal for all makespans or RWX total; compare alternative schedulers |
| M. Output validation | Validate commit coverage and worker/test uniqueness → exact JSONL | Input inventory + schedule; typed schema validator independent of serializer | O(output IDs) | Invalid output can void run; validate entire batch before stdout |
| N. Runtime / CPU optimization | Keep selector within CPU, wall, memory → profile report and simplified hot path | all runtime components; compact IDs, minimal allocations, no subprocess/network | O(runtime workload) | Wall time differs from charged CPU; measure user+system CPU in container |
| O. Packaging / compliance | Create public reproducible MIT project → compliant image/repo | Build scripts, SBOM, Dockerfile, source hashes, license inventory | O(repo bytes + build steps) | Dependency/license/permission risks; clean-room build and rule checklist mandatory |

## Primary pipeline

`pinned source + official test data → A metadata → B patch parse → E/F permitted evidence → G separate indexes → H conservative impact → I candidate selection → J uncertainty widening → K/L virtual workers → M output validation → N measured runtime → O compliant image`.

C and D are disabled unless their use is explicitly permissible and one-feature-at-a-time ablation improves the full official total. NameRTS-style analysis remains a separate experiment, shadow-only by default.

## Data contracts

- `BaseFingerprint`: pinned commit SHA, source manifest hash, test manifest hash, extractor version.
- `PatchRecord`: commit ID, old/new path, change status, hunk ranges, parse status and unsupported reason.
- `EvidenceEdge`: source node, target node, relation kind, evidence source, confidence class, base fingerprint.
- `TestRecord`: numeric test ID, canonical path, rounded duration ms, optional permitted coverage/fixture references.
- `SelectionResult`: commit ID, sorted unique test IDs, fallback mode, reason codes, evidence references.
- `WorkerPlan`: selected IDs grouped by worker, per-worker integer-ms load, selected k and objective.

## Safety invariants

1. A failed/partial patch parse cannot silently produce a narrower set.
2. Missing coverage is never treated as evidence of non-dependence.
3. Unresolved paths/names and unsupported change kinds widen the set.
4. A valid inventory permits all-numbered-tests fallback; a corrupt inventory is a separate input-integrity failure, not a guessed partial result.
5. Sample failing IDs are test-oracle labels only; never serialized into product metadata or code.
6. Stable IDs, tie breaks and serialized order make output deterministic.
7. Worker assignments are virtual lists; no worker test processes are launched by the selector.
8. The objective includes selector user+system CPU, not only simulated makespan.
