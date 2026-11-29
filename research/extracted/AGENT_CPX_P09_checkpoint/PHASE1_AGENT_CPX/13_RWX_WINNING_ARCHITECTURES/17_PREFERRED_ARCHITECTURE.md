# 17 — Preferred Architecture and Recommendations A–H (P07 v1.0)

**Status: ARCHITECTURE HYPOTHESIS.** Nothing here is validated end to end. Evidence classes as in file 01.

## The preferred candidate: "D-T-F + gated XC-lite" (working name CPX-1)
1. **Build** (4 cores, 8 GB, 10 min; or reproducible precompute committed within 20 MB):
   - Per-test line coverage on the pinned commit (subprocess + ProcessPool aware).
   - Module-user import trace and open/listdir audit trace.
   - Dialect registry map, span index, bytecode-name readers for class-body names.
   - Heavy-test fine evidence (N-2).
   - Flaky list (X-11).
   - XC eligibility per test ID.
   - Optional second shuffled coverage pass (N-5).
   - All of this is keyed by code location or test ID; nothing is keyed by patch or edit kind. The official text allows exactly this: "Maps built from the pinned commit (coverage, imports, fixtures) are allowed" (VF).
2. **Runtime, one process per batch:**
   - Read `tests.json`. For each patch: parse → classify hunks → T1 no-op check → rules R1–R8 → tier decision (E) → candidate set S or FALLBACK.
   - **Gated XC-lite:** only if S_h = ∅ and Σd(S_c) and the expected XC CPU are small, run S_c in forked children against an overlay of the changed files, with the `__file__` assertion. If all pass → `[]`.
   - Then F packs (k sweep, LPT or exact, slack fill), the validator checks, and the line is printed.
3. **The product ships:** the selector, the maps, the Dockerfile. No development tools, agent harness, council or dashboards (V2/P06 rules).

Why this and not something bigger (TI):
- The score levers are misses, `[]` on harmless commits, heavy leakage, fallback rate and CPU (file 10 §3). Each component above addresses exactly one lever.
- Static graphs (B/C) and incremental state (G) do not address any lever better than coverage + rules do (files 03, 04, 08, 14).

## A. Strongest individual architecture
**D — hybrid coverage + static rules.**
- Basis: dynamic evidence on the pinned commit is explicitly allowed (VF). A random covered line selects 2.89% of tests (E-P5-4).
- Blind spots are enumerable from code structure (files 05, 11).
- It is the only individual architecture that combines rule-level safety with high precision at near-zero runtime CPU.

## B. Strongest hybrid
**CPX-1 = D + E tiers + F + gated XC-lite + N-2.** It is the only design that addresses the harmless-code-edit lever (9/30 samples).

## C. Safest architecture
**A with RUN_ALL fallback** (and trivially run-all). Among competitive designs: **D + E without XC.**
- No `[]` beyond T1, so exposure is confined to dependency-model gaps (X-02) and T1 (X-06).

## D. Fastest plausible architecture (lowest CPU)
**D + T1 + F without XC.**
- Map lookups only, with a target ≤ 30 ms of selector CPU per batch (X-04, unmeasured).
- Its simulated cost is higher on harmless code edits (≈ 2.05 s each).

## E. Best balance of safety and score
**CPX-1, with XC enabled only if X-01 shows 0 false passes over ≥ 448 harmless certifications and median CPU ≤ 0.1 s/commit.** Otherwise D + E + F.
- Under the sample-resemblance assumption, D + E + F alone lands near ≈150 per 40 practice commits (file 10 §4, TI). That is competitive but probably not first.

## F. Most promising novel improvement
**Execute-to-certify, XC-lite (N-1), made cheap by selective application (N-11/§5 of file 10) and partial re-import (N-3).**
- It is permitted ("running sqlglot's tests while you decide is allowed and charged", VF).
- It addresses the one lever no static or coverage method can reach.

## G. Strongest counterargument against CPX-1 (self-challenge)
1. **The XC economics may be illusory.**
   - The sandbox measurements (0.17–0.48 s/commit) already exceed the ≈0.125 s/commit total budget implied by the leader's score under the sample-resemblance assumption.
   - On the amd64 grader they could be higher. If the practice/final batch has fewer harmless code edits than the samples (R-53), XC is a net loss.
   - The leader may be winning purely by precision and CPU minimalism, in which case CPX-1's complexity buys nothing.
2. **XC's failure is catastrophic and hard to validate.**
   - One false pass costs 300 s, and the 95% bound needs ≥ 448 clean certifications.
   - The fidelity hazards are not hypothetical: E-P7-3b *already* observed the overlay being silently bypassed.
3. **D's safety depends on rules R2–R8 whose completeness is argued, not proven.**
   - The 28.7% import-time lines, class-body tables and the official caveat on comments all sit in those rules. A miss there costs the same 300 s as an XC false pass.
4. **The leaderboard inference is fragile.** The ≈125.8 "oracle" is the sample rate times 40, and the practice batch is not the sample set.
5. **The council was same-family.** Agreement on "coverage backbone" may be a shared bias rather than independent confirmation.

## H. Conditions that would change the recommendation
| Observation (Phase 2) | Change |
| --- | --- |
| X-01: any false pass, or median XC CPU > 0.1 s/commit on amd64 | drop XC; ship D + E + F |
| X-01b passes with large CPU savings | make XC default for every S_h = ∅ commit |
| X-02: misses in R2/R3 strata that cannot be fixed as rule bugs | widen those strata to module users; if the cost explodes, consider C's name edges (file 04) for recall |
| X-03: heavy leakage small | drop N-2 (simplify) |
| X-04: map CPU > budget | binary/sharded maps; if still over, file-level for cheap tests + line-level for heavy only |
| X-09: fallback rate > 20% | the design is not competitive; prioritise rules for the dominant T4 cause |
| our own leaderboard results contradict the sample-resemblance assumption | re-derive file 10 §4 budgets from our measured score components |
| an official rules update | re-read SCORING.md / the track page and re-check compliance |

## Relation to the nine-part operating architecture (§3 of the brief)
| Part | Used in development (Phase 2) | Ships in the product? |
| --- | --- | --- |
| Council of Kangs | architecture challenge, adversarial review of rules R2–R8 and of the XC gate | no |
| Hierarchical orchestration | experiment queue X-01…X-11 | no |
| Research-paper integration | file 12 traceability | only as README citations |
| Skills / plugins / tools | coverage.py at **build** only; P06 harness | build-time coverage only; runtime is stdlib |
| Harness and feedback loops | P06 harness, SYN corpus, scoring re-implementation | no |
| Graph engineering | span index, module-user and registry maps | yes, as **data** (maps), not as tooling |
| Dual-layer dev/product | strict boundary (diagram 06) | product = selector + maps + Dockerfile |
| Persistent memory/state | dossier, ledgers | no |
| Deterministic orchestration | fixed seeds, hashed artefacts | the product itself is deterministic except XC CPU |
