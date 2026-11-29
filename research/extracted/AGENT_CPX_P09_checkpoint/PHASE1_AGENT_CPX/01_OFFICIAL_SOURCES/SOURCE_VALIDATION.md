# Source Validation

## Procedure applied in P01
1. Fetch every official page **with caching disabled**. In P01 a cached fetch returned stale content twice:
   - Shopping Sessions showed "Opens Fri 6:00 PM".
   - Mech Royale showed 78 teams and a cutoff phrased "Sun 11:00 AM EST".
   The live pages showed an open track, 206 teams and "Sun 4:00 PM UTC" (the same instant). **Rule: never trust a cached fetch of a live competition page.**
2. Download each official artefact directly from the track's `/files/` path and record its SHA-256 (register column `sha256_prefix`; full hashes in `snapshots/HASHES.txt`).
3. Keep verbatim snapshots of the rule files (`snapshots/`) so rule changes can be detected by diffing.
4. Cross-check derived numbers against official ones. Example: 1,614.1 s / 40.349 s per commit = 40.0, consistent with a 40-commit practice set (IR-004).

## Precedence
Official track page and its rule file > starter kit README > homepage summary > this protocol's summaries.
The protocol summaries already differ from the official pages in places (IR-003).

## Re-validation triggers
- Before every protocol from P02 onward, re-fetch the three track pages and diff them against `snapshots/`.
- Any announcement in the leaderboard chat (sign-in required, not accessible to me) must be relayed by the team.

## Known gaps
- Leaderboard chat and announcements need sign-in, which I do not have.
- The PySpark and Polars Shopping starters are not downloaded yet (planned for P02).
- I have not inspected play.joinbuilders.org.
