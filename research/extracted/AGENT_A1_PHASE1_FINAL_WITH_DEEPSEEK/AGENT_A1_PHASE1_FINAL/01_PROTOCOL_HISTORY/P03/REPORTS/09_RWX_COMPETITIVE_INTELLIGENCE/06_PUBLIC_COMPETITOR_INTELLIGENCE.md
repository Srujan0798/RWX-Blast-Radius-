# P03 — Public Competitor Intelligence

## Search scope

Public sources examined:
- Official RWX track page and its public chat excerpt.
- Official leaderboard summary.
- Public search for exact Builders Buildathon / RWX / Blast Radius GitHub or technical write-ups.

No private repository, private account, restricted channel or authentication boundary was accessed.

## Publicly visible competitor statements (unverified self-reports)

The official challenge page includes a public chat excerpt. Among the messages visible at retrieval:

- A participant said they were using Grok and Muse.
- Another message recommended Claude Fable for reaching the top ten.
- A participant who said "im 67" described supervising Claude/Fable with Opus 5.5 for Blast Radius, using other model combinations for the other tracks, working with UltraCode/code mode, and using Vast.ai because of internet speed.
- The same public discussion included mentions of high-effort models and subagents.

**Evidence classification:** PUBLICLY DOCUMENTED SELF-REPORT, not independently verified. The chat does not provide a verifiable mapping from the speaker to a particular leaderboard entry, does not reveal their submitted source code, and does not establish their actual algorithm or score decomposition. The statement that the speaker is team `67` is not independently linked to the displayed team record.

## What can and cannot be inferred

Can infer:
- At least some participants publicly discuss multi-model development, human supervision, subagents and remote compute.
- Multi-model orchestration alone is not a unique or sufficient competitive differentiator.
- Some participants perceive network/repository transfer speed as an engineering friction.

Cannot infer:
- That any named team uses a particular AST, coverage, dependency graph, program slicing, or test-selection algorithm.
- That the participant's claimed model stack produced the displayed score.
- That a high-end GPU is necessary for the scored product. The official runtime is CPU/RAM-constrained and does not permit runtime network access.
- That the mentioned remote VPS was used for the competition build or score run in a specific way.

## Public repository / write-up search

Exact web searches for public GitHub repositories or technical write-ups tied to this specific Builders Buildathon RWX track did not surface a repository that could be verified as belonging to one of the current leaderboard entries. Search results included unrelated uses of "blast radius", other competitions and generic dependency-graph projects. Those were excluded from competitor claims.

This is a search limitation, not proof that no public competitor repositories exist.

## Competitive implication

The nine-part development architecture can improve research throughput and implementation quality, but rivals also discuss sophisticated model stacks. The submission must win through measurable product properties: low miss count on unseen patches, lower worker makespan, minimal worker overhead, low container CPU time, deterministic execution, and compliant reproducibility.
