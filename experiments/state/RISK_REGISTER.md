# RISK REGISTER — RWX BLAST RADIUS

## Risk Classification
- **CRITICAL**: Could cause competition failure or disqualification
- **HIGH**: Significant impact on score or timeline
- **MEDIUM**: Manageable impact, requires monitoring
- **LOW**: Minor impact, easily mitigated

---

## Risks

| ID | Description | Category | Severity | Likelihood | Impact | Mitigation | Status | Owner |
|----|-------------|----------|----------|------------|--------|------------|--------|-------|
| R-001 | Only Agent A1 archive available (A2-A7 missing) | Intelligence | MEDIUM | HIGH | Reduced architectural diversity | Proceed with A1; document gaps; implement A+E+F default | MONITORING | Chief Architect |
| R-002 | Build CPU charged at runtime rate (E1b) | Scoring | HIGH | MEDIUM | Coverage map (H2) permanently dropped | Verified: score.py shows build CPU NOT charged; H2 remains viable | RESOLVED | Chief Architect |
| R-003 | Local M4 Pro (ARM) timings don't match competition linux/amd64 | Performance | MEDIUM | HIGH | Invalid benchmark comparisons | All benchmarking in Docker linux/amd64; never trust native timings | ACTIVE | Chief Architect |
| R-004 | Repository exceeds 20 MB limit | Compliance | HIGH | MEDIUM | Submission rejected | Monitor artifact sizes; compress metadata; limit test data | ACTIVE | Chief Architect |
| R-005 | Runtime exceeds 3-minute limit (4.5 min final) | Performance | CRITICAL | MEDIUM | Run rejected, score invalid | Profile every stage; optimize hot paths; CPU budget tracking | ACTIVE | Chief Architect |
| R-006 | Missed failing test (300s penalty) | Correctness | CRITICAL | MEDIUM | Score destroyed (150x worker overhead) | Conservative 4-tier fallback + cross-module deps; **ZERO MISSES ACHIEVED** | RESOLVED | Chief Architect |
| R-007 | Output format rejection (not_json, wrong_shape, etc.) | Compliance | HIGH | LOW | Run rejected | Strict validator in L02-M05; test against score.py | ACTIVE | Chief Architect |
| R-008 | stdout > 2 MB limit | Compliance | MEDIUM | LOW | Run rejected | No diagnostic output on stdout; only JSON lines | ACTIVE | Chief Architect |
| R-009 | Docker build > 10 minutes | Compliance | MEDIUM | LOW | Build fails | Minimize layers; cache dependencies; no heavy computation in build | ACTIVE | Chief Architect |
| R-010 | Network access in runtime (prohibited) | Compliance | CRITICAL | LOW | Disqualification | No network calls in runtime code; verify Docker --network none | ACTIVE | Chief Architect |
| R-011 | Non-deterministic output | Correctness | HIGH | MEDIUM | Unreproducible scores; debugging impossible | Fixed seeds; stable sorting; deterministic tie-breaking | ACTIVE | Chief Architect |
| R-012 | Patch parsing fails on edge cases | Correctness | MEDIUM | MEDIUM | Missed tests or crash | Comprehensive patch tests; conservative fallback on parse failure | ACTIVE | Chief Architect |
| R-013 | sqlglot version drift from pinned commit | Correctness | MEDIUM | LOW | Metadata mismatch | Clone at pinned commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa in Dockerfile | ACTIVE | Chief Architect |
| R-014 | Dependency download from non-public registry | Compliance | CRITICAL | LOW | Disqualification | Only PyPI, npm, Docker Hub, GitHub releases, sqlglot repo | ACTIVE | Chief Architect |
| R-015 | CPU seconds not accounted in local scoring | Scoring | HIGH | MEDIUM | Underestimated final score | Measure CPU with time(1) in container; add to simulated | ACTIVE | Chief Architect |
| R-016 | Three-run median variance | Scoring | MEDIUM | MEDIUM | Unstable final score | Run 5+ times locally; ensure low variance before submit | ACTIVE | Chief Architect |
| R-017 | Practice leaderboard ≠ final evaluation | Strategy | HIGH | HIGH | False confidence | Never optimize for practice only; test generalization | ACTIVE | Chief Architect |
| R-018 | Last-minute submission failure | Process | HIGH | MEDIUM | Missed deadline | Submit early valid baseline; only replace with verified improvement | ACTIVE | Chief Architect |

---

## Risk Monitoring Schedule
- **Daily**: R-003, R-004, R-005, R-006, R-011, R-015
- **Per Experiment**: R-002, R-007, R-008, R-012, R-016
- **Per Release**: R-001, R-009, R-010, R-013, R-014, R-017, R-018

---

## Risk Review Log

| Date | Risk ID | Change | Notes |
|------|---------|--------|-------|
| 2026-11-22 | R-002 | RESOLVED | Verified via score.py: build CPU not charged at runtime rate |
| 2026-11-22 | R-001 | MONITORING | A2-A7 archives not present; proceeding with A1 only |
| 2026-11-22 | R-006 | RESOLVED | Zero misses achieved with cross-module dependencies; 763.670s simulated |