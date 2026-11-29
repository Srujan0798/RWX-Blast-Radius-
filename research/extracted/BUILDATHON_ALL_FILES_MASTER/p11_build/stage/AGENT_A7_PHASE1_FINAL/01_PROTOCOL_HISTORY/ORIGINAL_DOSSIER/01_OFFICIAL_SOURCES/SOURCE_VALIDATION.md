# SOURCE VALIDATION — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

## 1. Authenticity check (domain and provenance)

| Check | Result | Classification |
| --- | --- | --- |
| Domain consistency | All pages served from joinbuilders.org over HTTPS | VERIFIED FACT |
| Organizer identity | Pages self-identify as "Builders" / "The Buildathon"; contact hi@joinbuilders.org on homepage | VERIFIED FACT |
| External cross-confirmation | Web search (2026-11-21) returned joinbuilders.org results; LinkedIn post by "joinbuilders" dated 2026-11-17 states "$20,000 in cash. of four tracks, each track takes $5,000. Winner takes all." | INDEPENDENTLY VERIFIED FACT (two channels: site + social post via search index) |
| Venue/timeline cross-confirmation | Homepage body and search-result snippets both state Nov 20-22, 2026 at Ohio State; kickoff Nov 20 6:00 PM ET Evans Lab 1008; submissions close Nov 22 11:00 AM ET | INDEPENDENTLY VERIFIED FACT |
| Per-track prize cross-confirmation | Each of the three track pages carries "$5,000 prize" in its header; homepage states best final score per track wins $5,000 | INDEPENDENTLY VERIFIED FACT |

## 2. Internal consistency checks (cross-page)

| Check | Sources | Result |
| --- | --- | --- |
| Cutoff time | S001 (submissions close Nov 22 11:00 AM ET), S002 ("cutoff is Sun 4:00 PM UTC"), S004 (same) | CONSISTENT: 11:00 AM ET = 16:00 UTC |
| Countdown vs. anchor | Live countdown "Scoring closes in 33:44:56" rendered at fetch (approx 07:26 UTC Nov 21) vs. cutoff anchor 16:00 UTC Nov 22 | MINOR DISCREPANCY: countdown implies approx 17:11 UTC. Likely page-cache lag of about 1 hour. Working anchor: 16:00 UTC Nov 22. Flagged for re-check at P02. |
| Track count | Homepage lists four tracks; orchestrator excluded Machina CAD De-ID | CONSISTENT with the three-candidate scope |
| Submission cadence | Homepage per-track limits (RWX 1/h, Shopping 2/h, Mech 4/h) match each track page | CONSISTENT |
| RWX prize + team count | S002 header "$5,000 prize - 164 teams" matches homepage prize text | CONSISTENT |

## 3. Per-source validation status

| Source | Status | Validation notes |
| --- | --- | --- |
| S001 homepage | VALIDATED | Full fetch; rules section captured; live countdown recorded |
| S002 Blast Radius | VALIDATED | Full spec captured line-by-line; leaderboard extract captured; SCORING.md and starter kit linked but not yet downloaded |
| S003 Shopping Sessions | VALIDATED (partial) | Full spec captured; embedded leaderboard NOT captured (extraction gap). Re-fetch required at P02. Scoring formula wording "median of 3 under 20 s" needs rules.md reconciliation |
| S004 Mech Royale | VALIDATED | Full spec captured line-by-line; leaderboard extract captured; protocol.md and kit linked but not yet downloaded |
| S005-S011 | PENDING | Not yet fetched/downloaded; P02-P04 scope |
| S012 leaderboards | PARTIAL | Two of three boards captured as snapshot extracts; all volatile by design |
| S013-S015 | PENDING | P02 scope |

## 4. Known ambiguities requiring P02 resolution

| ID | Ambiguity | Why it matters | Where it lives |
| --- | --- | --- | --- |
| A-A1-01 | RWX: exact semantics of own-CPU-seconds charging (wall vs CPU; per-run vs batch; how measured) | Central to scoring economics; decides whether heavy local computation pays off | S002 L23 vs S005 SCORING.md |
| A-A1-02 | RWX: whether worker overhead applies per used worker only, and cost semantics of "workers": [] | The run-nothing strategy for no-op commits is a core scoring lever | S002 L21 vs S005 |
| A-A1-03 | Shopping: "median of 3 under 20 s" — does a run over 20 s invalidate the median, the attempt, or score as worst-case? | Determines risk model for near-cap pipelines | S003 vs S006 rules.md |
| A-A1-04 | RWX: practice leaderboard is alphabetical, not score-ranked — "164 teams" includes zero-score teams; true competitive depth unknown | Win-probability model input | S002 snapshot |
| A-A1-05 | Mech: "Answer times vary by a few ms between runs and machines" — 50 ms budget accounting margin unknown | Near-limit bots score differently on rerun; affects design margins | S004 L14 |
| A-A1-06 | All tracks: submission-limit escalations ("We raise the limit if the queue stays short") | Changes iteration-budget math late in the event | S002 L44, S013 status page |

## 5. Volatility warning

Both rule text and leaderboard data change during a live event. Every fact classified
VERIFIED in this dossier is valid as of 2026-11-21 07:25-07:35 UTC. Re-verification
against live pages is mandatory before any decision made at P02 or later
(VERIFICATION_RULES V9).
