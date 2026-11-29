# 09 — Final evaluation vs practice: risks

Official basis (VERIFIED, [track page](https://www.joinbuilders.org/buildathon/tracks/blast-radius) and [homepage](https://www.joinbuilders.org/buildathon)): at the cutoff (Sun 22 Nov 16:00 UTC = 11 AM ET = 21:30 IST) each team's chosen commit, or its best practice commit if none is chosen, is scored on **unseen commits, including kinds of change not in practice**. The final has about 1.5× as many commits as practice. Scores within 1 s of the best tie and rank by earliest submission. `final` is null on the board now.

## Why practice rank is a weak predictor

| # | Mechanism | Evidence | Class |
| --- | --- | --- | --- |
| F-1 | Practice is ≈40 commits. Zero misses on n commits bounds the per-commit miss rate only to ≈ 3/n (95 %): 7.5 % at 40, 5 % at 60 | rule of three | ARITHMETIC |
| F-2 | Teams that pass the sample still miss on hidden commits | sandeepan-bora 139.7 → 1620.7; 13-pieces-teen 471.7 with one miss (06 §4) | PUBLICLY DOCUMENTED |
| F-3 | Teams tune to practice feedback (1 per hour, misses counted) until practice misses are 0. That is selection on noise | 29 remaining submissions per team (05 §5); P02 O-2 | INFERRED |
| F-4 | New change kinds (renames, deletions, test/conftest/setup edits, multi-file) hit blind spots of coverage maps | official wording "kinds of change not in practice"; R-11 | VERIFIED wording / INFERRED effect |
| F-5 | Per-commit cost shifts with the mix (0.8×–1.3× sample→practice in the two comparable public pairs) | 06 §4 | INFERRED |
| F-6 | The final picks the chosen commit. A team that picks a riskier late commit can fall. One that picks nothing gets its best practice commit, which may be overfitted | homepage rule | VERIFIED rule / INFERRED effect |
| F-7 | The tie band rewards early submission of the final pick | official tie rule | VERIFIED |
| F-8 | Deadline queueing (one entry in flight per team; capacity vs late surge) | 05 §3.4 | HYPOTHESIS |

## Scenario: how the final could reorder the top (HYPOTHESIS, illustrative only)

Take three archetypes at final scale (≈60 commits, 08 §4):
- P (precise, brittle): 197 s with no misses. One miss → 497.
- R (robust, conservative): 260 s, essentially never misses.
- If P has even a 15 % chance per final of one miss, its expected score is 197 + 0.15·300 = 242 < 260. **P is still better in expectation**, but its first-place probability drops sharply because first place is a max-type event.
These numbers are illustrative, not probabilities measured on any team. **I do not assign first-place probabilities to anyone.**

## What we can and cannot know

- Can know (VERIFIED): rules, practice scores, practice timing for the top 50, our own practice miss counts.
- Cannot know (UNKNOWN): the final commit kinds, other teams' final picks, their miss rates on unseen kinds, the top-5 approaches.
- Best available proxy: our own held-out mutation corpus with **new** change kinds, labelled by running the real tests (P02 recommendation; Phase 2 experiment E-P3-1).

## Risk entries carried to the master register

R-16 practice-overfit, R-17 sample/practice divergence, R-18 public-repo exposure/copying, R-19 deadline queue, R-20 top-5 approach unknown, R-21 CPU-budget dynamic verification nondeterminism (see `06_RISK_REGISTER/RISKS.md`).

## CPU nondeterminism (P03 §7)

- The board takes the middle of 3 runs. The final top ≥ 5 take the middle of 5 on an idle machine (VERIFIED). A selector whose CPU varies by ±0.5 s moves inside the 1 s tie band. That variation can change the order between near-tied teams (INFERRED).
- A selector with clock-based budgets (dynamic verification, O-3) can make different selections on a slow machine. That changes simulated seconds, not just CPU, and could even turn a pass into a miss if a budget expires before a risky test is confirmed (HYPOTHESIS → E-P3-3 measures it).
- Rule kept: deterministic selection (D-13). Any time budget must fall back to *including* tests, never to excluding them (D-17).

## Avoiding overfit to the 30 samples (P03 §7)

1. Never tune a rule because it fixes a specific sample commit. Every rule must be justified by a mechanism (coverage semantics, read sites) and checked on held-out mutants.
2. Treat the sample as one test set among several. Main metric: misses on a held-out corpus with new change kinds (E-P3-1).
3. Use practice submissions to test pre-registered hypotheses (O-6). A practice score gain that comes with a lower held-out recall is rejected.
4. Before choosing the final commit: 0 misses on the held-out corpus, 0 practice misses, identical selections over 5 runs under `--cpus 2`, and a clean rebuild from nothing (P10 later).
