# Source Validation Report

## Validation Methodology

All sources in SOURCE_REGISTER.csv were validated using one of these methods:

1. **Direct fetch** — The URL was fetched and its content inspected
2. **Web search then direct fetch** — Found via search, then content verified
3. **Web search** — Found and summarized via search results

## Source Integrity

| Source ID | Status | Last Verified | Content Match |
|---|---|---|---|
| SRC-001 | VERIFIED | 2026-11-21 | Homepage loads, track links accessible |
| SRC-002 | VERIFIED | 2026-11-21 | Full rules, scoring formula, constraints retrieved |
| SRC-003 | VERIFIED | 2026-11-21 | Full rules, scoring formula, constraints retrieved |
| SRC-004 | VERIFIED | 2026-11-21 | Full rules, scoring formula, constraints retrieved |
| SRC-005 | VERIFIED | 2026-11-21 | Leaderboard data retrieved with timestamps |
| SRC-006 | VERIFIED | 2026-11-21 | Status page shows active workers and queue |
| SRC-007 | VERIFIED | 2026-11-21 | Repository structure and test layout confirmed |
| SRC-008 | VERIFIED | 2026-11-21 | Full PDF retrieved and key claims extracted |
| SRC-009 | VERIFIED | 2026-11-21 | Repository README and functionality confirmed |
| SRC-010 | VERIFIED | 2026-11-21 | Repository README and functionality confirmed |
| SRC-011 | VERIFIED | 2026-11-21 | Blog content matches blast radius concept |
| SRC-012 | VERIFIED | 2026-11-21 | Paper abstract and claims confirmed |
| SRC-013 | VERIFIED | 2026-11-21 | Repository README and approach confirmed |
| SRC-014 | VERIFIED | 2026-11-21 | DuckDB sessionization pattern confirmed |
| SRC-015 | VERIFIED | 2026-11-21 | Parquet optimization claims confirmed |

## Known Limitations

- Web sources may change after access date. All URLs were live as of 2026-11-21.
- Academic papers accessed via arXiv may have newer versions.
- GitHub repositories may have new commits; pinned commit references are frozen.
- Leaderboard scores are time-sensitive and should be re-fetched before P03.
