# 02 — System Context Diagram
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

```mermaid
flowchart LR
  TEAM([Team + dev agents A1-A7]) -->|develop, evaluate| DEVREPO[(private dev repo)]
  DEVREPO -->|export allowlist| SUB[(public GitHub submission repo, at most 20 MB)]
  GH[(github.com/tobymao/sqlglot @ eb11aec)] -->|clone at docker build| GRADERB[grader build: 4 cores, 8 GB, 10 min, network]
  PYPI[(Docker Hub: python:3.13-slim digest)] --> GRADERB
  SUB --> GRADERB
  GRADERB --> IMG[(image)]
  IMG --> GRADERR[grader run x3: 2 cores, 4 GB, no network, read-only, 3 min / 4.5 min final]
  HIDDEN[(hidden commits + tests.json)] -->|/data mounts| GRADERR
  GRADERR -->|stdout lines| SCORER[scorer: SCORING.md]
  SCORER -->|median of 3; top 5 re-scored 5x| BOARD[leaderboard]
  BOARD -->|read with UTC retrieval time| TEAM
```

| External actor | Interface | Facts [VF] |
| --- | --- | --- |
| Submission repo | public GitHub repo, `Dockerfile` at its top; repo + commit hash entered on the track page | S-174, S-186 |
| sqlglot upstream | clone at the pinned commit, during the build only | "sqlglot's own repository at the pinned commit" is an allowed download (S-186) |
| Base image | `python:3.13-slim@sha256:e48f59cd…` | kit Dockerfile (S-187) |
| Grader inputs | `/data/commits/*.patch`, `/data/tests.json` (may contain `skipped`) | SCORING.md (S-173), kit README (S-186) |
| Scorer | rejects the whole run on the first broken output rule; costs in rounded ms | SCORING.md (S-173) |
| Leaderboard | last read 2026-11-21 12:53:21Z: #1 130.8, 252 teams (E-P7-0). **Not re-read in P08.** | S-174/S-175 |

**Out of the system boundary:** the dev agent harness, models, skills, the corpus, the evaluation harness and dashboards (D-19, D-34). None of these is reachable from the image.
