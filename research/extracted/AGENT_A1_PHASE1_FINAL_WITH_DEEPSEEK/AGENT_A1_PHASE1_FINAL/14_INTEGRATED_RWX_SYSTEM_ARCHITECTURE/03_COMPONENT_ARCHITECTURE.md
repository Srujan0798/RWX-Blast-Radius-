# P08 — Component Architecture

## Layer A: build-time metadata pipeline

| Component | Input | Output | Classification | Consumer |
|---|---|---|---|---|
| Source verifier | pinned checkout | commit/hash manifest | Verified requirement | build validator |
| Test inventory inspector | pinned repo and canonical test discovery | path/module catalog | Confirm in Phase 2 | map generator |
| Coverage generator | baseline tests under documented build rules | source-file → test-file postings | Explicitly permitted map category | impact engine |
| Import analyzer | pinned Python source | module → imports / reverse importer postings | Explicitly permitted import map category | impact engine |
| Fixture analyzer | pytest config/fixtures | fixture path → consumer test-file postings | Explicitly permitted fixture map category | impact engine |
| AST index generator | pinned baseline AST | line interval → code element, optional symbol graph | Permission-gated | optional analyzer |
| Name relation generator | baseline definitions/uses and permitted context | code-element/name adjacency | Permission-gated | optional graph engine |
| Artifact packager | maps and provenance | compact files + manifest | Required | validator |

### Proposed build artifacts
- `metadata/manifest.json`
- `metadata/coverage_by_source.json` or compact TSV
- `metadata/import_reverse.json`
- `metadata/fixture_consumers.json`
- `metadata/high_risk_paths.json`
- Optional, disabled pending approval: `metadata/ast_spans.json`, `metadata/name_edges.json`

The manifest records pinned sqlglot commit, generator version, map schema version, source hash, artifact hashes, creation method, license/provenance and compliance class. Store plain files in the public repo; no submodules/LFS dependency. Keep repository below 20 MB with headroom.

## Layer B: ten runtime modules

| # | Module | Responsibility | Output |
|---:|---|---|---|
| 1 | Input/environment validator | Validate inputs, tests inventory, metadata schema and hashes | `RuntimeContext` |
| 2 | Patch parser | Parse unified diff and normalize paths/hunks | `ChangeSet` |
| 3 | Change-intelligence engine | Map hunks to known files/symbol spans and classify change features | `ChangeFacts` |
| 4 | Dependency/map engine | Query coverage, imports and fixture postings; optional graph indexes | `EvidenceSet` |
| 5 | Impact analyzer | Combine direct/transitive positive impact evidence | `ImpactEvidence` |
| 6 | Test-selection engine | Union/deduplicate candidate test numbers | `SelectedTests` |
| 7 | Risk/fallback engine | Apply monotone categorical widening | `FallbackDecision` |
| 8 | Worker scheduler | Assign tests to virtual workers and choose k | `WorkerAssignments` |
| 9 | Output serializer | Produce exact JSON records and lines | `JSONLine` |
| 10 | Internal validation/error control | Validate records; recover per-patch errors safely | validated output / controlled fatal error |

## Dependency direction

Conceptual order: `1 → 2 → 3 → 4 → 5 → 7 → 6 → 8 → 9 → 10`. Shared immutable data contracts live in `contracts.py`. Modules must not import one another cyclically and must not keep shared mutable patch-specific state.

## Non-goals

No online LLM at runtime; no pytest per patch; no dynamic test worker processes; no patch-id/edit-kind answer cache; no graph database; no general-purpose agent framework in the product.
