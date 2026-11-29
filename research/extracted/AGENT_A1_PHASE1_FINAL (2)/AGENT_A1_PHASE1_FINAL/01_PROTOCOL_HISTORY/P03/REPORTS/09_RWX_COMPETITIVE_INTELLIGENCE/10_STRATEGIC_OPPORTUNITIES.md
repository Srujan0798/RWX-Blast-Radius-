# P03 — Strategic Opportunity Register (RWX)

Ranked by likely competitive impact and feasibility for later validation. None is a proven winning algorithm yet.

| Priority | Opportunity | Principle / score link | Evidence | Complexity | Phase 2 validation |
|---:|---|---|---|---|---|
| 1 | Build-time baseline coverage map | Officially permitted coverage map from pinned sqlglot; helps relate changed code to tests without runtime test execution | Verified allowed by official rules | Medium | Generate reproducibly at build time; evaluate sample recall and map size/time |
| 2 | Import and fixture relationship maps | Officially permitted import/fixture maps capture static relationships | Verified allowed by official rules | Low–medium | Compare changed module closure with known test files and fixture dependencies |
| 3 | Conservative impact closure | Avoid omission of any failing test; a miss adds 300 s per commit | Verified score economics | Medium | Measure recall/false negatives first, then quantify extra test cost |
| 4 | Runtime-aware worker partitioning | Minimize max worker load + 2 s per nonempty worker | Verified formula | Medium | Test 1–8 workers and exact integer-ms balancing on sample outputs |
| 5 | Low-CPU patch understanding | CPU time of all processes is added to total | Verified formula | Medium | Profile parse/AST/graph algorithms independently under scoring-like limits |
| 6 | Safe no-test decision | Empty selection has zero worker cost but any missed failing test incurs 300 s | Verified formula and task description | High risk | Build a strict proof condition; default to not-empty if confidence insufficient; evaluate all 30 sample cases |
| 7 | Hybrid static analysis with bounded dynamic evidence | Baseline maps support static impact; dynamic test execution may be allowed at build but runtime execution consumes CPU | Rules-derived hypothesis | Medium–high | Keep dynamic maps build-time; compare coverage value against build budget and runtime CPU |
| 8 | Deterministic artifact provenance | Public reproducible image, permitted dependencies and public repository required | Verified rules | Low | Rebuild from clean clone with no access to team-controlled hosts |
| 9 | Agent-generated adversarial test/change taxonomy | Research agents can enumerate code-change categories and review blind spots at development time | Development strategy; no score claim | Medium | Convert to coverage of sample change categories and synthetic structural perturbations, not patch-to-answer tables |

## Explicit prohibition

Do not precompute or store any table mapping a patch or kind of edit to the tests it breaks. Do not use the 30 sample commit answers as a patch lookup system for arbitrary submissions. Use sample answers for local evaluation and debugging only, as the official starter intends. The official rules permit maps derived from the pinned baseline (coverage, imports, fixtures); retain provenance for every static artifact.

## Non-differentiator warning

Multi-model councils, premium models, subagents, skill catalogs and remote compute can accelerate development but are not direct product advantages under the offline, CPU-bounded runtime. Their value must be demonstrated by better algorithms and shorter implementation/evaluation cycles.
