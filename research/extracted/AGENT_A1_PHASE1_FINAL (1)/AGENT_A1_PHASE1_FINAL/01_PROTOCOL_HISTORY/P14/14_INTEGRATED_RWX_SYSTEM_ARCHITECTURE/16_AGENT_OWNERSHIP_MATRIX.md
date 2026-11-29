# Agent Ownership Matrix

**Protocol:** P08
**Date:** 2026-11-21

---

## Module Ownership

| Module | Primary Owner | Secondary | File |
|---|---|---|---|
| M1 Input Validator | A7 (System) | A4 (Impl) | validator_input.py |
| M2 Patch Parser | A4 (Impl) | A5 (Debug) | patch_parser.py |
| M3 Change Intelligence | A6 (Orchestration) | A4 (Impl) | change_intelligence.py |
| M4 Graph Engine | A4 (Impl) | A5 (Debug) | graph_engine.py |
| M5 Impact Analyzer | A4 (Impl) | A6 (Orchestration) | impact_analyzer.py |
| M6 Test Selector | A4 (Impl) | A6 (Orchestration) | test_selector.py |
| M7 Fallback Engine | A6 (Orchestration) | A4 (Impl) | fallback_engine.py |
| M8 Worker Scheduler | A6 (Orchestration) | A4 (Impl) | scheduler.py |
| M9 Output Serializer | A4 (Impl) | A7 (System) | serializer.py |
| M10 Output Validator | A7 (System) | A4 (Impl) | validator_output.py |

## Build Script Ownership

| Script | Owner | Skill |
|---|---|---|
| build_coverage_map.py | A4 | code-gen |
| build_import_graph.py | A4 | code-gen |
| build_name_rts_graph.py | A4 | code-gen |
| build_call_graph.py | A4 | code-gen |
| build_fixture_map.py | A4 | code-gen |
| calibrate_risk_thresholds.py | A6 | reasoning |
| validate_maps.py | A7 | validation |

## Experiment Ownership

| Experiment | Owner | Skill |
|---|---|---|
| E1 Coverage feasibility | A3 + A4 | execution + code-gen |
| E2-E3 Recall measurement | A4 | code-gen |
| E4 Multi-layer fusion | A6 | reasoning |
| E5 Risk calibration | A6 | reasoning |
| E6 NameRTS pruning | A4 | code-gen |
| E7 Worker scheduling | A6 | math |
| E8 Coverage granularity | A4 | code-gen |
| E9 Call graph marginal | A4 | code-gen |
| E10 Synthetic patches | A7 | validation |
| E11 Output validation | A7 | validation |
| E12 Docker reproducibility | A3 | execution |

## Review and Approval

| Stage | Reviewer | Approval |
|---|---|---|
| Code changes | A2 (Quality Gate) | A2 |
| Experiment results | A6 (Orchestration) | A6 |
| Submission readiness | A2 + A7 | A2 |
| Final submission | A3 (Submission) | A3 |
