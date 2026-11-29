# Development-Time Agentic Ownership Matrix (P06 Integration)

Integrates P06's `CORE 1–7` & `FOUNDATION 8–9` strictly at **Dev-Time** (zero harness code shipped in the product repo).

| Agent / Role | Owned Modules / Tasks | Model Tier | Assigned Skills & Harness Tools | Review & Branch Policy |
| --- | --- | --- | --- | --- |
| **A1 — Lead Architect (Council Chair)** | `contracts.py`, `controller.py` (`M10`), `EXP-01..05` gates | High-Capability (Reasoning/Plan) | `superpowers`, `headroom`, `claude-mem` | Approves `main` merges & ADR changes |
| **A2 — Build & Coverage Engineer** | Layer A (`build_all.py`, `coverage_tracer.py`, `fixture_map`) | Specialist (Python/Pytest) | `tdd-workflows`, `superpowers` | Worktree `feat/layer-a-cov`; verified by `A1` |
| **A3 — Graph & NameRTS Engineer** | `ast_indexer.py`, `namerts_builder.py`, `graph_store.py` (`M4`), `impact.py` (`M5`) | Specialist (AST/Bytecode/Graph) | `graphify`, `superpowers` | Clean-room MIT audit by `A7` |
| **A4 — Patch & Fallback Engineer** | `validator.py` (`M1`), `patch_parser.py` (`M2`), `change_intel.py` (`M3`), `selector.py` (`M6`), `fallback.py` (`M7`) | Medium-Tier Execution | `tdd-workflows`, `karpathy-skills` | Unit tests required before merge |
| **A5 — Scheduler & Serializer Engineer** | `scheduler.py` (`M8`), `serializer.py` (`M9`), `__main__.py` | Medium-Tier Execution | `tdd-workflows`, `ponytail` | Strict JSONL & `k*` property tests |
| **A6 — Docker & Parity QA Engineer** | `Dockerfile` (`linux/amd64`), `make sample` harness, `<20 MB` check | Medium-Tier Execution | `superpowers` | Validates `linux/amd64` container parity |
| **A7 — Adversarial & Scoring Auditor** | Miss-rate stress tests, `SCORING.md` verifier, compliance audit | High-Capability (Critic) | `gstack`, `superpowers` | Veto power on any `+300 s` miss risk |
