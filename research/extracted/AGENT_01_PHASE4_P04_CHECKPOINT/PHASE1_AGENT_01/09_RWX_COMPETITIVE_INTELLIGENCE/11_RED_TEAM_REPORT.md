# 11 — RED-TEAM REPORT

P03 §13 asks us to **challenge the assumption that improving the practice
score guarantees victory.** Here is the strongest version of that challenge,
followed by the honest verdict on each point.

## 11.1 Could the leading scores reflect unstable or overfitted solutions?

**Yes, and the board cannot tell us.** Three facts make this a live concern
rather than a rhetorical one:

- The board exposes **one row per team — its best practice score**. There is
  **no submission history, no attempt count, and no score distribution** per
  team (`05_SUBMISSION_ACTIVITY.md` §5.6). A team at 131.5 s may have made one
  attempt or fifty.
- **3.8 % of all runs are rejected** (`rejected_1h` median 16 against
  `runs_1h` median 420). A team that submits often and keeps its best score
  benefits from variance in a way a careful team does not. **The board's
  "best-of-N" is a selection over a distribution we cannot observe.**
- The final's re-scoring (**5 runs, one at a time on an idle machine**) is
  explicitly designed to remove *machine* noise — but it does not remove
  *selection* noise, because the selection (which commit you submitted) was
  already made.

**INFERRED:** the leaderboard's top is, in expectation, the maximum of several
draws from each team's method. **The final scores a single commit per team**,
so the variance advantage disappears — and a team whose practice score came
from one lucky patch-selection could score materially worse on the final.
⇒ **This is the one place where the leader is *structurally* advantaged by
practice and where our advantage may lie**: a method that is *stable* (low
variance across patches) is worth more on the final than its practice score
suggests. **Our product should be judged on its worst case, not its best.**

## 11.2 Are the visible scores representative?

**No, and we must not pretend otherwise.** We see **50 of 162 teams**; there
is no pagination and no API. The visible sample is the **top** 50, so:
- the visible median (174.50 s) is **not** the population median — the true
  median is ≥ 174.50 s and the true spread is wider;
- "teams within 5 % of the leader = 2" is a statement about the top 50, not
  about the field;
- **we cannot establish the complete ranking, and therefore cannot prove that
  the visible leader is the leader of the practice population** — only that it
  leads the published board.

**Consequence:** every competitive statement in this dossier is scoped to the
visible sample and labelled as such. We name a visible leader; we do not
claim to know the population's best.

## 11.3 Are there teams with unpublished or hidden competitive advantages?

**Yes — and the strongest evidence is the one team we can actually see.**
`67` leads **three of the four boards** (Blast Radius 131.5 s, Shopping
Sessions 0.36 s, CAD De-ID 760 s) and was mid-table on Mech Royale. Whatever
advantage they hold appears to be **cross-track**, which means it is probably
not "a clever sqlglot impact analysis" but something else: exceptional
iteration discipline, a strong harness, a good model, or simply the best use
of the time available.

**INFERRED, and it is a warning:** if their advantage is *process* rather
than *algorithm*, then our algorithmic edge may not be enough. The response is
not to guess — it is to **beat them on the metric that matters** (the final
score) rather than on the thing we are better at.

## 11.4 Is the sample set sufficiently representative?

**No, and we know the exact shape of the gap.** The sample is **30 commits**
of a **40-commit** practice set (a derived fact, §02.8 of the P02 dossier),
covering four kinds: `code` 16, `fixture` 8, `multi` 3, `comment` 3. The
final has **≈60** commits with "kinds of change not in practice". So:
- the 10 commits we have never seen are 25 % of the practice set;
- the ~20 practice commits we have never seen (30 → 40) are half again our
  validation set;
- and the final's distribution is guaranteed to differ.

**This is the strongest argument for O-07 (our own held-out set).** Our
validation set is not the 30 we have; it is the 38 mutations we mint and
label with the real test suite.

## 11.5 Could more sophisticated graph analysis actually improve the final score?

**This is the sharpest challenge to our plan, and it deserves a real answer.**

> *The oracle selects exactly the failing tests. It scores 94.351 s on 30
> commits (≈125.8 s scaled). The leader is at 131.5 s. **The entire
> remaining distance in the competition is 5.7 s.** Any additional graph
> sophistication beyond the oracle is, by definition, worth nothing — and
> sophisticated machinery is exactly where bugs hide. A single bug in a
> "clever" rule that mis-selects on an unseen kind costs 300 s. The expected
> value of extra sophistication may be **negative**: the marginal gain is
> ≤5.7 s while the marginal risk is a 300 s cliff.*

**Our answer, and we think it is right, but it is a judgement:**

1. **The 5.7 s is the leader's headroom, not ours.** We are at 235.6 s scaled.
   We are **109.7 s** away. Getting to 125.8 s *requires* the sophistication
   we have built — a coverage map, a fixture map, a dialect index, a
   statement-start map, a reader graph and a semantic-equivalence rule. None
   of that is optional.
2. **The sophistication we propose is bounded and *sound*.** Each mechanism
   removes only tests it can **prove** are unaffected. The failure mode of an
   unsound rule is a 300 s miss; the failure mode of an *absent* mechanism is
   a few seconds of imprecision. **That asymmetry is why we prefer sound
   sophistication over clever heuristics.**
3. **But the challenge is right about the *last* 5.7 s.** Past the oracle
   there is nothing to win except the tie-break. So the plan must switch from
   "add sophistication" to "**stop and bank**" — which is exactly what O-02
   and P12 are for.
4. **Corollary we accept:** *if* we reach ≈126 s scaled, further algorithmic
   work has negative expected value. The remaining effort goes to the
   held-out set (robustness), the compliance ruling (avoid disqualification),
   and the timestamp (the tie-break) — **not** to more precision.

## 11.6 Could the development agent infrastructure consume more time than it saves?

**Yes, and it already has.** The honest accounting for this very session:
the analysis, the two independent verifications, the dossier, the ledgers and
the report are a large fraction of the elapsed time. Only the last few hours
produced a *score improvement* (238.349 → 176.732 s). A team that spent
P01–P03 on documents and then had 4 hours left would lose.

**Mitigations now in place:** the blueprint's calls are ordered by score
impact per hour (O-01 first), the two verification seats were run in
parallel with the implementation, and **the dossier work is now closed** —
P03 is the last intelligence-only protocol before the work becomes product
work. **The rule for the remaining 28 hours: every hour must either close a
commit or protect the score; no hour may produce a document that is not
attached to a decision.**

## 11.7 Could aggressive test selection produce 300-second penalties?

**Yes — and this is the largest single risk (F1).** The measured evidence:
our first working selector missed **6 of 30** commits (1929.214 s), each
+300 s. Two of the three measurement traps (INTEL-003) produced exactly that.
Mitigations: the insurance ladder, the held-out set (O-07), and the
*structural* rule that a mechanism may only remove **provably** unaffected
tests.

**And a compliance corollary nobody should skip:** the more our selection
depends on *edit-shaped* rules, the more it resembles the prohibited shape
(A3's challenge). **That is an argument for keeping the mechanisms as
"dependency derivations" and for getting the organisers' ruling in hour one
(O-04 / P12-a).**

## 11.8 Could conservative selection still achieve a competitive result?

**No — and this is a genuinely uncomfortable finding that the protocol asks us
to test.** Three conservative strategies, measured with the official scorer:

| Strategy | 30-commit score | scaled to 40 | competitive? |
|---|---|---|---|
| Run **every** test (the starter) | 1210.470 | ≈ 1614 s | no — 12× the leader |
| Run the **whole failing file(s)** | 256.5 | ≈ 342 s | **no** — outside the visible top 50 |
| Run the **failing test + its file** | 451.4 | ≈ 602 s | no |
| Select **exactly the failing tests** (oracle) | 94.351 | ≈ 125.8 s | **yes** — ahead of the leader |

**There is no safe-but-slow strategy.** "Conservative" in this scoring system
means *worse*, because the safe strategies are 2–5× slower than the aggressive
ones and the whole field is already at 88–92 % improvement. **Conservative
selection is a way of losing slowly.** The only viable posture is *precise
and sound* — which is precisely the tension the scoring function sets, and
why the decision-theoretic rule (include a test iff `P(fail) > τ/300 000`) is
the correct frame.

## 11.9 What would make an apparent first-place strategy fail on unseen changes?

Five concrete mechanisms, each with a mitigation:
1. **A patch kind we did not model** → a miss → +300 s. *(mitigation: the
   insurance ladder + the held-out set)*
2. **A syntax-breaking patch** → every test importing that module fails.
   *(mitigation: parse the patched file at run time — implemented)*
3. **A comment-only change that is not inert** → A3's experiment: three of
   four comment syntaxes in a fixture **fail** the fixture's test. *(mitigation:
   the fixture map handles fixtures; `.py` comments are inert unless in a
   docstring — but directive comments are not yet modelled)*
4. **A timeout** → a slow test fails. *(mitigation: none available statically;
   insurance only)*
5. **An edit-shaped rule that the organiser judges prohibited** → disqualification.
   *(mitigation: O-04 / P12-a)*

## 11.10 The strongest argument against our whole approach, stated fairly

> **"You have built a precise instrument to win a race whose remaining margin
> is 5.7 seconds, against a competitor who is simultaneously advancing three
> tracks, in a competition where the practice board carries no prize and 3.8 %
> of runs are rejected. Your plan's value is concentrated in the last four
> hours, and your three mechanisms each rest on a static-analysis assumption
> that the organisers may read as a prohibited edit→outcome table. The
> rational allocation of the remaining 28 hours might be to submit a safe,
> slightly-worse selector now and spend the time on something you can verify —
> because the thing you cannot verify (the unseen commits) is the thing that
> decides it."**

**Our verdict on that argument: it is wrong about the margin, and right about
the verification.**

- It is wrong about the margin because 5.7 s is the *leader's* margin. Ours is
  109.7 s, and the leader's remaining room does not increase ours — the gap
  only closes if we close it.
- It is **right about verification**, and we have acted on it: the held-out set
  (O-07) is the single highest-information action available, and the
  compliance ruling (O-04) is an hour-one action precisely because it is the
  one thing we cannot verify ourselves.

**Final verdict: proceed, with the plan inverted at the margin.** Get to the
floor with *sound* mechanisms; then stop optimising and spend the remaining
time on robustness, compliance and the timestamp. **The red team's one
substantive correction is accepted: past the oracle, more sophistication has
negative expected value.**
