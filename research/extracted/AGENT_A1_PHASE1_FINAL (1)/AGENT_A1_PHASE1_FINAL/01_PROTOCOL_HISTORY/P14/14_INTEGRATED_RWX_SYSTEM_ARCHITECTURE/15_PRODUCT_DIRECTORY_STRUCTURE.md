# Product Directory Structure

**Protocol:** P08
**Date:** 2026-11-21

---

## Proposed Repository Layout

```
rwx-blast-radius/
├── Dockerfile                    # Build instructions
├── requirements.txt              # Empty or build-only deps
├── selector.py                   # Main entry point
├── patch_parser.py               # M2: Patch parsing
├── change_intelligence.py        # M3: Risk classification
├── graph_engine.py               # M4: Dependency graph queries
├── impact_analyzer.py            # M5: Impact propagation
├── test_selector.py              # M6: Layer fusion
├── fallback_engine.py            # M7: Conservative fallback
├── scheduler.py                  # M8: Worker scheduling
├── serializer.py                 # M9: JSON output
├── validator.py                  # M10: Output validation
├── loader.py                     # Map loading and caching
├── maps/
│   ├── coverage_map.json
│   ├── import_graph.json
│   ├── name_rts_graph.json
│   ├── call_graph.json
│   ├── fixture_map.json
│   └── risk_thresholds.json
├── build_scripts/
│   ├── build_coverage_map.py
│   ├── build_import_graph.py
│   ├── build_name_rts_graph.py
│   ├── build_call_graph.py
│   ├── build_fixture_map.py
│   ├── calibrate_risk_thresholds.py
│   └── validate_maps.py
└── tests/
    ├── test_selector.py
    ├── test_patch_parser.py
    ├── test_scheduler.py
    └── test_validator.py
```

---

## File Responsibilities

| File | Module | Lines (est) | Owner |
|---|---|---|---|
| selector.py | Main | 80 | A4 |
| patch_parser.py | M2 | 120 | A4 |
| change_intelligence.py | M3 | 80 | A6 |
| graph_engine.py | M4 | 150 | A4 |
| impact_analyzer.py | M5 | 100 | A4 |
| test_selector.py | M6 | 40 | A4 |
| fallback_engine.py | M7 | 80 | A6 |
| scheduler.py | M8 | 60 | A6 |
| serializer.py | M9 | 30 | A4 |
| validator.py | M10 | 80 | A7 |
| loader.py | Cache | 40 | A4 |
| **Total runtime** | | **~860 lines** | |

Build scripts: ~600 lines total
Tests: ~400 lines total
**Grand total: ~1,860 lines** — manageable for 35-hour timeline.
