# P02 — Official Competition Intelligence: Executive Summary

- **Agent:** AGENT_01 — Independent Competition Selector & Strategic Analyst
- **Protocol:** P02, version 1.0
- **Evidence snapshot:** 2026-11-21, approximately 13:17 IST (web pages crawled on 2026-11-21)
- **Scope:** Official competition rules and technical specifications for RWX — Blast Radius, Databricks — Shopping Sessions, and Builders — Mech Royale. Machina — CAD De-ID remains excluded.
- **Status:** P02 text-source audit complete; binary starter packages and their embedded READMEs/schema/checkers remain uninspected.

## 1. Executive result

The official event homepage and the three track pages were opened. The three linked text specifications were also accessed:

1. RWX: `SCORING.md`.
2. Shopping Sessions: `rules.md`.
3. Mech Royale: `protocol.md`.

The official text requirements are sufficiently detailed to define the input/output contract, metric, baseline, runtime, submission mechanics, practice procedure and final evaluation for each candidate. The exact machine-readable schema/checker and starter README contents were not obtained because the referenced starter archives are ZIP/TAR.GZ binaries that the browsing retrieval path rejected; a container download attempt for the RWX archive also failed. These gaps are explicitly recorded rather than inferred.

## 2. Competition-wide verified rules

- Eligibility: any current student, at any school in any country; register with a school email. The exact email-verification mechanism is not stated on the page.
- Team: solo or up to two people; each person is on one team only.
- Remote: fully remote participation is expressly allowed; travel to Ohio State is not required to compete or win.
- Tracks: one team may enter as many tracks as it likes and can win more than one.
- Tools: any tools, including AI, unless a track page says otherwise. The three candidate pages also each expressly allow AI/any amount of AI.
- Code brought in: open-source libraries and code written before the weekend are allowed; if a track takes a repository, name them in its README.
- Public submission: each candidate asks for a public GitHub repository with a root-level Dockerfile.
- License: anything built in the hackathon must be released under MIT. Exact treatment of pre-existing proprietary components or incompatible third-party licenses is not elaborated.
- Deadline: submissions close **Sunday, 2026-11-22 at 11:00 AM ET**. Track pages call it 11:00 AM EST. On this date that is 16:00 UTC / 21:30 IST. The homepage separately states the closing ceremony is at 12:00 PM ET; that is not the submission cutoff.
- Prize: $5,000 to the winner of each track; second place receives nothing. The homepage says winners are paid online whether or not they are physically in the room. Payment timetable, payment rails, tax/withholding and verification details are not specified in the page text.
- General submission selection: choose the final entry before cutoff; if none is chosen, the best-scoring entry goes through. Each track defines its own final evaluation.
- Per-track submissions/hour: RWX initially 1/hour; Shopping Sessions 2/hour; Mech Royale 4/hour. A team can have one entry per track in the queue at a time, and every submission counts toward the hourly limit, including rejected submissions.

## 3. Track specifications — short form

| Dimension | RWX — Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| Product task | Given independent sqlglot patches, select tests and distribute among up to 8 workers | Convert messy clickstream CSVs into exact daily Parquet tables | Pilot one mech in a 16-player 3D battle royale using `mechfight/1` JSON lines |
| Score direction | Lower simulated CI seconds | Lower wall-clock seconds | Higher mean placement points |
| Starter baseline | 1,614.1 s | 172.00 s | 1.15 points |
| Practice input | 30 known sample commits locally; server practice inputs are not revealed in output | 1M public correctness dataset; hidden practice about 20M events | 48 matches vs 15 coordinated house bots |
| Final | Unseen commits, approximately 1.5× batch; top 5 rescored 5 times on an idle machine | About 60M new events; 3 timed runs; fastest 10 retimed 7 times alone | Top 32 qualify (16-mech matches); top 16 play 64-match series on new seeds |
| Runtime | 2 CPU, 4 GB, 3 min practice batch / 4.5 min final | 8 pinned vCPUs, 24 GB; 3-min final | 1 CPU, 512 MB; 50 ms per observation |
| Repository limit | 20 MB | 50 MB, no data checked in | 20 MB |
| Practice submissions | Initially 1/hour | 2/hour | 4/hour |
| Dominant risk | False negative adds 300 s; unseen patch generalization | Any incorrect output means no score; final timeout means no score | Deadline misses, weak policy generalization and competitive free-for-all variance |

## 4. P02 traceability and limitations

The detailed files in this directory contain:

- Competition-wide rules and unanswered items.
- Track-by-track technical specifications.
- Exact output schemas and key semantics.
- Scoring formulas, practice and final mechanics.
- Runtime, packaging and fairness restrictions.
- A cross-track matrix.
- Ambiguities, missing assets and disqualification risks.
- A requirement-to-source traceability CSV.

**Not inspected:** `blast-radius-sample.tar.gz`, `starter-pyspark.zip`, `starter-duckdb.zip`, `starter-polars.zip`, `dev-answer.zip`, `generator.zip`, and `mechfight-kit.tar.gz`. Their linked existence and purpose are documented by the respective official track pages. The Mech machine-readable JSON Schema and `check/check.py` are said to be inside the kit, not separately exposed as readable documents.

**No implementation, benchmark run, strategy recommendation or track selection was performed in P02.** Leaderboard entry counts are preserved only as volatile page-snapshot metadata for P03; their ranks and scores are not interpreted here.

## 5. Primary source register

See `01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv` and `10_SOURCE_TRACEABILITY.csv`. Most important source pages:

- Event homepage: https://www.joinbuilders.org/buildathon
- RWX page: https://www.joinbuilders.org/buildathon/tracks/blast-radius
- RWX scoring document: https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1
- Shopping Sessions page: https://www.joinbuilders.org/buildathon/tracks/shopping-sessions
- Shopping rules: https://www.joinbuilders.org/buildathon/tracks/shopping-sessions/files/rules.md?inline=1
- Mech Royale page: https://www.joinbuilders.org/buildathon/tracks/builders
- Mech protocol: https://www.joinbuilders.org/buildathon/tracks/builders/files/protocol.md?inline=1
