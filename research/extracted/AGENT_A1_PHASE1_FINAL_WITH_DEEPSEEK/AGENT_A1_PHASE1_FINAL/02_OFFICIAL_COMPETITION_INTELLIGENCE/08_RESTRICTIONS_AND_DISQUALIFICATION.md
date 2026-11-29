# Restrictions, fairness and disqualification risks

## Event-wide

- Current-student eligibility and school email required.
- One team per person; up to two members per team.
- Code built during hackathon must be MIT-licensed.
- Public repository requirements apply to all three candidates.
- Pre-existing code and open-source libraries are permitted; identify them in README when track requires repository.
- Every track entry counts toward hourly submission quota, including rejected submissions; one in-flight entry per team per track.
- Preserve submitted commits and public repo until result publication.
- Final chosen commit must remain fetchable and rebuildable.

## RWX-specific

| Rule | Risk |
|---|---|
| No table mapping exact patch or edit kind to failing tests | Prohibited answer memorization; top entries are reviewed |
| Static maps from pinned baseline are allowed (coverage, imports, fixtures) | Do not confuse baseline-derived characterization with answer lookup |
| Only allowed build download sources and pinned sqlglot commit | Team-controlled web endpoint or mutable/unpinned download could fail final rebuild |
| Runtime has no network | No runtime model/API dependency |
| Exact JSON output and every commit covered | Any malformed/missing line rejects run |
| No test duplicates; max 8 active workers | Invalid output rejects run |
| Public repo <=20MB; submodules/LFS not fetched | Required dependencies/maps must be present as plain files or correctly cloned during build |
| No code sharing between teams; duplicate repo/commit/archive can disqualify later team | Maintain unique team-owned repository and authorship provenance |
| Final has unseen change kinds | Sample lookup/generalization failure |

## Shopping Sessions-specific

| Rule | Risk |
|---|---|
| `rules.md` takes precedence over starter if conflict | Starter implementation/README may be wrong or incomplete |
| Exact two-table output; no wrong values/extra columns | Any mismatch stops scoring |
| All CSV partitions must be read; file counts vary | Hard-coded number/order of input files fails |
| Strict CSV and time parsing | CRLF, whitespace, Unicode digits, malformed quoting and timezone edges can silently alter results |
| Dedup-before-validation for events | Correct event record may be discarded if processing order is wrong; invalid earliest copy not rescued |
| Transitive ID links; byte-wise minimum canonical ID | Pairwise mapping / normalized strings wrong |
| Session and attribution boundaries exact | Exactly 30min and 7-day boundaries, UTC date and click tie-breaks matter |
| Public repo <=50MB; no data checked in | Do not include datasets in repository |
| Offline run; disk and memory caps | Runtime downloads or excess scratch/output fail |
| Final any run >3min => no final score | Need strong performance margin; practice timing noisy |

## Mech Royale-specific

| Rule | Risk |
|---|---|
| `mechfight/1` JSON lines; schema-valid action; echo tick | Bad lines ignored / checker rejection |
| 50ms per observation, 20s ready budget | Late responses skip action; >2% late fails conformance check |
| 1 CPU / 512MB / 128 processes/threads | Unbounded compute or heavy runtime model impossible |
| Offline runtime, readonly filesystem except `/tmp` | No online inference or writing persistent files |
| linux/amd64; 20MB public repo | Build portability and packaging failure |
| Checker is not a simulation | Conformance pass says nothing about strategic score |
| Crash/non-response during match is scored as sitting target | Avoid crash loops and latency spikes |
| Fixed hidden practice seeds and new final seeds | Memorizing practice outcomes not robust |
| Team repo must stay public; build must pass for qualification | Entry can forfeit qualification seat if it cannot be fetched/built |

## Cross-cutting disqualification / zero-score risks

1. Missing public repository or deleted submitted commit before results.
2. Root Dockerfile absent or image cannot rebuild on linux/amd64.
3. MIT licensing not satisfied for hackathon-built material.
4. Team membership/code-sharing rule violated.
5. Network/API dependency at runtime.
6. Track-specific output/schema/runtime violation.
7. Use of prohibited RWX patch-answer lookup.
8. Unverified assumptions substituted for inaccessible official schema/checker materials.
