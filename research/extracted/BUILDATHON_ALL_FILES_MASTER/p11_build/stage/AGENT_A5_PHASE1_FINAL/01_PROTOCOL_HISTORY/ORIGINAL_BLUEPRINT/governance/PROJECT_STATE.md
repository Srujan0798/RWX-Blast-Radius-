# PROJECT_STATE — RWX Blast Radius Sprint

**Version:** 1.0 · **Issued:** 2026-11-21 12:40 IST (07:10 UTC) · **Owner:** Strategic Architect
**Source of truth:** BLAST_RADIUS_Blueprint_and_Roadmap_v1.docx (parent folder)

## Sprint clock

| Anchor | Time |
|---|---|
| T0 (blueprint issued) | Sat 2026-11-21, 12:40 IST / 07:10 UTC |
| Final cutoff | **Sun 2026-11-22, 21:30 IST / 16:00 UTC (11:00 AM ET)** |
| Runway at T0 | 32 h 50 m |
| Current phase | **P0 Ignition — pending execution (first action: starter kit)** |
| Gates | G0 (T0+2h), G1 (T0+6h, GO/NO-GO), G2 (T0+22h), G3 (T0+28h, freeze) |

## Verified facts (official pages, retrieved 2026-11-21 07:04 UTC)

- Score per commit = busiest worker's test seconds + 2 s/worker (≤8); plus selector CPU seconds across batch; plus **300 s per commit with a missed failing test**; final = middle of 3 runs (top 5 rescored 5× at final).
- Runtime: no network, 2 cores, 4 GB, 3-min batch (4.5-min final), user nobody, read-only disk, 64 MB /tmp, ≤256 processes.
- Build: network OK, 4 cores, 8 GB, 10 min; running sqlglot tests to make coverage/import/fixture maps is explicitly allowed; committed maps make rebuilds instant.
- Practice: 30 commits **with the tests each breaks** + local scorer + working selector (starter kit).
- Final: ~45 unseen commits, incl. change types not in practice. Repo: public, Dockerfile at top, ≤20 MB, no submodules/LFS.
- Leaderboard at retrieval: 164 teams; baseline 1614.1 s; entries 24.7 / 160.2 / 185.6 / 216.4 s. Practice board carries no prize.
- Organizer warning: even comment-only changes are not guaranteed harmless.
- Forbidden: pre-computed answers keyed by patch; team-controlled downloads; code sharing.

## Open verifications

- OV-1 batch processing order (sequential vs parallel) → resolve in E1 via local scorer
- OV-2 tests.json exact schema / numbering semantics → resolve in P0
- OV-3 CPU-second accounting details → resolve in P1
- OV-4 final budget recompute (4.5 min / ~45 commits) → recompute before G3
- OV-5 final tie-break/rescore mechanics → read at submission time

## Decisions in force

- D-0001: Track locked to RWX Blast Radius (user directive + independent evidence).
- D-0002 (provisional until G1): architecture = H3 Tiered Budgeted Selector.
- D-0003: six-phase sprint schedule with hourly submission cadence.

## Next actions (in order — blueprint Section 13)

1. Download starter kit; unpack. 2. Run provided selector + local scorer; submit unchanged (bank tie-break). 3. linux/amd64 parity container; E0. 4. Ledgers live (this file set). 5. E1 ground-truth fixture. 6. E2 coverage map. 7. Selector v1 + E3. 8. Synthetic set + E4. 9. Gates G2/G3 reviews. 10. Final submission by Sun 19:30 IST.

## Boss-protocol integration slots

- B1 team/agents roster → Section 9 role table (empty, awaiting material)
- B2 boss protocols → ledger overrides (empty)
- B3 boss plans/timeline → Phase table reconciliation (empty)

Merge precedence on conflict: verified official rules > correctness-first > speed > everything else.
