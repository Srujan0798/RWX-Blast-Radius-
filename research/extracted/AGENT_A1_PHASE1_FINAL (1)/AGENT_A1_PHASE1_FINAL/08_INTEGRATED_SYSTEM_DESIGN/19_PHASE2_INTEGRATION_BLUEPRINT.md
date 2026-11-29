# Phase 2 Integration Blueprint

**Protocol:** P08
**Date:** 2026-11-21

---

## Phase 2 Goal

Build, validate, and submit a first-place competitive RWX Blast Radius solution within ~35 hours.

---

## Hour 0-1: Foundation

**Tasks:**
1. Clone sqlglot at pinned commit
2. Verify tests pass: `pytest` (quick smoke test)
3. Start implementing M2 (patch_parser.py), M9 (serializer.py), M10 (validator.py)
4. Write loader.py for map caching
5. Write Dockerfile skeleton

**Deliverables:** 3 modules implemented, Docker skeleton ready

---

## Hour 1-2: Core Selection

**Tasks:**
1. Implement M4 (graph_engine.py) with map loading
2. Implement M5 (impact_analyzer.py) with coverage and import queries
3. Implement M3 (change_intelligence.py) with risk classification
4. Implement M6 (test_selector.py) with monotonic union
5. Implement M7 (fallback_engine.py) with conservative rules

**Deliverables:** Core selection pipeline complete

---

## Hour 2-3: Scheduling and Integration

**Tasks:**
1. Implement M8 (scheduler.py) with greedy LPT
2. Integrate all modules into selector.py
3. Write build scripts for all 6 maps
4. Run smoke test on 3 sample commits

**Deliverables:** Working selector.py, build scripts ready

---

## Hour 3-4: Build Maps and First Submission

**Tasks:**
1. Run build scripts locally to generate all maps
2. Validate map files
3. Run selector on all 30 sample commits
4. Verify output validation passes
5. Build Docker image
6. **FIRST SUBMISSION**

**Deliverables:** First submission with baseline score

---

## Hour 4-7: Enhancement

**Tasks:**
1. Run E4 (multi-layer fusion recall)
2. Run E5 (risk threshold calibration)
3. Run E7 (worker scheduling optimization)
4. Add NameRTS propagation layer if E4 shows value
5. Refine thresholds based on E5
6. **SECOND SUBMISSION**

**Deliverables:** Enhanced selector with calibrated thresholds

---

## Hour 7-12: Optimization

**Tasks:**
1. Run E6 (NameRTS pruning effectiveness)
2. Run E8 (coverage granularity comparison)
3. Run E9 (call graph marginal contribution)
4. Drop layers that do not add value
5. Run E10-E12 (synthetic patches, validation, Docker)
6. **THIRD SUBMISSION**

**Deliverables:** Optimized selector, all experiments complete

---

## Hour 12-35: Iterate and Polish

**Tasks:**
1. Monitor leaderboard after each submission
2. Analyze score regressions or improvements
3. Add more conservative rules if misses detected
4. Refine precision if over-selection observed
5. Additional submissions as time permits
6. Final polish and documentation

**Deliverables:** Multiple submissions, competitive score achieved
