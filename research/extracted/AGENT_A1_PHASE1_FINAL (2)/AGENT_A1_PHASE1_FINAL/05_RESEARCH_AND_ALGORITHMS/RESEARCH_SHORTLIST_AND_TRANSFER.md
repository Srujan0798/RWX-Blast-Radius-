# Research shortlist and transfer map

The detailed bibliography, source analyses, transfer matrix and limitations remain in this directory and in the original P09 tree. This shortlist is for Phase 2 prioritization, not a claim that papers have been reproduced. Paper results are research-supported in their original settings; RWX transfer is a hypothesis until measured.

| Topic / source family | Core idea | RWX transfer hypothesis | Limitation / required test |
|---|---|---|---|
| Rothermel & Harrold, regression test selection using program dependencies (classic RTS literature) | Use changed program entities and dependency relations to select tests | Conservative dependency-based impact expansion | Language/build assumptions differ; compare safety on pinned Python/sqlglot samples |
| Ekstazi (selective regression testing) | Record dependencies observed during previous test runs and re-run tests whose observed dependencies intersect changes | Baseline dynamic dependency evidence could refine candidate selection if permitted | RWX has explicit coverage/import/fixture allowance; exact dynamic artifact permission unclear; instrumentation and runtime overhead must be assessed |
| NameRTS | Use names/accessed-name relationships to reason about impacted tests | Name-based relationship may catch dependencies missed by file-level maps | Reported safety in paper is not RWX guarantee; Python dynamic dispatch and permission concerns; test shadow-only |
| PyCG | Static Python call-graph construction using assignment/import analysis | May produce optional cross-module call evidence | Static approximation, dynamic Python limits, exact version and license; assess false edges and parse coverage |
| DynaPyt | Dynamic analysis framework for Python execution | Could aid local research instrumentation | Does not imply permission to ship runtime probes; extra CPU and instrumentation perturbation; use only as an offline experiment if lawful |
| Coverage-based regression selection | Map tests to executed files/lines | Direct positive evidence that tests executed changed regions | Noncoverage is not irrelevance; branch/path semantics incomplete; use positive evidence only |
| Static program analysis / slicing | Trace dependencies from changed nodes to consumers | Candidate expansion around changed definitions | Soundness depends on language model; slice may over/under-approximate; synthetic dynamic cases required |
| Import dependency graphs | Reverse import reachability | Include tests likely affected by changed module imports | Dynamic imports, re-exports, import-time side effects and plugin paths remain |
| Fixture/test dependency analysis | Map fixtures and setup to consuming tests | Include tests using shared or indirect fixtures | pytest plugin/autouse/parametrization behavior can be hidden; inspect starter framework |
| LPT scheduling | Assign longest tests first to least-loaded worker | Efficient deterministic makespan heuristic | It does not optimize total objective with worker overhead and selector CPU; compare alternatives and exact small cases |
| Risk-aware selection | Expand candidate set as dependency uncertainty grows | Formalize safe fallback thresholds | Penalty likelihood is unknown; do not invent probabilities or use arbitrary risk scores without validation |

## Key mathematical transfer

For each commit, use rounded integer-ms durations and minimize the simulated component `max_worker_load_ms/1000 + 2*k`, then add measured runtime user+system CPU across the container. Missing any failing test adds 300 seconds once per commit. The practical optimization is not simply “fewest tests” or “most balanced workers.”

## Evidence boundary

The existing P05 files document 14 research items and their sources. Not every entry has a DOI/arXiv identifier because source type and original publication metadata vary; do not fabricate identifiers. Full citation strings and links should be read from `01_RESEARCH_BIBLIOGRAPHY.csv` and each topic-specific source analysis. Where only abstracts or secondary sources were accessed, maintain that lower verification level. No original experiments were reproduced in P01–P11.
