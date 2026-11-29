# Compliance & Safety Audit (`SRC-01`, `SRC-02`)

| Artifact (Committed `< 5 MB`) | Contents | Generated From | Patch-Specific Answers? | Compliant? |
| --- | --- | --- | --- | --- |
| `import_graph.json.gz` | File -> transitive importers + `__init__.py` | `sqlglot@eb11aec` AST | **No** | **Yes** (`SRC-02`) |
| `coverage_map.bin.gz` | Test ID -> test-body & import-time lines | `sqlglot@eb11aec` `coverage.py` | **No** | **Yes** (`SRC-02`) |
| `fixture_map.json.gz` | `conftest.py` / helper -> dependent test IDs | `sqlglot@eb11aec` AST | **No** | **Yes** (`SRC-02`) |
| `namerts_index.bin.gz` | `CodeElement` <-> `Name` + critical probes | `sqlglot@eb11aec` `dis` + tests | **No** | **Yes** (`SRC-02`) |
