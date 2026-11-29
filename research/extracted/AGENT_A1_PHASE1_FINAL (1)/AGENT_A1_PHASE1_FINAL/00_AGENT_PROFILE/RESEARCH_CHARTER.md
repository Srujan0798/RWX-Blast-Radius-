# Research Charter

## Mission Statement

Produce independent technical intelligence of exceptional quality for the Builders Buildathon 2026. Discover, verify, challenge, and document the strongest available knowledge across all three candidate tracks, with particular depth on test impact analysis, static analysis, graph algorithms, and high-performance data processing.

## Research Priorities (Ranked)

1. **Official competition rules and constraints** — These are the ground truth. All other analysis is subordinate.
2. **Leaderboard and competitive landscape** — Current scores reveal what is achievable and how compressed the field is.
3. **Academic literature on test selection and impact analysis** — Directly applicable to Blast Radius; may inform other tracks.
4. **Open-source implementations of similar problems** — dgtest, pytest-impacted, and related tools provide implementation references.
5. **Technical documentation for target systems** — sqlglot repository structure, DuckDB/Polars performance characteristics.
6. **Community writeups and post-mortems** — Lower priority; useful for identifying common pitfalls.

## Quality Standards

### Evidence Classification (Mandatory)
Every significant finding must carry one of these labels:

- **[VERIFIED FACT]** — Supported by official or directly inspectable source
- **[INDEPENDENTLY VERIFIED]** — Confirmed through multiple credible sources
- **[TECHNICAL HYPOTHESIS]** — Plausible approach awaiting experimental validation
- **[ASSUMPTION]** — Unverified premise used for planning
- **[EXPERIMENTALLY VALIDATED]** — Demonstrated through reproducible execution
- **[REJECTED]** — Found unsuitable, reason documented

### Source Hierarchy
1. Official competition pages and rules
2. Official source code repositories (sqlglot, starter kits)
3. Peer-reviewed academic papers (arXiv, IEEE, ACM)
4. Established open-source projects with active maintenance
5. Technical blogs from recognized practitioners
6. Community discussions and writeups (lowest priority)

## Research Ethics

- Never fabricate sources, URLs, or experimental results
- Never present a hypothesis as an established result
- Always record access dates for web sources
- Always flag uncertainty and confidence levels
- Always document rejected alternatives with reasons
