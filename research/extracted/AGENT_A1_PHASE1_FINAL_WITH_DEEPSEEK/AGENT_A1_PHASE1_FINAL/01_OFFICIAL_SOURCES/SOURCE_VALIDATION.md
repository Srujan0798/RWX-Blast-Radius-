# Source validation — P01 and P02

## P02 retrieval snapshot

Access date: 2026-11-21. The following primary sources were opened successfully as readable text:

- https://www.joinbuilders.org/buildathon
- https://www.joinbuilders.org/buildathon/tracks/blast-radius
- https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1
- https://www.joinbuilders.org/buildathon/tracks/shopping-sessions
- https://www.joinbuilders.org/buildathon/tracks/shopping-sessions/files/rules.md?inline=1
- https://www.joinbuilders.org/buildathon/tracks/builders
- https://www.joinbuilders.org/buildathon/tracks/builders/files/protocol.md?inline=1

The three linked text specifications were read across their full line ranges: RWX `SCORING.md` (51 lines), Shopping `rules.md` (109 lines), and Mech `protocol.md` (393 lines). The pages were also revisited at the scoring, restriction and final-evaluation sections.

## Retrieval limitations

- RWX `blast-radius-sample.tar.gz` was listed as an official download but the browser fetcher rejected the gzip archive as unsupported. Direct container download was attempted and failed.
- Shopping starter bundles (`starter-pyspark.zip`, `starter-duckdb.zip`, `starter-polars.zip`), `dev-answer.zip` and `generator.zip` were listed but not downloaded; ZIP binary fetches were rejected.
- Mech `mechfight-kit.tar.gz` was listed but not downloaded; TAR.GZ fetch was rejected. The `mechfight.schema.json` and `check/check.py` are described as kit contents, not separate accessible text endpoints.
- The official status page is linked from the homepage but its direct page open failed in the current browser retrieval.

No starter README, archive-internal code, local checker, dataset or map file is claimed to have been inspected. P02 relies on the official human-readable rules and technical documents, and marks the binary omissions for Phase 2.

## Source authority and conflicts

- Official event homepage establishes competition-wide eligibility, remote participation, team and licensing rules, final cutoff and prize.
- Track pages establish track-specific scoring, runtime, packaging, practice and final mechanics.
- RWX `SCORING.md` supplies exact output validation/scoring arithmetic.
- Shopping `rules.md` takes precedence over any conflicting starter; organizer should be asked if that file is ambiguous.
- Mech `protocol.md` is the full written `mechfight/1` specification; machine-readable draft-07 schema is described in the inaccessible kit.

No material conflict in the submission cutoff was observed: homepage uses 11 AM ET, individual pages use 11 AM EST; on 2026-11-22 these resolve to 16:00 UTC / 21:30 IST. 12 PM ET refers to the closing ceremony.
