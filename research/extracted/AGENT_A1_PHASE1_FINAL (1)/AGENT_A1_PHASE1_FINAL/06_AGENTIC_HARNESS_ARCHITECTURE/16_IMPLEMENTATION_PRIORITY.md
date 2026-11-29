# Implementation Priority

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Priority Framework

Implementation priority is determined by three factors:
1. **Critical Path Impact:** Does this block the first submission?
2. **Score Impact:** How much does this improve the competition score?
3. **Risk:** What is the probability of failure or regression?

Priority = Critical_Path × Score_Impact / Risk

---

## 2. P0 — Critical Path (Must Complete Before First Submission)

| Priority | Task | Owner | Time | Blocks |
|---|---|---|---|---|
| P0.1 | Clone sqlglot and verify tests pass | A3 | 5 min | Everything |
| P0.2 | Build coverage map | A4 | 8 min | E1, E3, E4, E8 |
| P0.3 | Build import graph | A4 | 2 min | E2, E4 |
| P0.4 | Implement patch parser | A4 | 30 min | All selection |
| P0.5 | Implement coverage lookup layer | A4 | 15 min | E3, E4 |
| P0.6 | Implement import lookup layer | A4 | 15 min | E2, E4 |
| P0.7 | Implement uncertainty fallback | A6 | 30 min | E5, safety |
| P0.8 | Implement worker scheduler (LPT) | A6 | 20 min | E7, scheduling |
| P0.9 | Implement output validator | A7 | 15 min | All submissions |
| P0.10 | Write Dockerfile and build script | A3 | 30 min | Docker build |
| P0.11 | Integration test on sample commits | A7 | 30 min | First submission |
| P0.12 | Run E10 (synthetic patches) | A7 | 20 min | Submission safety |

**Total P0 time: ~4 hours (with parallelization: ~2.5 hours)**

---

## 3. P1 — High Impact (Complete Before Second Submission)

| Priority | Task | Owner | Score Impact | Risk |
|---|---|---|---|---|
| P1.1 | Build NameRTS graph | A4 | +10-20% precision | Medium |
| P1.2 | Implement NameRTS propagation layer | A4 | +10-20% precision | Medium |
| P1.3 | Run E4 (multi-layer fusion) | A6 | Validates architecture | Low |
| P1.4 | Run E5 (risk calibration) | A6 | Prevents misses | Low |
| P1.5 | Run E7 (worker scheduling) | A6 | -60-100s total | Very Low |
| P1.6 | Build call graph | A4 | +2-5% precision | Low |
| P1.7 | Build fixture map | A4 | Safety for fixtures | Very Low |

**Total P1 time: ~3 hours**

---

## 4. P2 — Optimization (Complete If Time Permits)

| Priority | Task | Owner | Score Impact | Risk |
|---|---|---|---|---|
| P2.1 | Run E6 (NameRTS pruning) | A4 | Reduce over-selection | Medium |
| P2.2 | Run E8 (coverage granularity) | A4 | Validate function-level | Low |
| P2.3 | Run E9 (call graph marginal) | A4 | Decide to keep/drop | Low |
| P2.4 | Optimize map serialization | A4 | Faster loading | Very Low |
| P2.5 | Add more synthetic patch types | A7 | Better generalization | Low |
| P2.6 | Profile selector runtime | A7 | Identify bottlenecks | Very Low |

**Total P2 time: ~2 hours**

---

## 5. P3 — Polish (Only If P0-P2 Complete and Time Remains)

| Priority | Task | Owner | Score Impact | Risk |
|---|---|---|---|---|
| P3.1 | Refine risk thresholds with more data | A6 | Marginal improvement | Low |
| P3.2 | Add more conservative fallback rules | A6 | Marginal safety gain | Very Low |
| P3.3 | Optimize JSON loading | A4 | Marginal speed gain | Very Low |
| P3.4 | Add comprehensive unit tests | A7 | Code quality | Very Low |
| P3.5 | Document code | A1 | Maintainability | Very Low |

**Total P3 time: ~1-2 hours**

---

## 6. Implementation Sequencing

### Hour 0-1: Foundation
1. Clone sqlglot, verify tests pass
2. Start coverage map build (runs in background)
3. Start import graph build (runs in parallel)
4. Implement patch parser
5. Implement output validator

### Hour 1-2: Core Selection
1. Implement coverage lookup layer
2. Implement import lookup layer
3. Implement uncertainty fallback (conservative defaults)
4. Implement worker scheduler
5. Write Dockerfile

### Hour 2-3: Integration and First Test
1. Integrate all modules into selector.py
2. Run on 3 sample commits (smoke test)
3. Fix any crashes or validation failures
4. Build Docker image
5. Run E10 (synthetic patches)

### Hour 3-4: First Submission
1. Verify output format and validation
2. Submit to competition
3. Record score

### Hour 4-7: Enhancement
1. Build NameRTS graph
2. Implement NameRTS propagation layer
3. Run E4 (multi-layer fusion)
4. Run E5 (risk calibration)
5. Run E7 (worker scheduling optimization)
6. Second submission with enhanced selector

### Hour 7-10: Optimization
1. Run E6, E8, E9 to optimize layers
2. Drop layers that do not add value
3. Refine thresholds
4. Third submission

### Hour 10+: Polish and Iterate
1. Additional submissions as time permits
2. Monitor leaderboard
3. Adjust strategy based on results
