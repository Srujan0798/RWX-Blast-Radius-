# 09 — FINAL EVALUATION RISKS

## 9.1 The final, exactly as the rules state it

> "At the cutoff, your chosen commit (your best, unless you pick another) is
> scored on unseen commits, including kinds of change not in practice. At least
> the top 5 entries are then scored again on those same commits, 5 runs each
> instead of 3, one at a time on one idle machine; that middle total replaces
> their first score." — official track page

| Element | Value | Class |
|---|---|---|
| Unseen commits | ≈ **60** (1.5× the 40 practice commits — an INFERENCE, §02.8 of the P02 dossier) | INFERENCE |
| Batch wall-clock | 4.5 min (vs 3 min practice) | VERIFIED |
| Runs | 3, and **5** for the top 5 | VERIFIED |
| Score | the middle run | VERIFIED |
| Re-scoring | "one at a time on one idle machine" — removes machine-to-machine noise | VERIFIED |
| Replacement | the re-scored middle **replaces** the first score | VERIFIED |
| Tie rule | ≤ 1.0 s behind the best ⇒ equal, ranked by **submission time, earliest first** | VERIFIED |
| Only the final counts | "The practice board carries no prize." | VERIFIED |
| Persistence | the repo must stay public with every submitted commit retained | VERIFIED |
| Rebuild | every image is rebuilt after the cut-off | VERIFIED |

## 9.2 The seven questions P03 §7 poses, answered

### Q1. How representative are practice scores of the final?

**Less than the board implies, for two measurable reasons.**
1. **The commit mix may differ.** The practice set is 40 commits; the sample
   kit's 30 are 40 % "breaks nothing". If the unseen 60 contain a different
   mix, every per-commit score shifts. *INFERENCE.*
2. **The commits are different commits.** "Kinds of change not in practice" is
   an explicit guarantee that the distribution is not identical.

### Q2. How much does generalisation matter?

**It is the whole margin.** The leader is 5.7 s above the oracle floor on the
practice shape. On the final, the same selection logic on a different commit
distribution produces a different score. A method that is *sound* (never
misses) but *imprecise* (selects more than necessary) keeps its soundness on
unseen commits and loses only its precision. **A method that is precise but
unsound loses everything.** Generalisation therefore matters *asymmetrically*:
soundness generalises, precision must be re-earned.

### Q3. Why could a very strong practice score deteriorate on unseen changes?

Four mechanisms, each concrete:
- **A patch kind we did not model** → a miss → +300 s. This is the dominant
  risk and it is *not* visible on the practice board.
- **A patch that breaks a module's syntax** → every test in the files that
  import it fails. Coverage cannot see this; only a *patched-file* parse can.
- **A comment-only change that is not inert** — A3 demonstrated this
  experimentally on a fixture file: four comment syntaxes, three of which
  **fail** the fixture's test.
- **A timeout** — if the organisers' runner imposes a per-test timeout, a
  change that makes a test *slow* (not wrong) fails it, and no static
  analysis predicts that.

### Q4. What is the impact of non-deterministic CPU usage?

**Directly scored, and it is a tie-break risk.** CPU seconds are added to the
total. Our container's CPU is currently ~1.8 s (measured) on a NAS-backed
sandbox; in the scorer's container it will differ. A run whose CPU varies by
±0.3 s could change the middle-of-3 result by the same amount — and the tie
band is **1.0 s**. **Mitigation (implemented):** the product does no
computation, loads only the 1–3 map files a patch touches, and loads a
precomputed model rather than scanning the tree (that change alone took CPU
from 6.2 s to 1.8 s). **Keep the CPU contribution under ~0.5 s**, and make the
runtime *deterministic* (no wall-clock-dependent behaviour, no dict-order
dependence in the selection).

### Q5. Why must we avoid overfitting the 30 sample commits?

Three distinct reasons, in increasing order of severity:
1. **It is prohibited.** "No answers worked out ahead of time and looked up by
   patch."
2. **It is worthless.** The final's commits are unseen; a patch-keyed table has
   no answer for them.
3. **It is the most dangerous kind of overfitting** — the one that looks
   perfect on the practice board and collapses on the final. Our own sample
   commit `3utz` (a one-line change in `serde.py`) breaks **37** tests; a
   selector that learned "a change in `serde.py` breaks the optimizer fixture
   tests" would score well on the practice set and could easily miss on the
   final if the mechanism differs. **The final evaluation is the only judge
   that matters.**

### Q6. How should we validate robustness before selecting our final submission?

The validation ladder, in order, with the gate each step must pass:

| Step | What it establishes | Gate |
|---|---|---|
| V1 | the output contract is valid | the organisers' `score.py` accepts our output; 0 rejection codes |
| V2 | no misses on the practice set | 0 misses on all 30 official sample commits |
| V3 | no misses on **unseen** commits of many kinds | 0 misses on ≥ 25 of our 38 minted mutations, labelled by the real test suite |
| V4 | the score is competitive | our local score scales to within ~1 s of the leader's |
| V5 | the image is compliant | builds under the scorer's exact flags; ≤ 20 MB; runs in < 3 min; CPU < 1 s |
| V6 | the final pick maximises expected rank | the earlier entry wins any tie inside the 1 s band |

**V3 is the step we have not done**, and it is the one that predicts the
final. Blueprint call P9.

### Q7. Never assume a top practice entry will win the final.

The board is a **best-of-N practice score**, not a final score. A team can hold
the top practice spot with a selector that misses on one unseen kind and lose
everything. **Our own risk is identical**: a zero-miss practice score says
nothing about unseen kinds. **Consequence: publish nothing that we cannot
defend on unseen commits.**

## 9.3 A risk register specific to the final

| # | Risk | P | I | Response | Residual |
|---|---|---|---|---|---|
| F1 | An unseen patch kind triggers a miss (+300 s) | 0.45 | fatal | insurance ladder; V3 over ≥ 12 kinds | an unmodelled kind ⇒ T2 (everything) |
| F2 | A syntax-breaking patch fails a whole import set | 0.15 | fatal | parse the patched file at run time; escalate | — |
| F3 | A comment-only change that is not inert | 0.20 | high | A3's experiment: fixture comments **can** break; our fixture map already handles fixtures; `.py` comments are inert unless in a docstring | a directive comment (`# type: ignore`, `# noqa`, `# fmt:`) — not yet modelled |
| F4 | A timeout-induced failure | 0.20 | high | none available statically | **insurance**; and determine the organisers' timeout (U7) |
| F5 | CPU variance moves us across the 1 s band | 0.20 | medium | keep CPU < 0.5 s; deterministic runtime | ±0.1 s of container noise |
| F6 | The practice commit mix is unrepresentative | 0.35 | medium | V3 + V4; treat our scaled score as an estimate | the *ranking* of tracks does not depend on this |
| F7 | The final rebuild of our image fails (10-min build, 4 cores, 8 GB) | 0.10 | fatal | the build copies files only — no test run, no install | a base-image digest that has moved; the starter pins it by digest, so we do too |
| F8 | The repo is not fetchable / a submitted commit is lost at the cut-off | 0.05 | fatal | keep every submitted commit in the default branch; keep the repo public | — |
| F9 | A compliance judgement goes against us | 0.10 | fatal | **P12-a: email the organisers for a ruling** | a human judgement we can only influence with clarity |
| F10 | We pick the wrong final entry (later vs earlier inside the band) | 0.25 | medium | record every candidate's score and timestamp; apply the rule literally | the final scores are unknown at pick time |
| **F11** | **The #1 and #2 teams' standings are contested on integrity grounds** by public statements in the organisers' own chat (one handle claims "1212 is also my team from another id", that it "created multiple accounts … to submit", and that it "exploited an open endpoint to see solutions of other teams"). **UNKNOWN whether true** — but the rules say "One team a person", that duplicate repositories are disqualified, and that "Organizers verify the top results before announcing them" | 0.30 | **opportunity** | the final board reorders | **plan against 138.1 s (`fortnite pirate token`), not 131.5 s** — and note that our ≈125.9 s target is comfortably inside either | we cannot know what the organisers decide |
| **F12** | **The practice set's 40 commits are cheaper per commit than the 30 shipped samples scale to** — the leader's own public belief is that the floor is **≈118 s** (2.95 s/commit) against our oracle-derived 125.8 s (3.145 s/commit). If so, **our 30→40 scaling overstates our score** and our remaining gap is larger than we think | 0.50 | medium | our first submission's board number vs our scaled prediction | **recalibrate on the first submission**; treat 118 s as the working target and <130 s as the requirement | the belief is unverified and self-reported |
| **F13** | **We (or a team member) use a prohibited route to see another team's solutions** — an endpoint is alleged to exist in public chat | 0.05 | **fatal** | — | **RED LINE, §6.6 of `06_PUBLIC_COMPETITOR_INTELLIGENCE.md`**: public pages only; never probe for another team's work; never copy `jklein07/blast-radius` or any other repository; implement every technique ourselves from the pinned commit | human error under time pressure — say it out loud in the team channel |
