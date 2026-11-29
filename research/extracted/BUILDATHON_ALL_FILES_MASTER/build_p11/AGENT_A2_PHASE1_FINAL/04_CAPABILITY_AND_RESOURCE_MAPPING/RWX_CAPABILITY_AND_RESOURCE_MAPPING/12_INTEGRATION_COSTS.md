# 12 — INTEGRATION COSTS

P04 FILE 12 | AGENT A1 | 2026-11-21 | Cost of adopting each recommended/conditional resource, against the live clock: ~29 h remaining to the displayed cutoff (2026-11-22 16:00 UTC; page prop shows 17:00 UTC - R-019 margin policy applies). Skip-cost = what we lose by NOT adopting.

| Resource | Integration cost | Complexity | Risk | When | Skip-cost |
| --- | --- | --- | --- | --- | --- |
| Claude Code (primary harness) | ~30 min install/config + permissions allowlist | Low | Low (official docs verified) | T0 | High: hooks/skills/headless would be hand-rolled |
| Superpowers + Matt Pocock Skills + Ponytail (3 skills) | ~15 min (plugin marketplace) + smoke test | Low | Low | T0 | Medium: weaker TDD/review discipline |
| anthropics/skills (skill-creator + docs) | ~10 min | Low | Low | T0 | Low: hand-written playbooks acceptable |
| Docker Desktop config (Apple VMM + Rosetta ON + VM 8 GB + disk cap 64 GB) | ~20 min + 30 min smoke checklist (file 09 section 5) | Low | Medium (Rosetta edge cases; CI covers) | T0 | Fatal: no local replay loop |
| uv + lockfile + digest-pinned base | ~20 min | Low | Low | T0 | Medium: unreproducible builds at finals |
| `just` taskfile skeleton | ~30 min | Low | Low | T0 | Medium: ad-hoc command drift |
| GitHub Actions amd64 workflow (build + RUN_FLAGS smoke + determinism + size checks) | ~1 h authoring + iterations | Medium | Low | T0-T1 | Fatal: no amd64 truth between submissions |
| coverage.py map pipeline (instrumented run + combine + inversion) | ~2-3 h incl. edge handling (parallel mode, contexts, inversion format) | Medium | Low (explicitly permitted) | T2 | Fatal: no G2; selection stays static-closure-grade |
| grimp import graph + closure tables | ~1-2 h | Medium | Low | T2 | Medium: backstop for uncovered lines weaker |
| Fixture map (G5) | ~1-2 h | Medium | Low | T2-T3 | Medium: fixture-kind patches (8/30 sample) risk |
| unidiff integration (+ T1 A/B vs hand-rolled) | ~1 h | Low | Low (MIT, zero-dep) | T1 | High: hand-rolled parser bugs = recall holes |
| Decision program v1 (parse -> closure -> LPT -> emit) | ~4-6 h with tests | Medium-High | Medium (recall bugs) | T3 | Fatal: no product |
| Mutant harness (~50 synthetic patches, >=10 kinds) | ~3-4 h | Medium | Low | T3-T5 | High: unseen-kind exposure unchecked (R-008) |
| Council/red-team sessions (~4-6) | ~15-30 min each | Low | Low | T3-T6 | High: audit-boundary + recall risk unchallenged |
| Graphify (CONDITIONAL) | ~30 min + learning | Medium | Low (stale repo) | Only on demand | Low |
| Archify (CONDITIONAL, P08/P11 diagrams) | ~20 min | Low | Low | P08 | Low |
| Rejected items | 0 | - | - | - | Savings documented per item in 02 CSV |

## Budget verdict

Sum of RECOMMENDED costs: roughly 15-19 agent-hours against ~29 wall-clock hours with
parallel lanes (AG-5 || AG-6-after-contract || AG-7) - feasible with the buffer rule:
no new capability enters after T5 (freeze); anything unvalidated by T6 does not ship.
The two "fatal-if-skipped" rows (local Docker loop, CI amd64) are T0 blockers.

## Cost-of-ownership notes

- Skill maintenance is near-zero within a 24 h sprint (marketplace installs).
- Claude Code usage cost is principal-borne; keep unattended runs allowlisted to avoid
  permission-prompt stalls (a hidden time cost).
- Every burned hourly submission slot is a cost unit: the pre-submission hook exists to
  protect it (1 rejected slot ~= 1 h of iteration budget).
