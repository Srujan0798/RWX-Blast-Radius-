# 15 — PRODUCT DIRECTORY STRUCTURE

P08 FILE 15 | AGENT A1 | 2026-11-21 | Protocol §10: the final project directory with per-directory
responsibility. Design-only (no implementation generated). Constraints: Dockerfile at repo top (kit
README submission rule); ≤ 20 MB; public repo; MIT release (D-028).

```
rwx-blast-radius/                     # public GitHub repo (one team)
│
├── Dockerfile                        # digest-pinned base; installs requirements.lock; copies maps;
│                                     # CMD python -m selector; built once, rebuilt by organizer after cutoff
├── requirements.lock                 # exact labeled env (kit README rule)
├── LICENSE                           # MIT
├── README.md                         # architecture summary + derivation-chain index (audit-facing)
├── Makefile                          # make sample / make check (kit-compatible), thin wrappers only
│
├── selector/                         # LAYER B runtime package (shipped; stdlib + unidiff only)
│   ├── __init__.py
│   ├── __main__.py                   # entrypoint: M10.run_batch (single process)
│   ├── validate.py                   # M1 InputValidator + artifact loader/integrity (AD-05)
│   ├── patch_parse.py                # M2 PatchParser (unidiff | hand-rolled A/B, AD-06)
│   ├── change_intel.py               # M3 ChangeAnalyzer (classification, checksums, structural flag)
│   ├── graphs.py                     # M4 GraphEngine (read-only queries; DS-3..DS-9)
│   ├── impact.py                     # M5 ImpactEngine (layer bitsets, tiers)
│   ├── select.py                     # M6 TestSelector (union + audit)
│   ├── risk.py                       # M7 RiskEngine (R-rules, triggers, gate)
│   ├── schedule.py                   # M8 WorkerScheduler (AD-08)
│   ├── emit.py                       # M9 OutputSerializer
│   ├── guard.py                      # M10 Guard (fail-safe, chaos hooks)
│   └── policy.py                     # injected constants (AD-09/10 thresholds; provenance comments)
│
├── build/                            # LAYER A build-time pipeline (runs in Docker build stage; also shipped, harmless)
│   ├── build_maps.py                 # B3 static pass (A3/A5/A6/A7)
│   ├── labeled_run.py                # B4 coverage + AN[t] capture (A1/A2/A5)
│   ├── fixture_map.py                # B5 (A4)
│   ├── calibrate.py                  # B6 (A8; dev corpus path injected)
│   ├── serialize.py                  # B7 columnar format + integrity
│   ├── validate_maps.py              # B8 integrity replay + spot-checks
│   └── unpack_dev_corpus.sh          # optional dev-only corpus fetch (NOT run in final build by default)
│
├── maps/                             # committed artifacts A1..A8 (plain files, world-readable)
│   ├── coverage_reverse.bin  function_ranges.bin  import_graph.bin  fixture_map.bin
│   ├── name_graph.bin  checksums.bin  triggers.bin  calibration.bin
│   └── MANIFEST.md                   # per-artifact derivation chain (audit-facing)
│
├── tests_unit/                       # local unit tests (named to avoid pytest-collision confusion with /data tests)
│   ├── test_contracts.py             # M1..M10 contract tests (07_ acceptance criteria)
│   ├── test_determinism.py           # byte-identical ×3 runs
│   ├── test_chaos.py                 # F1..F11 fixtures → valid output (13_)
│   └── fixtures/                     # synthetic patches incl. malformed/binary/structural
│
└── docs/
    ├── ARCHITECTURE.md               # pointer to the dossier (14_INTEGRATED… files)
    └── DERIVATION.md                 # constant → decision → evidence chain (AD-register extract)
```

Responsibilities summary: `selector/` = the only runtime import surface; `maps/` = the only data the
runtime reads besides /data; `build/` = reproducible artifact generation; `tests_unit/` = contract +
chaos + determinism gates; `docs/` = the audit chain. Dev-time lanes (harness, worktrees, ledgers)
live in the development repository layout per P06, NOT here (14_ §4).

Size accounting: code ≪ 1 MB; maps ≤ ~11 MB; docs small — total ≪ 20 MB (B9 asserts).
