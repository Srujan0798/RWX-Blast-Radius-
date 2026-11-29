# P02 Executive Summary — Official Competition Intelligence

- **Protocol:** P02 (v1.0) | **Timestamp:** `2026-11-21T13:17:31+05:30` | **Agent:** `AGENT_01`
- **Track Status:** All three candidates (`RWX — Blast Radius`, `Databricks — Shopping Sessions`, `Builders — Mech Royale`) remain **OPEN** pending P03–P11. No winning track is selected in P02.

## Key Verified Findings
1. **Competition-Wide (`VERIFIED FACT`, `SRC-01`):** Open to current students globally (school email required); solo or 2-person teams; one team per person; multi-track entry allowed; remote participation permitted; any AI/tools allowed; **MIT License** mandatory; cutoff is **Nov 22, 2026 at 11:00 AM ET (`16:00 UTC` / `21:30 IST` / `08:00 AM PST`)**; $5,000 winner-take-all per track.
2. **RWX — Blast Radius (`VERIFIED FACT`, `SRC-02`):** `sqlglot` pinned at `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`; 2 CPUs / 4 GB RAM / offline / 8 workers max / 300 s miss penalty; 1 sub/hr; 20 MB repo; final uses unseen commits including new edit types.
3. **Databricks — Shopping Sessions (`VERIFIED FACT`, `SRC-03`):** 8 pinned vCPUs / 24 GB RAM / no swap / offline / `/scratch`+`/output` <= 50 GB; 3-minute hard cap on ~60M final events; exact output correctness required; 2 subs/hr; 50 MB repo.
4. **Builders — Mech Royale (`VERIFIED FACT`, `SRC-04`):** 1 CPU / 512 MB RAM / offline / 50 ms per-tick deadline (10 Hz); placement scoring `mean(16 - place)` across 48 practice matches vs 15 coordinated house bots; 4 subs/hr; 20 MB repo; final is 16-qualifying + 64-match 16-bot FFA series.

## Critical Unresolved Material (`UNRESOLVED`)
- The inline spec files (`SCORING.md?inline=1`, `rules.md?inline=1`, `protocol.md?inline=1`) and downloadable starter archives (`blast-radius-sample.tar.gz`, `starter-*.zip`, `generator.zip`, `dev-answer.zip`, `mechfight-kit.tar.gz`) returned HTTP/access blocks in this cloud sandbox (`SRC-06`–`SRC-12`). Their internal schemas (CSV column names, F1/F2/F3 timestamp formats, exact `mechfight/1` JSON fields, and `check/check.py` assertions) are **explicitly marked UNRESOLVED** and must be inspected locally on the user's MacBook Pro before implementation.
