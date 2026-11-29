# 11 — RED-TEAM REPORT

P03 FILE 11 | AGENT A1 | 2026-11-21 | Purpose: strongest good-faith arguments AGAINST the expected winning approach | Sources: all P03 files; classes marked

## The central assumption under test

"Optimizing the practice score toward ~125–131 s with a hybrid static+dynamic selector wins the final." Arguments against, strongest first:

### R1. The practice frontier is not the final frontier — in EITHER direction (VERIFIED mechanics, HYPOTHESIS outcomes)
The final runs unseen commits at ~1.5x count with unseen change kinds, 5 runs, idle machine, and middle-of replacement. Today's 131.5 was achieved on commits every team can study. A team whose 131.5 is 5% overfit loses to a team whose 140 is robust: one unseen-kind miss costs +300 s (2.3x the leader's whole score). Conversely the true final frontier may be BELOW 131.5 — shrapnel publishes a local 113.9 s (non-default, unverified). Planning against 131.5 is planning against the wrong number in both cases. **Implication: the plan must maximize worst-case generalization, and treat practice score as a confidence signal, not the objective.**

### R2. The 300 s asymmetry punishes exactly what wins practice (INFERRED from VERIFIED scoring)
Recall holes are invisible on the sample (answers.json is public during practice; the local scorer tells you your miss count). The board rewards aggressive selectors; the final punishes them. Any strategy whose edge comes from skipping more tests is Buying practice rank with final risk. The only durable edge is PROVING skip-safety per patch (probes/relations), not skipping more.

### R3. Hidden-strength teams exist by construction (VERIFIED platform facts)
The practice board exposes one row per team; ~60–84 scored runs/h across 225 teams means most teams' pipelines are unseen. Teams can (and per rules will) pick their final entry deliberately — a team showing 160 s practice may hold a robust 130 s variant unsubmitted or unselected. The final board is the first time hidden strength becomes visible. **Implication: never treat current rank as the competition set; assume ≥5 serious teams hold unpublished capability.**

### R4. Tie-band dynamics can void a score advantage (VERIFIED rule)
A final score ≤1 s behind the best is EQUAL; earlier submission wins. A 131.5-first-place submitted Sunday 09:00 loses the tie to an identical 131.5 submitted Saturday 14:00. Aggressive late optimization inside the 1-s band is worthless; earliness is an asset that cannot be recovered later. This cuts AGAINST the instinct to iterate to the last hour.

### R5. The public architecture is converging; differentiation is thin (VERIFIED census)
236 public repos; the documented architecture (coverage maps + AST rules + probes + worker sweep) is standard. If the leaders run the same class of solution, the final may decide on CPU seconds and tie timing — single-digit differences. Any plan that cannot articulate its 5–10 s of advantage over the documented public state (166.3 container-verified) has no edge.

### R6. Development-infrastructure time cost (organizational risk, not engineering)
The council's seven-agent protocol stack has spent P01–P03 on intelligence while the frontier dropped 12% and 61 teams joined. Every hour of additional meta-process is an hour not spent building/probing. The remaining budget is ~30 h; the documented architecture alone is ~1–2 days of focused engineering. **This is the strongest argument that further intelligence collection has reached diminishing returns and Phase 2 must start immediately.**

### R7. Compliance and audit exposure at the top (VERIFIED rule, UNKNOWN thresholds)
Top entries are compared and may need explanation; same-repo/commit/archive ⇒ later submission DQ'd; the banned-table boundary (answer-derived tuning) is a gray zone (A-A1-07). A winning-but-disqualified entry is a total loss. Aggressive operand maps flirts with "derived from answers" unless the derivation chain is pinned-commit-only and documented. Also: two teams named "ERror 404"/"Error_404" coexist on the board — evidence the same-repo rule has live relevance.

### R8. Platform/measurement hazards (VERIFIED observations)
Rejections happen (2–5/h RWX) with undocumented causes; stdout >2 MB rejects; scoring p95 ~5 min with builds; the practice limit (1/h) may change again at the organizer's discretion (it differs across tracks: 4/2/2/1). A submission plan that ignores rejection modes or limit changes can silently lose slots.

### R9. The visible scores could partly be artifacts (LOW likelihood, disclosed)
Middle-of-3 variance, CPU measurement, and possible scorer-side components (C-01) mean board scores have a noise floor of a few seconds. Two teams within 5% of the best might be statistically tied. Not actionable, but it strengthens R1/R4: inside the tie band, timing and robustness dominate.

## Strongest single argument against the current expected approach (summary)

**The plan that wins practice is not the plan that wins the final.** The final's structure (unseen kinds, 5 idle runs, deliberate final-entry selection, 1-s tie band, audit) converts the contest from "minimize sample score" into "minimize worst-case risk at minimum CPU, submitted early enough to hold the tie band." A team optimizing the sample board is solving the wrong objective function; the evidence (shrapnel's held-out validation, the 300 s asymmetry, deliberate final selection) shows the serious competitors already know this.

## What would make an apparent first-place strategy fail

1. One unseen change kind outside every fallback's coverage → +300 s.
2. CPU regression at 1.5x batch scale → seconds lost silently.
3. Final-entry selection defaulting to "best practice" instead of "most robust".
4. Late submission inside a 1-s tie band.
5. Audit inability to explain a baked constant.
6. A hidden-strength rival's robust 130 s surfacing on the final board.
