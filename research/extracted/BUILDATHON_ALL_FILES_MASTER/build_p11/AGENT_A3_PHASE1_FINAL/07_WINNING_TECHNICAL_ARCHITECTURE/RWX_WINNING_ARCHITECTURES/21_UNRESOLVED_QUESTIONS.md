# 21 — UNRESOLVED QUESTIONS (P07 ADDITIONS)

P07 FILE 21 | AGENT A1 | 2026-11-21 | Continues UQ-01..UQ-17 (P05, 11_/17) and OQ-01..OQ-15 (P06,
12_/18). Each question names its resolution path.

---

**UQ-18 — Practice-batch size (H-B1).** The 40×40.349≈1614.1 decomposition is the best available
explanation of the board baseline, but n is unconfirmed. Resolution: E-20 (one instrumented practice
submission; `n = round(reported_simulated / 40.349)`). Impact if wrong: batch-scaled estimates and the
4.5 s/commit wall budget shift (R-030).

**UQ-19 — Coverage-relation granularity.** File-level (L1) vs function-level (A2) vs line-level:
which is the cheapest behaviorally-complete record? Kit replay (E-11) decides; L1b's existence depends
on it.

**UQ-20 — AN[t] capture cost and cleanliness.** Per-test used-name sets require one labeled run with
name-capture instrumentation; overhead multiplier on the 103 s suite is unmeasured. Resolution: E-12
build probe; fallback = file-aggregate name sets (L2 degrades to module granularity).

**UQ-21 — Name-graph scale on sqlglot.** Element/edge counts and collision-cascade behavior on THIS
repo are estimates (3–8 MB artifact; ms BFS). Resolution: E-12 measurement; collapse threshold defined
(>30% stack cost for <5% union gain → module-level L2).

**UQ-22 — Import-safety rule completeness.** "Body-only ⇒ import-safe" rests on: syntax check + no
top-level structural delta. Residual channels (import-time side effects of body code; exotic module-
level tricks) are covered by T2/module rules and the labeled run, but the proof is empirical until
E-17's structural corpus passes.

**UQ-23 — Audit interpretation of non-enumerated baseline-derived artifacts (A2/A5/A6/A7/A8).** The
official text enumerates coverage/imports/fixtures; our additional artifacts are patch-independent
pin-derived analysis. Lean-compliant with documented derivation; final ruling belongs to the
orchestrator/P10 red team. Fallback posture documented (12 §3; A5–A7 droppable).

**UQ-24 — Spending one submission slot on E-20.** The 1/hour budget is scarce (R-005); whether batch-
size confirmation is worth a slot is a P09 strategy call, not a P07 technical one.

**UQ-25 — Fixture-kind commit mechanism.** All 8 sample `fixture` commits break exactly one optimizer
test; whether these are conftest edits, fixture-definition edits, or helper edits changes L1f's map
shape. Resolution: inspect the 8 patches (dev-only) + build the fixture map accordingly (E-11).

**UQ-26 — String-literal edge inflation.** Registry-string edges may over-connect (common words like
"select" match symbols). Build-time audit measures edge fan-out; if inflation is extreme, restrict to
capitalized/class-like literals or exact `module.Class` dotted forms. Resolution: E-12 ablation.

**UQ-27 — Final-batch composition drift.** The final batch (~60 commits, unseen kinds) may stress
channels the sample set never exercises (R-008/R-032). The design's answer is structural (supersets +
triggers + conservative gate), but the residual risk is unquantifiable until the final batch exists.
Resolution: E-17 stress corpus breadth + final-build recalibration (E-10) + safest-config switch rule
(16 §8 condition 9).
