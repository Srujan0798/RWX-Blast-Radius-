# EVIDENCE STANDARD — AGENT_01

## The charter's six classes, with this seat's acceptance bar

| Class | Bar to claim it | Where it is used here |
|---|---|---|
| **VERIFIED FACT** | Read in the primary source by this seat or its agent, with the source locatable in `01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv` | The rules, the limits, the tie rule, the final formats, the leaderboard snapshots |
| **INDEPENDENTLY VERIFIED FACT** | Confirmed by ≥2 credible sources **or** reproduced by an independent implementation | `tests.json` vs our collection (both an official artefact and our own run); the cost model (ours vs the organisers' `score.py`) |
| **TECHNICAL HYPOTHESIS** | A mechanism that is plausible and testable, stated with the test that would settle it | The reader refinement's precision benefit; branch coverage's effect on `2haz`; the Track B leaderboard-scale reading |
| **ASSUMPTION** | An unverified premise, used for planning, and marked wherever it is load-bearing | That the practice set's 40 commits are distributionally like the 30 sample commits (we scale by 40/30 and say so); that the final's unseen commits are of the same synthetic kinds |
| **EXPERIMENTALLY VALIDATED** | Reproduced by a command in `VERIFICATION_RULES.md`, on the organisers' own data, with the output logged | Every score in INTEL-002/003/004/005; the 36/36 fixtures; the 8/8 seeds; the 28/28 probes |
| **REJECTED** | An approach found unsuitable, **with the reason and the number** | Import-graph reachability (4524.228 s); file-level selection (451.4 s at one worker); ML prioritisation (a flat per-commit penalty makes ranking worthless); the in-process-pool map as a *stand-alone* instrument (it changes the tests' semantics) |

## The rules this seat added

1. **Never present a hypothesis as a result.** The Track B "board number is at
   1 M scale" reading is `TECHNICAL HYPOTHESIS`, with the arithmetic that
   motivates it and the experiment that would settle it (P03).
2. **Every miss of a self-built instrument is a finding about the instrument.**
   Three such findings (INTEL-003) produced more score than any amount of
   further tuning would have.
3. **A number without its denominator is not evidence.** "238 s" means nothing;
   "238.349 s over the 30 official sample commits, official scorer, 0 misses,
   against an oracle floor of 94.351 s and a leader at 149.7 s" is evidence.
4. **The organiser's rule beats the organiser's README.** Where `rules.md` and
   a starter's README disagree, `rules.md` wins — and we measured exactly how
   much the starter's reader diverges.

## The one thing this dossier deliberately refuses

A probability of winning. We can state the gap to the leader in seconds
(317.8 s scaled against 149.7 s), we can state the oracle floor
(≈125.8 s), and we can state the falsification conditions. A probability would
be a number with no error bar, produced by an agent that has an interest in
the conclusion. We do not issue one.

---

# P02 APPENDIX — taxonomy supersession (the P01 content above is preserved)

P02 §16 defines a **different** six-class taxonomy. It supersedes P01 §7 for
all work from P02 onward. The mapping, and the one substantive weakening, are
recorded here rather than by editing the P01 text.

| P01 class | P02 class | Note |
|---|---|---|
| VERIFIED FACT | **VERIFIED FACT** | unchanged: directly supported by official documentation |
| INDEPENDENTLY VERIFIED FACT | **CROSS-VERIFIED** | ⚠ **weaker.** "Cross-verified" means confirmed by an independent *method*; "independently verified" meant confirmed by an independent *party*. Our Track A numbers are cross-verified (our arithmetic vs the organisers' `score.py`) but **not yet reproduced by a second party** — the A2/A3 passes are closing that. |
| EXPERIMENTALLY VALIDATED | **CROSS-VERIFIED** (when two methods agree) or **VERIFIED FACT** (when the organiser's own artefact reproduces it) | the P01 class was doing the same work; P02 splits by *how* it was reproduced |
| TECHNICAL HYPOTHESIS | **HYPOTHESIS** | renamed, same meaning |
| ASSUMPTION | **INFERENCE** | ⚠ **subtly different.** P02's INFERENCE is "derived from official rules but not expressly stated" — which is *stronger* than P01's ASSUMPTION ("an unverified premise used for planning"). Our 40-commit count is an INFERENCE under P02 (it follows from official numbers), and the *distribution* assumption behind the 30/40 scaling is the thing that is really an assumption. **Both are recorded separately in U4 and R17.** |
| UNRESOLVED (P02 only) | **UNRESOLVED** | P01 had no such class; it is the most important addition, because "the rules do not decide this" is an answer |
| REJECTED | **REJECTED** | unchanged: invalidated by evidence, with the reason and the number |

**The rule that survives the supersession:** *never present a hypothesis as a
result; never present an inference as a disclosure.* Our 40-commit count is an
**INFERENCE** — derived from official numbers (1614.1 ÷ 40.349 = 40.003) and
not stated by the organisers — and it is labelled that way everywhere it is
used.

**The P02 additions to the standing rules:**
1. **Where the rule does not decide, say UNRESOLVED** — P02 §8: *"When
   uncertain, mark the matter unresolved. Do not invent permissive
   interpretations."* This binds the compliance analysis particularly hard,
   and it is why `06_ALLOWED_AND_PROHIBITED_ANALYSIS.md` marks the
   edit-category and comment-rule cases UNRESOLVED rather than arguing them
   into the permitted column.
2. **The independent-verification duty is now explicit.** P02 dispatches
   seven independent investigations; a finding whose only support is our own
   session is CROSS-VERIFIED at best. That is why two seats are running under
   an independence rule, and why their results are appended to the sections
   they bear on.
