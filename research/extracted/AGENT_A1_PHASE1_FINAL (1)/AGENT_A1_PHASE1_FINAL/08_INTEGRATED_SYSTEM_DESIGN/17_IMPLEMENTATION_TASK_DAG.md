# Implementation Task DAG

**Protocol:** P08
**Date:** 2026-11-21

---

## Task Definitions

| ID | Task | Module | Owner | Est. Time | Dependencies |
|---|---|---|---|---|---|
| T1 | Implement loader.py | Cache | A4 | 15 min | None |
| T2 | Implement patch_parser.py | M2 | A4 | 30 min | None |
| T3 | Implement change_intelligence.py | M3 | A6 | 30 min | None |
| T4 | Implement graph_engine.py | M4 | A4 | 45 min | T1 |
| T5 | Implement impact_analyzer.py | M5 | A4 | 30 min | T4 |
| T6 | Implement test_selector.py | M6 | A4 | 15 min | T5 |
| T7 | Implement fallback_engine.py | M7 | A6 | 30 min | T3, T6 |
| T8 | Implement scheduler.py | M8 | A6 | 20 min | None |
| T9 | Implement serializer.py | M9 | A4 | 15 min | None |
| T10 | Implement validator.py | M10 | A7 | 20 min | None |
| T11 | Integrate selector.py | Main | A4 | 30 min | T1-T10 |
| T12 | Write unit tests | Tests | A4/A7 | 45 min | T1-T10 |
| T13 | Write Dockerfile | Build | A3 | 15 min | None |
| T14 | Write build scripts | Build | A4 | 60 min | None |
| T15 | Run E1 (coverage build) | Exp | A3+A4 | 10 min | T14 |
| T16 | Run E2-E3 (recall) | Exp | A4 | 20 min | T15 |
| T17 | Run E4 (fusion) | Exp | A6 | 30 min | T16 |
| T18 | Run E5 (calibration) | Exp | A6 | 30 min | T17 |
| T19 | Run E7 (scheduling) | Exp | A6 | 10 min | T11 |
| T20 | Run E10 (synthetic) | Exp | A7 | 20 min | T11 |
| T21 | Run E11 (validation) | Exp | A7 | 10 min | T11 |
| T22 | Run E12 (docker) | Exp | A3 | 15 min | T13 |
| T23 | Integration test | Test | A7 | 30 min | T11, T20-T22 |
| T24 | FIRST SUBMISSION | Submit | A3 | 5 min | T23 |

## Critical Path

T2 (30) -> T4 (45) -> T5 (30) -> T6 (15) -> T7 (30) -> T11 (30) -> T23 (30) -> T24 (5)
= 215 minutes = 3.6 hours (sequential)

With parallelization:
- T1, T2, T3, T8, T9, T10 in parallel: 45 min
- T4, T5, T6 in sequence: 90 min
- T7: 30 min
- T11: 30 min
- T23: 30 min
- T24: 5 min
**Total: ~4 hours to first submission**

## Parallel Groups

**Group 1 (Hour 0-1):** T1, T2, T3, T8, T9, T10, T13, T14
**Group 2 (Hour 1-2):** T4, T5, T6, T15
**Group 3 (Hour 2-3):** T7, T11, T16-T19
**Group 4 (Hour 3-4):** T20-T23, T24
