# FIELD ANALYSIS — COMPETITIVE INTELLIGENCE (VERIFIED SNAPSHOT-BASED)

**Status: RECOVERED AND VERIFIED.** During P03, the complete official standings for the RWX
track were captured from official endpoints (three polls, 2026-11-21T09:41–09:52Z) with raw
evidence (HTML + JSON) preserved in this archive under
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/01_OFFICIAL_SOURCES/snapshots/` and analyzed in
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/09_RWX_COMPETITIVE_INTELLIGENCE/`. The headline facts
below are VERIFIED observations of the practice board at capture time; the board is
time-varying and the final board is not yet published.

## 1. Capture facts (from the snapshot dossier)

| Item | Value |
| --- | --- |
| Population | **225 teams** on the RWX practice board (complete ranking, rank 1→225) |
| Best (practice) | **131.5 s** — team `67` (scored 09:26:55Z, minutes before capture) |
| Top five | 131.5 / 136.1 / 138.1 / 144.9 / 151.5 |
| Rank 10 | 158.0 s |
| Median (n=225) | **225.4 s** (mean 435.5, stdev 521.2) |
| Distribution | Q1 187.3 / Q3 482.7; max 4,594.3 — long right tail |
| Below baseline 1,614.1 | **218 of 225 (96.9%)** beat the starter baseline |
| Frontier thickness | within 5/10/20% of best: **2 / 3 / 9 teams** |
| Invalid submissions | ops stream showed fleet-wide 18–20 rejections/h; RWX `rejected_1h` 2–5 |

Ordering semantics: rows carry explicit `rank`, monotonic with score ascending (lower wins);
display order must never be trusted — re-derive from `score`. The public page truncates to
top-50; the `standings/blast-radius` endpoint returns the complete ranking.

## 2. Strategic read (INFERENCE from verified numbers)

1. **The frontier is selection-limited, not scheduling-limited.** Select-all floor is
   ≈ 36.817 s/commit → ≈ 1,473 s over a 40-commit batch — barely below the 1,614.1 baseline,
   yet 96.9% of the field beats the baseline and the best is 131.5 s. Therefore top teams are
   selecting aggressively (the test-level oracle estimate ≈ 125.8 s/40 shows the best team
   already operates near the oracle floor + CPU).
2. **The competitive differentiators** (matching the P07/P10 analysis): zero misses, intra-file
   precision (~216 s/40 potential), CPU thrift, and variance control (median-of-3).
3. **Missing = catastrophic**: one miss (+300 s) drops a frontier team out of the top band
   instantly — the field's Q3 (482.7 s) is consistent with many teams paying avoidable
   penalties.
4. **Finals reset the board**: practice carries no prize; finals include unseen kinds; top-5
   are re-scored 5 runs. Practice rank ≠ final rank; the anti-overfit protocol is the real
   final-round defense.

## 3. Phase 2 observation plan

1. Re-poll the standings endpoint at Phase 2 start (and before each submission); store dated
   snapshots in this folder; re-derive ordering from `score` only.
2. Track the frontier's thickness (within-5% count) — it indicates how much margin remains.
3. Submit early: ties rank the earlier submission first; the final rebuilds every image after
   the cutoff, so the entered commit must be reproducible.

## 4. What we do not claim

- No claim about other teams' methods (only public scores observed).
- No claim about our own rank (no submission existed at Phase 1 close).
- Practice counts (225) are as-of-capture; they will drift.
