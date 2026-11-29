# P08 — Proposed Product Repository Structure

```text
rwx-blast-radius/
├── Dockerfile                 # root Dockerfile; linux/amd64 reproducible build
├── README.md                  # approach, build/run, attribution and licences
├── LICENSE                    # MIT for hackathon-built code
├── requirements.lock         # pinned deps; stdlib preferred
├── src/rwx_selector/
│   ├── __init__.py
│   ├── main.py                # entrypoint; process all commits
│   ├── contracts.py           # immutable dataclasses/shared schemas
│   ├── environment.py         # tests.json + metadata validation
│   ├── patch_parser.py        # unified diff parser
│   ├── change_facts.py        # changed paths/hunks/risk flags
│   ├── indexes.py             # map loaders/path normalization
│   ├── impact.py               # positive evidence lookup / graph closure
│   ├── risk.py                 # categorical monotone fallback
│   ├── selection.py            # test number union and validation
│   ├── scheduler.py            # virtual worker partition (LPT sweep)
│   ├── output.py               # strict JSON serializer/validator
│   └── diagnostics.py          # stderr-only reason codes
├── metadata/
│   ├── manifest.json
│   ├── coverage_by_source.json
│   ├── import_reverse.json
│   ├── fixture_consumers.json
│   └── high_risk_paths.json
├── build/
│   ├── generate_maps.py        # build-time only
│   ├── generate_imports.py
│   ├── generate_fixtures.py
│   └── verify_artifacts.py
├── tests/
│   ├── unit/
│   ├── contract/
│   ├── scheduler/
│   ├── parser_edge_cases/
│   └── compliance/
├── scripts/
│   ├── validate_output.py
│   ├── run_local_scorer.sh
│   ├── profile_runtime.sh
│   └── audit_artifacts.sh
└── docs/
    ├── ARCHITECTURE.md
    ├── METADATA_PROVENANCE.md
    └── THIRD_PARTY_NOTICES.md
```

## Directory constraints

- Keep repo below 20 MB; target ≤16 MB.
- Do not commit datasets, `answers.json`, failure labels or cached patch answers.
- Do not rely on Git LFS/submodules.
- Do not include agent runtime, skill frameworks, MCP clients, API SDKs or vector DB in product unless offline deterministic need is proven (none currently).
- Optional `ast_*`/`name_*` artifacts absent until approved and measured.
- Prefer Python standard library if compatible; pin dependencies only when needed.
