# Proposed Product Repository Structure (`<= 20 MB`)

```text
blast-radius-rwx/
├── LICENSE                         # MIT License (mandatory)
├── README.md                       # Architecture & attribution (NameRTS paper cited)
├── Dockerfile                      # linux/amd64, pinned sqlglot@eb11aec, python3 entrypoint
├── pyproject.toml                  # Minimal deps (pytest/coverage for build-time only)
├── build_meta/                     # Layer A (Build-Time Only)
│   ├── build_all.py                # Orchestrates Stages 1-14
│   ├── ast_indexer.py              # Symbol spans + import/fixture maps
│   ├── namerts_builder.py          # Clean-room MIT co_names + Visible[t] builder
│   └── coverage_tracer.py          # Per-test test-body vs collection coverage
├── meta_artifacts/                 # Precomputed eb11aec artifacts (<5 MB total)
│   ├── meta_manifest.json
│   ├── symbol_spans.json
│   ├── import_graph.json
│   ├── name_graph.json
│   ├── cov_bitsets.bin
│   └── fixture_map.json
├── src/blast_radius/               # Layer B (Runtime Engine, 0 external deps)
│   ├── __main__.py                 # CLI entrypoint reading /data, writing stdout JSONL
│   ├── contracts.py                # Immutable DTOs & interfaces (M1-M10)
│   ├── validator.py                # M1 Input & Environment Validator
│   ├── patch_parser.py             # M2 Unified Diff Parser
│   ├── change_intel.py             # M3 Change Intelligence Engine
│   ├── graph_store.py              # M4 In-Memory Bitset & CSR Graph Store
│   ├── impact.py                   # M5 Impact Analysis Engine
│   ├── selector.py                 # M6 Test Selection Engine
│   ├── fallback.py                 # M7 4-Tier Uncertainty Guard
│   ├── scheduler.py                # M8 k* Graham LPT + 1-Swap
│   ├── serializer.py               # M9 JSONL Output Serializer
│   └── controller.py               # M10 Internal Validation & Error Control
└── tests/                          # Unit, invariant, & make-sample regression tests
    ├── test_contracts.py
    ├── test_patch_parser.py
    ├── test_namerts_cleanroom.py
    ├── test_scheduler_lpt.py
    └── test_end_to_end_sample.py
```
*Strict Exclusion:* `.claude/`, `PHASE1_AGENT_01/`, agent harnesses, and `blast-radius-sample.tar.gz` are **excluded** via `.gitignore` and `.dockerignore`.
