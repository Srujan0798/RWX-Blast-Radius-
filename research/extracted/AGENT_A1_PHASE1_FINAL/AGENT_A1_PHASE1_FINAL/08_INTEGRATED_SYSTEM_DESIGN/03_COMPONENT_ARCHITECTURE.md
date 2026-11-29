# Component Architecture (Layer A & Layer B)

## 1. Strict Acyclic Dependency Order
To prevent circular dependencies and simplify unit testing, all runtime modules follow a strict DAG:
`M1 (InputValidator)` -> `M2 (PatchParser)` -> `M3 (ChangeIntelligence)` -> `M4 (DependencyGraph)` -> `M5 (ImpactAnalyzer)` -> `M6 (TestSelector)` -> `M7 (RiskFallback)` -> `M8 (WorkerScheduler)` -> `M9 (OutputSerializer)`, all orchestrated and bounded by `M10 (InternalValidation & ErrorControl)`.

## 2. Layer Separation
| Layer | Execution Phase | Allowed Inputs | Prohibited Actions | Primary Outputs |
| --- | --- | --- | --- | --- |
| **Layer A** | `docker build` / pre-build | `sqlglot@eb11aec`, `pytest` baseline run | Reading unseen patches; patch-to-failure lookup tables | `meta_index.json`, `cov_bitsets.bin`, `name_graph.json`, `fixture_map.json`, `meta_manifest.json` |
| **Layer B** | `docker run` (0-network) | `/data/tests.json`, `/data/commits/*.patch`, `/app/meta/*` | Network calls, disk writes outside `/tmp` (`<=64 MB`), `stdout` logging | 1 UTF-8 JSONL line per commit on `stdout` |

## 3. Component Summary
- **M1 Input & Environment Validator:** Loads `tests.json`, enumerates `*.patch`, verifies `meta_manifest.json` checksums and `eb11aec` compatibility.
- **M2 Patch Parser:** Parses unified diffs into `ChangeSet` (files, renames, added/removed line spans, AST-matched symbol spans).
- **M3 Change Intelligence:** Classifies each changed hunk into semantic edit categories (`COMMENT_DOCSTRING`, `CODE_SYMBOL`, `IMPORT_CHANGE`, `CONFTEST_FIXTURE`, `TEST_FILE`, `DYNAMIC_META`, `UNKNOWN`).
- **M4 Dependency & Graph Engine:** Holds in-memory bitsets and CSR adjacency lists for File, Module, Symbol, Name (`co_names`), Coverage, and Fixture graphs.
- **M5 Impact Analysis Engine:** Computes direct test hits (coverage + test-file edits) and transitive closure (NameRTS `Visible[t]` + context pruning + import/fixture propagation).
- **M6 Test Selection Engine:** Deduplicates candidate `test_id`s, validates against `tests.json`, and records deterministic `SelectionReason` flags.
- **M7 Risk & Fallback Engine:** Enforces the 4-Tier Uncertainty Guard (`Tier 0`..`Tier 4`) driven by the `+300.0 s` miss penalty.
- **M8 Worker Scheduler:** Runs Graham LPT + 1-Swap across $k \in [1..8]$ minimizing $L_{\max}(k) + 2k$ (or `[]` when empty).
- **M9 Output Serializer:** Enforces exact JSONL schema, `<= 8` non-empty workers, no duplicate/unknown IDs, `<= 2 MB` stdout limit.
- **M10 Internal Validation & Error Control:** Wraps per-commit execution with contract assertions and safe Tier-4 full-suite fallback on internal exceptions.
