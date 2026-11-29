# 01 — COMPETITION-WIDE RULES (VERIFIED EXTRACTION)

P02 FILE 01 | AGENT A1 | 2026-11-21 | SOURCES: S001 (homepage re-fetch, verbatim), S014 (LinkedIn cross-confirm)

Evidence classes per P02 Section 10: VERIFIED FACT / CROSS-VERIFIED / UNRESOLVED / INFERENCE.
Mapping to P01 scheme: VERIFIED FACT -> VERIFIED; CROSS-VERIFIED -> INDEPENDENTLY VERIFIED;
UNRESOLVED is a gap flag (new); INFERENCE = derived from official requirements, not stated.

## The 16 questions with exact official answers

| # | Question | Official answer | Source | Class |
| --- | --- | --- | --- | --- |
| 1 | Who can enter? | "Any current student, at any school in any country." | S001 L146 | VERIFIED |
| 2 | Student eligibility | Current student status; no other restriction stated | S001 L146 | VERIFIED |
| 3 | Email verification | "Register with your school email." | S001 L146 | VERIFIED |
| 4 | Team size | "Up to two people, or enter on your own." | S001 L148 | VERIFIED |
| 5 | Multiple teams per person? | No. "Each person is on one team." | S001 L148 | VERIFIED |
| 6 | Multiple tracks per team? | "Enter as many tracks as you like. One team can win more than one." | S001 L154 | VERIFIED |
| 7 | Remote participation? | "Anywhere. You can be virtual for the whole thing... you don't have to attend either one to compete or to win." | S001 L150, L111 | VERIFIED |
| 8 | Tools / AI | "Use any tools you like, AI included, unless a track's page says otherwise." | S001 L156 | VERIFIED |
| 9 | Open-source requirements | Public GitHub repository required for the three repo tracks; repository must stay public with every submitted commit until results are published | S001 L165; S002 L48 | VERIFIED |
| 10 | Code license | "Anything built in this hackathon must be released under the MIT License." | S001 L164 | VERIFIED |
| 11 | Previously written code? | "You can use open-source libraries and code you wrote before the weekend. If your track takes a repository, name them in its README." | S001 L166 | VERIFIED |
| 12 | What must be public | The submitted repository (public, Dockerfile at top) and its full commit history for submitted commits | S002 L48; S004 L29 | VERIFIED |
| 13 | Valid submission | Per repo-tracks: public GitHub repo URL + commit hash, Dockerfile at repo top, passing the track's build/check under scorer limits; submission queued one-entry-at-a-time per team (queued entries count); every submission counts toward the hourly limit "even a rejected one" | S001 L20; S005 kit README | VERIFIED |
| 14 | Final selection | "Your final entry for a track is the submission you pick, or your best-scoring one if you don't pick." | S001 L160 | VERIFIED |
| 15 | Exact final deadline | Submissions close Nov 22, 2026 11:00 AM ET = 16:00 UTC = 21:30 IST (computed: November = EST, UTC-5). Track cutoffs state "Sun 4:00 PM UTC" = 16:00 UTC = 21:30 IST. | S001 L160/L167; S002/S004 cutoff lines; computation logged in EXECUTION_HISTORY | CROSS-VERIFIED |
| 16 | Prize award | "The best final score in each track wins $5,000, and second place gets nothing. Teams anywhere in the world can win. Winners are paid online." Plus $100 side prize for best video (YouTube Unlisted, entered from team page by Nov 22 11 AM ET). | S001 L162, L108; S014 | CROSS-VERIFIED |

## Submission queue mechanics (new, decision-relevant)

- "Each track accepts one entry per team at a time, including entries waiting in line."
- "Every submission counts toward the track's hourly limit, even a rejected one."
- "The form shows how many you have left and when the next one frees up." [S001 L20]
INFERENCE: a rejected submission burns an hourly slot AND blocks the queue until it is
processed; wasteful submissions carry double cost. RWX's 1/hour budget is the scarcest.

## Leaderboard mechanics

- Practice standings update every few seconds; only the final decides the prize.
- "The Baseline row is a simple reference entry's score. Teams above it have beaten it."
- "An earlier submission wins a tie."
- Once final results publish, practice standings fold beneath them. [S001 L25-L28]
- Organizers "verify the top results before announcing them." [S001 L160]

## Integrity / anti-collusion (competition-wide, enforced on repo tracks)

- "No sharing code between teams: top entries are compared, and you may be asked to
  explain yours. A submission with the same repository, commit or archive as another
  team's is disqualified, the later one." [S002 L45]
- Keep repository public with every submitted commit until results are published; an
  entry that cannot be fetched/restored for the final scores nothing. [S002 L48; S004 L29]

## Timing anchors

| Event | ET | UTC | IST |
| --- | --- | --- | --- |
| Kickoff / tracks open | Fri Nov 20, 6:00 PM | Fri 23:00 | Sat 04:30 |
| Submissions close / cutoff | Sun Nov 22, 11:00 AM | Sun 16:00 | Sun 21:30 |
| Closing ceremony | Sun Nov 22, 12:00 PM | Sun 17:00 | Sun 22:30 |

UNRESOLVED (minor): P01 captured a live countdown ("Scoring closes in 33:44:56")
implying approx 17:11 UTC; the static text on all pages says 16:00 UTC / 11 AM ET.
Anchor = 16:00 UTC (three sources agree). Re-check before any last-hour decision.
