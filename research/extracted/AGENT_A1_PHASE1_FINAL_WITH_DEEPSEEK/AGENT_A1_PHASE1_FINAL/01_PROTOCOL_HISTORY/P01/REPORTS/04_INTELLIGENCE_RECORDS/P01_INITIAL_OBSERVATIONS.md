# P01 initial observations

**Scope:** Source-backed orientation only. Full rule extraction, score analysis and selection are deferred.

## Event-level facts from the official homepage

Classification: VERIFIED FACT (VF)

- The event page advertises a $20,000 total prize pool, including $5,000 for the winner of each track and a $100 best-video side prize.
- The event is dated November 20–22, 2026 at Ohio State.
- The page says competitors can build remotely.
- Any current student at any school in any country can enter, registering with a school email.
- A team may contain up to two people; each person is on one team.
- One team may enter multiple tracks and may win more than one.
- The homepage says any tools, including AI, may be used unless a track page says otherwise.
- Submissions close November 22 at 11:00 AM Eastern; the closing ceremony is at 12:00 PM Eastern.
- The homepage says anything built during the hackathon must be released under the MIT License.
- The page states organizers verify top results before announcing winners.

Source: SRC-001, https://www.joinbuilders.org/buildathon

## Candidate A — RWX / Blast Radius

Classification: VERIFIED FACT (VF)

- Input is a batch of code changes to sqlglot, represented as patches against a pinned source commit.
- For each change, the program selects tests and assigns them to up to eight workers.
- The score is simulated CI seconds, lower is better.
- Omitting any test that fails on a commit adds a 300-second penalty.
- Program CPU seconds also contribute to the total.
- The practice starter provides 30 sample commits and a local scorer.
- Runtime constraints shown on the official page include two CPU cores, 4 GB memory and a three-minute batch limit (the final has a larger batch and a 4.5-minute limit).

Source: SRC-002, https://www.joinbuilders.org/buildathon/tracks/blast-radius

## Candidate B — Databricks / Shopping Sessions

Classification: VERIFIED FACT (VF)

- The task transforms dirty clickstream CSV events into two exact daily Parquet tables.
- The data includes duplicates, malformed lines, bad timestamps, late events and linked user IDs.
- Correctness is mandatory; the score is runtime in seconds, lower is better.
- The final uses approximately 60 million events and has a three-minute per-run cap.
- The page lists 36 edge-case fixtures and a 1-million-event development dataset with an answer/check workflow.
- Runtime limits shown include eight pinned vCPUs and 24 GB memory.

Source: SRC-003, https://www.joinbuilders.org/buildathon/tracks/shopping-sessions

## Candidate C — Builders / Mech Royale

Classification: VERIFIED FACT (VF)

- The product is a bot in a 16-way 3D mech battle royale.
- Scored matches are bot-only; the bot receives observations ten times per second and emits movement/aim/fire actions.
- The response budget is 50 ms per observation.
- Runtime limits shown include one CPU and 512 MB memory, with no network access.
- The baseline bot's score is stated as 1.15; the metric is mean placement points (`16 - place`), higher is better.
- Practice is 48 matches against 15 coordinated house bots; the final has qualifying and finalist rounds on new seeds.

Source: SRC-004, https://www.joinbuilders.org/buildathon/tracks/builders

## Schedule interpretation

The official homepage gives the submission close as November 22 at 11:00 AM ET and ceremony at 12:00 PM ET. The track pages say 11:00 AM EST. Conversion for November 22, 2026:

- 11:00 AM EST = 16:00 UTC
- 16:00 UTC = 21:30 IST

This is a direct timezone conversion, not a separately stated Indian deadline.

## Not concluded in P01

- No primary or backup track selected.
- No win probability estimated.
- No full competitor ranking or leaderboard interpretation made.
- No novel algorithm validated.
- No skill repository installed or audited.
- No starter kit downloaded, built or executed.
- No local proof-of-work run.
- No team registration or submission action.
