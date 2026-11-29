# Scoring and Performance Budget

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Official Scoring Function

    commit_cost = max(worker_load_ms) + 2000 * num_workers + 300,000,000 * missed

---

## 2. Component Budget Allocation (Per Commit)

| Component | Target | Worst Acceptable |
|---|---|---|
| Makespan | < 15,000ms | < 50,000ms |
| Worker penalty | 2,000ms (w=1) | 4,000ms (w=2) |
| Miss penalty | 0 | 0 (any miss = catastrophic) |
| Selector CPU | < 200ms | < 500ms |

---

## 3. Performance Budget for 30 Commits

| Resource | Budget | Expected | Headroom |
|---|---|---|---|
| Total runtime | 180,000ms (3 min) | 500-4,000ms | 44-360x |
| Total memory | 4,000 MB | 10-35 MB | 114-400x |
| Repository size | 20 MB | 1-2 MB | 10-20x |
| /tmp usage | 64 MB | 0 MB | unlimited |
| CPU cores | 2 | 1 used | 1 free |

---

## 4. Build-Time Budget

| Stage | Time Budget | Risk |
|---|---|---|
| Environment setup | 60 sec | LOW |
| Coverage recording | 480 sec (8 min) | HIGH |
| Coverage processing | 120 sec | MEDIUM |
| AST parsing (all) | 180 sec | MEDIUM |
| Graph construction | 120 sec | MEDIUM |
| Serialization | 60 sec | LOW |
| **Total sequential** | **~17 min** | **EXCEEDS LIMIT** |
| **With pre-built maps** | **60-120 sec** | **SAFE** |

**Decision:** Pre-build all maps locally. Docker build only copies files.

---

## 5. Score Projection Model

For a commit with n selected tests, average duration d, w workers:

    score = ceil(n * d / w) + 2000 * w   (if no miss)

Example scenarios:
- 10 tests, d=100ms, w=1: 1000 + 2000 = 3,000ms
- 30 tests, d=100ms, w=1: 3000 + 2000 = 5,000ms
- 60 tests, d=100ms, w=1: 6000 + 2000 = 8,000ms
- 100 tests, d=100ms, w=2: 5000 + 4000 = 9,000ms

Expected average per commit: 3,000-8,000ms
Expected total for 30 commits: 90,000-240,000ms = 90-240 seconds
