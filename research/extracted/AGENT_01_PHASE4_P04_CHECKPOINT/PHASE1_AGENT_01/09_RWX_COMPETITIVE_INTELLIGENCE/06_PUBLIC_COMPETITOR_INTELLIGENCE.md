# 06 — PUBLIC COMPETITOR INTELLIGENCE

**Sources:** seat A4's independent sweep (`/workspace/verify/competitor_intelligence.md`, 54 KB), which searched the organisers' public site, the public leaderboard **chat**, GitHub's REST search API, public repo pages and the general web index — recording every query, including those that returned nothing. Plus my own checks of the official pages.
**Rules followed (P03 §8):** public sources only; no private repositories, no restricted platform data, no authentication bypass, no platform-vulnerability probing, no reuse of another team's code.
**The discipline that governs this file:** *never infer a competitor's architecture from a leaderboard score.* Where the evidence is a score and nothing else, the classification is **UNKNOWN**.

---

## 6.1 THE HEADLINE: one top-3 team's entire method is public

**`fortnite pirate token` = GitHub `jklein07` (Jon Klein)**, confirmed by the team name in their own Mech Royale README. Their repository **`jklein07/blast-radius`** publicly documents a **138.1 s** solution — currently **#3 on the RWX board**.

**PUBLICLY DOCUMENTED.** Its pipeline, relative to a plain coverage map:

| # | Technique | Why it beats a plain coverage map | Do we have it? |
|---|---|---|---|
| 1 | **Semantic AST diff with provable no-op detection** | comment-only / renaming / import-reorder / moved-definition patches select **nothing**, rather than a superset | **≈ yes** — our Mechanism A is a *sound subset* of this idea |
| 2 | **Per-test line coverage via `sys.monitoring`, each test in its own forked process** | sidesteps the process-pool attribution problem *by construction* — our `poolfix.py` + statement-start + import-time widening is a **patch** for the same hole | **no** — we patch it; forking is cleaner and removes a class of risk |
| 3 | **Import-time state diffing** — fingerprint class attributes and module globals of the patched tree against a pristine build-time fingerprint | **catches class-body / decorator / metaclass changes that coverage misses**, mapped to tests via a recording descriptor | **no — and this is the highest-value thing we can adopt next** |
| 4 | **Operator-swap value profiling** — for `is`↔`==`, `<`↔`<=`, …, execute the line with the alternative operator and charge the swap **only to the tests where the alternative actually changed the result** | a recall/cost refinement a plain coverage map cannot express | **partially** — our Mechanism A covers `is`↔`==` on singletons; the *general* operator-swap profiling is stronger |
| 5 | **Query-level / fixture-pair-level granularity** for the TPC and optimizer tests | the optimizer fixtures are per-*pair* assertions, so pair-level granularity beats file-level | partly (our fixture map is per-file) |
| 6 | **Verification of cheap candidates** — run them and keep only those that fail | converts recall into precision at a known CPU cost | no |
| 7 | **Packing** — longest-first onto 1–8 workers, choosing the count that minimises busiest-worker + 2 s/worker | exactly our partition optimiser | **yes — identical** |

Their README states the compliance position explicitly:

> "No answers are worked out ahead of time: there is no table from patches or kinds of edit to failing tests. The maps in `maps/` are built only from the pinned commit (coverage, attribute reads, file reads, imports, name references)."

**That is the same constraint the track page states — and it is the same constraint we are working under.** Two independent teams have now reached the same compliance reading. That materially de-risks our P12-a question: a map built only from the pinned commit, *and* a runtime derivation of semantic equivalence, is the **mainstream** interpretation, not a stretch. *(It does not settle A3's letter-reading objection, which is why the email still goes out — but it tells us the organisers are unlikely to read it the way A3 feared.)*

**How we use this — and how we must not.** This is **technique, not code**. We may study and re-derive these ideas; we may **not** copy the repository, reuse its artefacts, or submit a derivative of it. The rules say *"A submission with the same repository, commit or archive as another team's is disqualified"* and *"top entries are compared, and you may be asked to explain yours."* **Our plan is to implement the techniques ourselves, from the pinned commit, and to be able to explain every line.**

## 6.2 The leader's own public statement of the floor

**`ChopinBlock314`, who self-identifies as `67`**, at 10:36–10:43 UTC in the organisers' public leaderboard chat, describes their workflow (LLM-driven: *"opus 4.6"*, later *"fable and opus as subagents"*) and states:

> "i asked what the floor for both of them were to opus. iirc shopping is like 0.24 and **blast is 118** i think."

**HYPOTHESIS** (a self-reported belief, explicitly hedged, and *below* our own oracle-derived floor of ≈125.8 s). **But it is the only public number below the leader's 131.5 s, and it moves the target.**

**What it implies.** 118 s over 40 commits is **2.95 s/commit**, against our oracle's **3.145 s/commit**. So the leader believes the practice set's *actual* 40 commits are cheaper per commit than the 30 shipped samples scale to. That is exactly the risk we already flagged (R17/U4: **the 30 shipped samples may not be representative of the 40 practice commits**), now with a public number attached.

**Consequences:**
1. **Our target must move down**, from "≈125.9 s scaled" to **< 130 s**, and ideally toward ~118 s.
2. **The 30→40 scaling is not trustworthy.** Our per-commit *deltas* remain valid (they are measured on the 30); the *absolute* scaled total is not. **⇒ we must recalibrate against the board once we submit.**
3. Being 1 s inside the band beats being 2 s better — so **reach the target early, and prefer the earlier entry when the difference is under 1 s** (see §6.5).

## 6.3 Integrity signals in the organisers' own public chat — and the line we must not cross

**PUBLICLY DOCUMENTED** (these are public chat messages; A4 recorded the handles and timestamps). In the organisers' public leaderboard chat:

- `GalileoPro200` (09:57–10:22 UTC), asked who `67` is, replies *"**That will be me!**"*; then says *"**1212 is also my team from another id**"*, that it *"created multiple accounts … to submit"*, and that it *"**exploited an open endpoint to see solutions of other teams**"* and could *"**bypass submission limit**"*.
- Separately `ChopinBlock314` says *"**im 67**"*. Two handles claim `67`; **at least one claim is a troll.**

**UNKNOWN** whether any of this is true. But the rules are explicit — *"One team a person"*, *"A submission with the same repository, commit or archive as another team's is disqualified, the later one"*, and *"Organizers verify the top results before announcing them"* — so:

1. **#1 and #2 may not be the winners.** If `67` or `1212` were disqualified, the podium passes to `fortnite pirate token` at **138.1 s** — the team whose method is *public*. **That is the number we should actually plan against: 138.1 s, not 131.5 s.** (Our target after closing the twelve commits, ≈125.9 s, would be comfortably inside it.)
2. **A4 did not pursue the alleged endpoint, and neither will we.** **This is now a red line in our plan (§6.6).**

## 6.4 What is publicly KNOWN vs UNKNOWN

| | |
|---|---|
| **PUBLICLY DOCUMENTED** | the rules, the scorer, the final procedure; the visible top-50 scores and timestamps; one top-3 team's complete method (`jklein07/blast-radius`); the organisers' own public open-source repos `rwx-research/abq` and `rwx-research/captain`, which implement CI DAG execution and **runtime-balanced test partitioning across parallel jobs** — the organiser's own solution to *half* of this task is public; ~140 public track entries, ~25 with non-boilerplate READMEs |
| **INFERRED** (from *our* measurements) | the leader has **zero misses** on the practice set (one miss ⇒ ≈431 s, outside the visible board); the leader is **not** doing file-level, import-graph, or "run everything"; the leader is **not** at the oracle |
| **UNKNOWN** | the architecture, language and algorithm of `67`, `1212`, `ND`, `Flare`, `azing`, `SophiaOmri`, `VibDiv`, `Unlimited PTO`, `Larp`, `Tark305`, `Hidden Test Cases`, `BobBuildIt`, `Huss Huss Husss`, `kyoto-max`, `giddygiddyboy`, `tigerbyte`; whether `67`/`1212` are one person; whether any entry used another team's solutions; **the distribution of unseen commit kinds**; any public commentary on the 5-run re-score or the 1-second band |
| **A caution about the public READMEs** | ~25 teams have non-boilerplate READMEs — but the teams that self-identify in public (`Argus`, `Xero`, `Asymmetrical`, `Goonies`, `HIL`, `APK`, `2696`, `explorer-skp`, `dou186f`) are **not in the top 50**. **Their READMEs are not evidence about how the leaders are doing it.** Reading them as such would be exactly the inference P03 forbids. |

## 6.5 The tie-break, with the timestamps

The board exposes the timestamp of each team's **best** submission — and that is the tie-break key. The podium:

| Rank | Team | Score | Best submitted | Tie-break position |
|---|---|---|---|---|
| 1 | 67 | 131.5 s | **09:26:55 UTC** | latest of the three |
| 2 | 1212 | 136.1 s | **08:12:28 UTC** | middle |
| 3 | fortnite pirate token | 138.1 s | **07:28:57 UTC** | **earliest — wins any tie among them** |

**And the decisive structural fact: "earliest" and "best" are decoupled.** The five *earliest* best-submissions in the visible board belong to **Larp (02:28:04), W.E.C (02:28:26), SophiaOmri (02:43:58), sirPeasALot (03:02:19) and Overcooked (03:20:01)** — teams ranked 16th, 42nd, 8th, 25th and 31st. **A team that improves later has a later timestamp.**

**The rule this yields for us, stated exactly:**

> **Submit your best candidate as early as you can. At the cut-off, pick the
> earlier entry if it is within 1.0 s of the best; take the later entry only
> if it is more than 1.0 s better.**
>
> Reason: the band groups entries within 1.0 s of the best and ranks them by
> submission time. So an entry that is 0.9 s behind and two hours earlier is
> *worth more* than one that is 0.9 s ahead and two hours later.

**⇒ Concretely: do not withhold our best candidate until the last hour. Submit it as soon as it is validated, keep improving, and at the end apply the 1-second rule literally.**

## 6.6 The line we will not cross

**P03 §8 forbids exploiting platform vulnerabilities, bypassing authentication, and accessing other teams' confidential material. A chat message alleges that an endpoint exists through which other teams' solutions could be seen.**

**We have not pursued it, we will not pursue it, and the following applies to everyone on our team:**

- **We use only publicly published pages** — the track pages, `SCORING.md`, the leaderboard, the status page, and public repositories.
- **The status page's telemetry is aggregate operational data** (queue depth, worker utilisation, rejection rate, scoring latency). We read it to plan our *own* submission cadence. It contains no team's work, no score-to-solution mapping, and nothing about other teams' submissions.
- **We have never looked for, and will not look for, an endpoint exposing other teams' submissions, repositories or solutions.** If such an endpoint exists, using it would be disqualification on its face and would make any result worthless.
- **We will not use our own agents to scrape the organisers' chat for other teams' methods** beyond the public messages we have already cited and attributed.
- **We will not copy `jklein07/blast-radius` or any other team's code.** We implement the techniques ourselves from the pinned commit, and we can explain every line of what we ship.

**This is written into the plan because it is the kind of instruction that gets lost in a hurry.** A result obtained by a rule violation has a value of zero — and the rules are unambiguous.
