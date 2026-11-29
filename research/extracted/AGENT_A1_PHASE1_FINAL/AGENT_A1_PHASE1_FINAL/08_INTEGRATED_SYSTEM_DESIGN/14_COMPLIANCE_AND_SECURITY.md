# Compliance & Security Audit

| Rule / Constraint | Source | Architecture Enforcement | Status |
| --- | --- | --- | --- |
| **MIT License** | [Buildathon Rules](https://www.joinbuilders.org/buildathon) | Root `LICENSE` (MIT); clean-room NameRTS (Apache-2.0 code NOT copied) | `ARCHITECTURAL DECISION` |
| **No patch-to-failure lookup tables** | [RWX Track Rules](https://www.joinbuilders.org/buildathon/tracks/blast-radius) | Layer A inspects only `sqlglot@eb11aec`; zero commit/patch priors | `VERIFIED` |
| **Comment edits not promised harmless** | [RWX Track Rules](https://www.joinbuilders.org/buildathon/tracks/blast-radius) | `doc_reader_tests` detector + strict executable-token equivalence check | `VERIFIED` |
| **Repo `<= 20 MB`, no submodules/LFS** | [RWX Track Rules](https://www.joinbuilders.org/buildathon/tracks/blast-radius) | `< 6 MB` total budget; CI size gate before submission | `ARCHITECTURAL DECISION` |
| **0-network, RO disk, `64 MB /tmp`** | [RWX Track Rules](https://www.joinbuilders.org/buildathon/tracks/blast-radius) | Zero network libs imported at runtime; 100% in-memory reads | `VERIFIED` |
| **JSONL `stdout <= 2 MB`, `<= 8` workers** | [RWX Track Rules](https://www.joinbuilders.org/buildathon/tracks/blast-radius) | `M9` enforces schema, non-empty workers, unique valid IDs, `stderr` logging | `VERIFIED` |
| **`linux/amd64` parity** | [Status / Track](https://www.joinbuilders.org/buildathon/status) | `docker build --platform linux/amd64` tested on M4 Pro via Rosetta/QEMU | `ARCHITECTURAL DECISION` |
