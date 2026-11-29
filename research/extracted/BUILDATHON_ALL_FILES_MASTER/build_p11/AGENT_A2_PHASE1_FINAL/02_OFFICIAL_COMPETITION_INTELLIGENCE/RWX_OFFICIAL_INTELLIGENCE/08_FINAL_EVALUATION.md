# 08 — FINAL EVALUATION AND GENERALIZATION

P02 v2.0 FILE 08 | AGENT A1 | 2026-11-21 | Sources: S002 L32/L49/L52 + scoring table (verbatim), S001 L46, kit README.

## The official final mechanics (VERIFIED)

- "At the cutoff, your chosen commit (your best, unless you pick another) is scored on
  unseen commits, including kinds of change not in practice." [S002 L52]
- Final batch: "about 1.5x as many commits" (~45 vs 30); run budget 4.5 minutes vs 3.
  [S002 L32]
- "At least the top 5 entries are then scored again on those same commits, 5 runs each
  instead of 3, one at a time on one idle machine; that middle total replaces their
  first score." [S002 L52]
- Tie rule: "In the final, scores at most 1 second behind the best tie and rank earliest
  first, and the remaining entries group the same way from the next best. First place
  wins." [S002 scoring table]
- "Only the final counts. The practice board carries no prize." [S002 L49]
- Cutoff: Sun 4:00 PM UTC (= 16:00 UTC = 21:30 IST). Final entry = picked or best.
- Repository must remain fetchable; finals rebuild every image after the cutoff [S002 L46];
  an un-fetchable/un-restorable entry scores nothing [S002 L48].
- Fairness: mislabeled commits corrected for every team if found before results [S002 L50];
  identical repo/commit/archive between teams = later entry DQ [S002 L45].

## Generalization analysis: what overfits practice vs what generalizes structurally

LIKELY TO OVERFIT PRACTICE (do not build on these):
- Any constant tuned to the 30 sample patches' specific failing sets (banned anyway).
- Thresholds tuned to the sample change-kind mix (code 16 / fixture 8 / multi 3 /
  comment 3) — the final explicitly includes kinds NOT in practice.
- Assumptions that final patches look like sample patches (same files touched, same
  hunks shapes, same fixture patterns).
- Exploiting sample-specific quirks (e.g., that no sample commit breaks exactly 4,5,6,7,9
  tests — distribution details are noise).

STRUCTURALLY SOUND (generalizes by construction):
- Maps derived from the pinned commit: coverage/import/fixture structure does not change
  with which patches arrive; a patch touching module M raises risk for tests mapped to M
  REGARDLESS of the patch's kind.
- Live patch analysis: parsing the actual diff at run time adapts to unseen kinds.
- The miss-asymmetry calculus (300 s vs saved seconds) — a property of the scorer, not
  of the patch distribution.
- Worker-count optimization as a function of predicted load — distribution-free.
- Deterministic, low-CPU run-time behavior — robust to batch-size growth (4.5 min,
  ~45 commits) and idle-machine rescoring.
- Submitting a defensible score EARLY (final ties within 1 s rank by earliest submission
  — the tie band makes earliness a strategic asset independent of score quality).

## Unseen-commit posture (HYPOTHESIS class, for P07 to design against)

- The final's "kinds of change not in practice" phrase implies the kind taxonomy in
  answers.json (code/fixture/multi/comment) is NOT exhaustive. A selector keyed on
  structural maps (not kinds) degrades gracefully; one keyed on kind labels would break.
- Batch growth 30 -> ~45 with budget 3 -> 4.5 min keeps the PER-COMMIT average unchanged
  (~6 s/commit budget vs the 149.7 s frontier's ~5 s/commit average) — the wall-clock
  pressure is on batch orchestration (e.g., live analysis cost per commit) not new math.
- Middle-of-5 on one idle machine (top >= 5): variance shrinks; deterministic selectors
  are rewarded; the 1-second tie band turns sub-second CPU thrift into ranking.

## Explicitly out of scope (per directive)

Inferring actual hidden patch->failure answers is prohibited and impossible; this file
documents mechanics only.
