# P08 — Build-Time Pipeline

## Purpose

Generate compact, provenance-bearing metadata from the pinned baseline and a reproducible Linux/amd64 image. Build has 4 CPUs, 8 GB RAM and 10 minutes. Build time is not scored as runtime CPU, but every submission rebuilds from scratch, so the pipeline must be reliable.

```mermaid
flowchart TD
  A[Build begins] --> B[Fetch pinned sqlglot commit only]
  B --> C[Verify exact commit/hash]
  C --> D[Install pinned dependencies from allowed public sources]
  D --> E[Inventory tests, source paths, imports and fixtures]
  E --> F[Generate permitted coverage map]
  E --> G[Generate permitted import map]
  E --> H[Generate permitted fixture map]
  F --> I[Normalize and compact postings]
  G --> I
  H --> I
  I --> J[Provenance manifest + SHA-256]
  J --> K[Validate schema, references and sizes]
  K --> L[Package deterministic image]
```

## Required provenance

Manifest fields: `schema_version`, `generator_version`, exact `sqlglot_commit`, Python/tool versions, input source paths and hashes, generation command/method, artifact path/size/SHA-256, evidence class, compliance status and core/optional flag.

## Build steps

1. Fetch the pinned sqlglot commit only; no moving branch head.
2. Verify commit id; abort map generation on mismatch.
3. Inventory baseline Python files, tests and pytest configuration.
4. Generate import map and reverse importer index.
5. Generate fixture/provider and consumer relationships; inspect `conftest.py`, autouse fixtures and pytest configuration.
6. Generate coverage map by permitted baseline test execution. Record whether coverage is complete; partial coverage cannot be used as negative exclusion evidence.
7. Normalize path keys to repository-relative POSIX form.
8. Optional AST/symbol/name artifact generation remains behind `EXTENDED_STATIC_METADATA_APPROVED`. Without written clarification, omit advanced artifacts from the competition image.
9. Verify there are no commit-id or edit-kind mappings to failing tests. Never copy `answers.json` into product metadata.
10. Hash artifacts, validate references and enforce repository ≤20 MB.
11. Build and inspect final linux/amd64 image using permitted sources.

## Runtime binding of test IDs

Prefer path-keyed maps. At runtime, build `test_numbers_by_file` from `/data/tests.json` and bind each test-file path to current numeric test IDs. This avoids hard-coded test-number indexes. More granular per-test contexts require explicit compliance review.

## Build failure behavior

- Missing pinned revision: fail build.
- Dependency drift: fail or use lockfile.
- Incomplete coverage: regenerate or mark incomplete and widen at runtime.
- Stale manifest hash: fail build.
- Oversized repository/artifact: fail build.
- Unapproved optional metadata: exclude from image.
