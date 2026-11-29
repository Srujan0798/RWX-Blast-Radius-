# Component Contracts & Python Interface Signatures

All modules communicate via immutable `@dataclass(frozen=True, slots=True)` DTOs with zero circular imports.

## 1. `M1` — `InputValidator`
- **Signature:** `InputValidator.load_and_validate(data_dir: Path, meta_dir: Path) -> ValidatedContext`
- **Input:** `data_dir` (`/data`), `meta_dir` (`/app/meta`).
- **Output:** `ValidatedContext(tests: TestCatalog, durations: list[float], patches: list[PatchRef], meta_status: MetaStatus)`.
- **Dependencies:** Standard library (`json`, `hashlib`, `pathlib`).
- **Error Behavior:** Raises `FatalInputError` if `tests.json` missing/invalid; degrades `meta_status` if optional artifacts fail checksum.
- **Performance:** `< 150 ms` startup budget; single pass over `tests.json`.
- **Acceptance Criteria:** 100% of `tests.json` IDs indexed; deterministic patch sort order.

## 2. `M2` — `PatchParser`
- **Signature:** `PatchParser.parse(commit_id: str, patch_bytes: bytes, symbol_spans: SymbolSpans) -> ChangeSet`
- **Input:** Raw patch bytes, `commit_id`, `symbol_spans`.
- **Output:** `ChangeSet(commit_id: str, file_edits: tuple[FileEdit, ...], parse_ok: bool)`.
- **Dependencies:** `re`, `difflib`/`ast`.
- **Error Behavior:** Never raises on malformed hunks; sets `parse_ok=False` for `M7` Tier-4 escalation.
- **Performance:** `O(patch_bytes)` streaming line scan (`< 2 ms/patch`).
- **Acceptance Criteria:** Accurately captures added/deleted line ranges, renames, and binary/malformed flags.

## 3. `M3` — `ChangeIntelligence`
- **Signature:** `ChangeIntelligence.analyze(change_set: ChangeSet, meta: GraphStore) -> ClassifiedChanges`
- **Input:** `ChangeSet`, `GraphStore` (`symbol_spans`, `fixture_map`).
- **Output:** `ClassifiedChanges(commit_id: str, items: tuple[ClassifiedEdit, ...], max_uncertainty: int)`.
- **Dependencies:** `M2` DTOs, `M4` read-only metadata.
- **Error Behavior:** Unknown file extensions or unmapped spans automatically tag `EditKind.UNKNOWN` (Tier 3/4).
- **Performance:** `O(hunks * log(symbols_per_file))` via `bisect`.
- **Acceptance Criteria:** Every `FileEdit` receives an explicit `EditKind` and `UncertaintyTier`.

## 4. `M4` — `DependencyGraph`
- **Signature:** `DependencyGraph.load(meta_dir: Path, catalog: TestCatalog) -> GraphStore`
- **Input:** `/app/meta/*`, `TestCatalog`.
- **Output:** `GraphStore` exposing `cov_hits(file_id, lines) -> int`, `namerts_closure(sym_ids, ctx) -> int`, `import_closure(mod_id) -> int`, `fixture_hits(file_id) -> int`.
- **Dependencies:** `zlib`, `json`, `struct`.
- **Error Behavior:** Missing optional graph returns empty bitset + `degraded=True` flag (triggers `M7` Tier 3/4).
- **Performance:** `O(1)` bitset OR, `< 100 MB` RAM.
- **Acceptance Criteria:** Exact bitset round-trip parity with Layer A build validation.

## 5. `M5` — `ImpactAnalyzer`
- **Signature:** `ImpactAnalyzer.propagate(classified: ClassifiedChanges, graph: GraphStore) -> ImpactEvidence`
- **Input:** `ClassifiedChanges`, `GraphStore`.
- **Output:** `ImpactEvidence(direct_mask: int, transitive_mask: int, reason_flags: dict[int, int], uncertainty_flags: int)`.
- **Dependencies:** `M3` DTOs, `M4` `GraphStore`.
- **Error Behavior:** Graph cycles prevented via `visited: int` bitmask during BFS.
- **Performance:** `< 5 ms/commit` average.
- **Acceptance Criteria:** Separates direct hits from transitive hits; cycle-safe.

## 6. `M6` — `TestSelector`
- **Signature:** `TestSelector.select(evidence: ImpactEvidence, catalog: TestCatalog) -> CandidateSelection`
- **Input:** `ImpactEvidence`, `TestCatalog`.
- **Output:** `CandidateSelection(test_indices: tuple[int, ...], bitmask: int, reasons: dict[int, int])`.
- **Dependencies:** `M5` DTOs, `TestCatalog`.
- **Error Behavior:** Filters any index out of `[0, N_tests)` and logs anomaly to `stderr`.
- **Performance:** `O(popcount(bitmask))`.
- **Acceptance Criteria:** Zero duplicate indices; 100% deterministic ordering.

## 7. `M7` — `RiskFallbackEngine`
- **Signature:** `RiskFallbackEngine.apply_guards(selection: CandidateSelection, classified: ClassifiedChanges, graph: GraphStore, catalog: TestCatalog) -> GuardedSelection`
- **Input:** `CandidateSelection`, `ClassifiedChanges`, `GraphStore`, `TestCatalog`.
- **Output:** `GuardedSelection(test_ids: tuple[int | str, ...], applied_tier: int, fallback_reason: str | None)`.
- **Dependencies:** `M3`, `M4`, `M6`.
- **Error Behavior:** Any `parse_ok=False` or `degraded=True` on non-trivial edit forces Tier 4 (`all_tests`).
- **Performance:** `O(N_tests)` worst case on Tier 4.
- **Acceptance Criteria:** Never drops a test when uncertainty flags are raised.

## 8. `M8` — `WorkerScheduler`
- **Signature:** `WorkerScheduler.schedule(test_ids: tuple[int | str, ...], durations: dict[int | str, float], max_workers: int = 8) -> WorkerAssignments`
- **Input:** `test_ids`, `durations`, `max_workers=8`.
- **Output:** `WorkerAssignments(workers: tuple[tuple[int | str, ...], ...], predicted_score_component: float)`.
- **Dependencies:** `heapq`.
- **Error Behavior:** Missing duration defaults to median test duration; empty `test_ids` returns `workers=()`.
- **Performance:** `O(k_max * n log n)` where `k_max = 8` (`< 2 ms/commit`).
- **Acceptance Criteria:** Non-empty workers only, `len(workers) <= 8`, exact partition of `test_ids`.

## 9. `M9` — `OutputSerializer`
- **Signature:** `OutputSerializer.serialize(commit_id: str, assignments: WorkerAssignments) -> str`
- **Input:** `commit_id`, `WorkerAssignments`.
- **Output:** Single-line UTF-8 JSON string (no trailing embedded newlines).
- **Dependencies:** `json`.
- **Error Behavior:** Raises `SerializationInvariantError` (caught by `M10`) if duplicate/unknown IDs or `> 8` workers detected.
- **Performance:** `< 0.5 ms/commit`; cumulative `stdout` byte counter `<= 2_097_152`.
- **Acceptance Criteria:** Passes `json.loads` round-trip and official RWX schema checks.

## 10. `M10` — `InternalValidation` (`RuntimeController`)
- **Signature:** `RuntimeController.run_all(data_dir: Path, meta_dir: Path, stdout_stream, stderr_stream) -> int`
- **Input:** Paths and I/O streams.
- **Output:** Exit code (`0` on valid batch completion).
- **Error Behavior:** Per-commit `try/except` catches unexpected module faults and emits Tier-4 full-suite LPT assignment + `stderr` stack trace.
