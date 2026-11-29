# Phase 2 — official starter inspection plan

Perform inspection before implementation. The actual starter archive and evaluator have not been available in this Phase 1 branch.

## Inventory

- README and all linked setup instructions.
- Official `SCORING.md` copy in the starter (compare hash/content to online official source).
- Dockerfile, `.dockerignore`, Makefile and build scripts.
- Input schema and samples, including `/data/tests.json`.
- `/data/commits/*.patch`, commit identifiers and test directory layout.
- Sample answer files, keeping them strictly outside product repository/build context/runtime.
- Starter source modules, entrypoint, output serializer and error handling.
- Dependency files and exact Python/runtime versions.
- Official evaluator/scorer and run wrappers, if included.
- Expected output examples and malformed-input behavior.
- License files, copyright notices and submission instructions.

## Inspection outputs

1. `starter_inventory.csv`: path, size, SHA-256, role, sensitivity (product/evaluation-only), notes.
2. `contract.md`: exact input/output schemas and error conditions.
3. `environment.md`: Docker architecture, versions, user, paths and limits.
4. `build_graph.md`: Makefile/Docker build dependency sequence.
5. `baseline_repro.md`: exact documented invocation and expected artifacts.
6. `compliance_notes.md`: answer isolation, metadata permission and license status.

## Stop conditions

Stop and ask the chief architect before implementing if the local scoring spec conflicts with the online one, the pinned base SHA differs, input IDs are not as documented, the starter requires network access, or the official entrypoint/build semantics remain ambiguous. Preserve the discrepancy; do not silently patch the rules.
