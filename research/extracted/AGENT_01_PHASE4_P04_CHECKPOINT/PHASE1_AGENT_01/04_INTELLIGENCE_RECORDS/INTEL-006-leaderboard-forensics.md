# INTEL-006 — Leaderboard and competitor forensics

**Class:** VERIFIED FACT (retrieval time-stamped)
**Seats:** AGENT_01
**Sources:** SRC-002, SRC-003, SRC-004, SRC-005

**Retrieval time: 2026-11-21 06:49 UTC.** The track pages were fetched at
06:12 UTC. A web-search snapshot reported **77 / 67 / 75** teams; the live
pages report **162 / 163 / 168**. **The live pages win; the snapshot is
stale.** Both are recorded because the discrepancy is exactly the kind of
thing that propagates into a wrong plan.

**Only the top 50 of each board is published.** Every statement about the
field is restricted to that, plus the published team counts.

## Track A — 162 teams, leader 149.7 s

| Rank | Team | Score | Δ vs #1 |
|---|---|---|---|
| 1 | fortnite pirate token | **149.7 s** | — |
| 2 | 67 | 151.8 s | +1.4 % |
| 3 | SophiaOmri | 153.7 s | +2.7 % |
| 4 | 1212 | 160.2 s | +7.0 % |
| 5 | ND | 163.7 s | +9.4 % |
| 10 | Undertaker | 168.2 s | +12.4 % |
| 50 (published) | QUYEAN | 203.6 s | +36 % |

- Teams within 5 % / 10 % / 20 % of the leader: **3 / 5 / 21** of the 50 published.
- **The field is dense.** One bad patch move costs more than a 20 % improvement buys.
- The 1-second band does not engage today (#1 and #2 are 2.1 s apart) but on
  60 unseen commits a 1 s gap is a coin flip — and then the earlier submission wins.

## Track B — 163 teams, leader 0.63 s

| Rank | Team | Score | Rank | Team | Score |
|---|---|---|---|---|---|
| 1 | Tark305 | **0.63 s** | 6 | ND | 0.70 s |
| 2 | Mahalas | 0.63 s | 7 | Wix | 0.71 s |
| 3 | Unlimited PTO | 0.65 s | 8 | Tyke | 0.73 s |
| 4 | Sher-E-Umiam | 0.66 s | 9 | VibDiv | 0.78 s |
| 5 | Euphoria | 0.70 s | 10 | Hachimi | 0.78 s |

- Within 5 % / 10 % / 20 % of the leader: **4 / 4 / 8** — a *thin* elite, the
  opposite shape to Track A.
- Published spread 0.63 → 1.17 s (86 %).
- **Scale question, unresolved.** The rules describe a hidden ~20 M-event run,
  but 0.63 s at 20 M implies 2.9 GB/s, which DuckDB's CSV reader alone cannot
  reach. Our reading — that the published number is at the small end of the
  scale — is a **TECHNICAL HYPOTHESIS**, not a disclosure. **P03 must settle
  it by timing our own pipeline at both scales.**

## Track C — 168 teams, leader 5.58 points

| Rank | Team | Points | Rank | Team | Points |
|---|---|---|---|---|---|
| 1 | A-bot LLC | **5.58** | 6 | tigerbyte | 5.33 |
| 2 | scorpion | 5.58 | 7 | giddygiddyboy | 5.31 |
| 3 | AT | 5.52 | 8 | BobBuildIt | 5.27 |
| 4 | 2696 | 5.42 | 9 | kyoto-max | 5.25 |
| 5 | TigerTown27 | 5.42 | 10 | Huss Huss Husss | 5.23 |

- Within 5 % / 10 % / 20 % of the leader: **50 / 50 / 50** — the board is
  *uniformly* compressed. Combined with the 48-match noise floor, **the
  published ranking is mostly noise.**

## Cross-track overlap — the tracks reward different skills

23 teams appear in the top 50 of more than one board, and the overlap is
shallow:

| Team | Blast Radius | Shopping Sessions | Mech Royale |
|---|---|---|---|
| **fortnite pirate token** | **#1 (149.7 s)** | #37 (1.09 s) | — |
| **Tark305** | #17 (177.6 s) | **#1 (0.63 s)** | #49 (4.31) |
| ND | #5 (163.7 s) | #6 (0.70 s) | — |
| Larp | #7 (165.5 s) | #17 (0.84 s) | — |
| 1212 | #4 (160.2 s) | #20 (0.89 s) | — |
| AT | #27 (184.8 s) | #24 (0.96 s) | #3 (5.52) |

**Reading:** the single best Blast Radius team is 37th in Shopping Sessions;
the single best Shopping Sessions team is 17th in Blast Radius. There is no
"strong team" shortcut across tracks — and since one team may enter as many
tracks as it likes, **nobody is contesting us on two fronts**. We face 162
specialists, not 162 generalists.

## What the board does *not* tell us

- **It does not reveal misses.** The rules say a score comes with *"how many
  commits missed, never which."* So a team at 149.7 s may have zero misses
  and a mediocre selector, or no misses because it selects everything
  relevant. **A score below ~350 s is evidence of zero misses**; that is the
  only inference the board supports.
- **It does not reveal the commit count** (INTEL-002 derives it).
- **It does not reveal the final.** *"Only the final counts."*
