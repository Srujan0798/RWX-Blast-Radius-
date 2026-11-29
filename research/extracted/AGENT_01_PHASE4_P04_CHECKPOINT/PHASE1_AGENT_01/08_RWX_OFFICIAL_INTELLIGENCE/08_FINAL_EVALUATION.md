# 08 — FINAL EVALUATION

**Class: VERIFIED FACT** for the stated rules; **INFERENCE** for the derived
implications.

## 8.1 The official final rules

> "At the cutoff, your chosen commit (your best, unless you pick another) is
> scored on unseen commits, including kinds of change not in practice. At
> least the top 5 entries are then scored again on those same commits, 5 runs
> each instead of 3, one at a time on one idle machine; that middle total
> replaces their first score."
> — track page

> "The cutoff is Sun 11:00 AM EST."

| Element | Value | Class |
|---|---|---|
| Unseen commits | ≈60 (1.5× the 40 practice commits) | INFERENCE (§02.8) |
| Batch size | ≈1.5× practice | INFERENCE, consistent with the 4.5-min vs 3-min limits |
| Runs | 3 for everyone; **5** for the top 5 | VERIFIED FACT |
| Score | the middle run | VERIFIED FACT |
| Re-scoring | "one at a time on one idle machine" — removes machine-to-machine noise | VERIFIED FACT |
| Score replacement | the re-scored middle total **replaces** the first score | VERIFIED FACT |
| Tie rule | "a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first" | VERIFIED FACT |
| Fairness | one team per person; no shared repository/commit/archive | VERIFIED FACT |
| Persistence | the repo must stay public with every submitted commit retained | VERIFIED FACT |
| Rebuild | every image is rebuilt after the cutoff | VERIFIED FACT |

## 8.2 The tie rule is a strategy, not a footnote

On a ≈320 s final score, **1.0 s is ≈0.3 %**. But the spread between the
leader and a strong rival is likely *larger* than 1 s — so the band engages
only when two entries are within a second of each other.

**Expected value of submitting early:**

| Regime | Gap to the leader | Does the band engage? | Value of an early timestamp |
|---|---|---|---|
| Wide spread (leader 30 s ahead) | > 1 s | no | **zero** |
| Narrow spread (leader 0.4 s ahead) | < 1 s | yes | **first place** |

⇒ **It is a free option**: if the band engages, being early is worth the
entire first-place position; if it does not, being early cost nothing. The
only rule is that we must never spend the single hourly slot on a weak
candidate to chase it.

**The consequence, which is a scheduling constraint:** the **final pick is
made after the cut-off** and is *a choice*, not an automatic maximum —
"your chosen commit (your best, unless you pick another)". So if two of our
entries are within 1.0 s of the best final score, **we pick the earlier one**,
even though our board shows the later one as marginally better.

## 8.3 Which approaches overfit practice, and which generalise structurally

| Approach | Overfits? | Why |
|---|---|---|
| A patch→answer lookup table | **totally** | it cannot answer an unseen patch; and it is prohibited |
| A model trained on the 30 practice commits | **almost totally** | 30 samples, one repository, one mutation style |
| A file-level selection rule | **no, but expensive** | it generalises and it is *sound*, but it costs 451 s vs 94 s |
| A coverage map at the pinned commit | **no** | it describes the code; unseen patches touch the same code |
| An import graph | **no, but catastrophically imprecise** | 4524 s — it over-selects rather than misses |
| **A coverage map + the pinned tree's own structure (fixture map, def-use graph, dialect index)** | **no** | every layer is a property of the repository |
| Tuning the *threshold* on the 30 practice commits | **partly** | the threshold is a real parameter, but the metric is smooth in it |
| **Choosing the empty answer `[]` for harmless changes** | **yes, if the harmlessness test is wrong** | one wrong `[]` = 300 s |

## 8.4 What the practice board does and does not tell us

- It shows **"how many commits missed, never which"** — so a team at 149.7 s
  may have zero misses and a mediocre selector, or zero misses because it
  selects everything relevant. **A score below ≈350 s is evidence of zero
  misses**; that is the only inference the board supports.
- It does **not** reveal the commit count — we derived it (§02.8).
- It does **not** reveal the final, and *"only the final counts"*.
- It shows **timestamps**, which is how the tie-break is applied.

## 8.5 Operational intelligence from the live status page

Retrieved 2026-11-21 10:47 UTC from `https://www.joinbuilders.org/buildathon/status`:

| Metric | Value | Consequence |
|---|---|---|
| Queue depth | **0** | the track page says *"We raise the limit if the queue stays short"* — **the 1-submission-per-hour limit may be raised.** Re-check before planning our submission cadence. |
| Workers online / in use | 62 / 19 (31 %) | scoring is not congested; the 3-minute practice batch is not being throttled |
| Runs in the last hour | 422 | the practice board is moving fast; our first submission should not be delayed by the queue |
| Participants / teams (event-wide) | 2 881 / 1 663 | our track's 162 teams is ~10 % of the field |
| Watching | 296 | — |

**Class: VERIFIED FACT** (a live official page, retrieval time-stamped). The
operational implication is concrete: **the submission-rate constraint we
planned around (1/hour) is the one constraint that may not bind**, so the
cadence should be re-checked live rather than assumed.

## 8.6 The live board, and the resulting target — retrieved 2026-11-21 10:52 UTC

| Track | 06:49 UTC | 10:52 UTC | Leader's movement |
|---|---|---|---|
| **Blast Radius** | #1 *fortnite pirate token* **149.7 s** | #1 **67 131.5 s** · #2 *1212* 136.1 s · #3 *fortnite pirate token* 138.1 s | **−18.2 s in four hours** |
| Shopping Sessions | #1 *Tark305* 0.63 s | #1 **67 0.36 s** · #2 *Tark305* 0.55 s | −0.27 s |
| Mech Royale | #1 *A-bot LLC* 5.58 | #1 *azing* 5.96 | +0.38 |

**One team ("67") now leads two boards.** The leaders are improving at
**~4–6 s per hour** and have not plateaued.

**The consequence for the target:**

| | 30-commit local | scaled to the 40-commit practice shape |
|---|---|---|
| our selector | 238.349 s (0 misses) | **317.8 s** |
| the oracle floor | 94.351 s | **125.8 s** |
| **the live leader** | — | **131.5 s** |

**The leader is 5.7 s above the oracle — 4.5 %, not the 16 % this dossier
assumed against the 149.7 s board.** The race is now *to the oracle*, and the
1-second band becomes the deciding mechanism for anyone who reaches it.

**The gap is twelve commits, fully enumerated** (INTEL-007 §3): 144 s local,
192 s scaled, and eight of the twelve are commits where the correct answer is
`"workers": []`. Closing them lands at ≈126 s — **below the current leader**.

## 8.7 The structural generalisation test we should apply to every idea

> *Would this component still be correct on a patch kind we have never seen?*

Our current product passes it for every component:

| Component | Generalises because |
|---|---|
| coverage lookup | it asks "does any test execute this line", not "did this patch break a test" |
| fixture map | it is a property of the pinned tree's test framework |
| def-use refinement | it is a static property of the pinned source |
| dialect index | it is derived from the pinned tree's fixtures and test files |
| statement-start mapping | it is a property of Python's compiler |
| insurance tiers | they escalate on *structural* uncertainty, not on patch identity |

The one component that fails the test is **the empty answer for comment-only
changes** — hence the conservative check on docstrings and directives (§05.3).
