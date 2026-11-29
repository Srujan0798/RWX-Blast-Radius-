# 08 — RWX Blast Radius: Official Intelligence (P02) — Executive Summary

Agent CPX · P02 v1.0 · 2026-11-21 ~10:09 UTC · cutoff Sun 22 Nov 16:00 UTC (21:30 IST), about 29.8 h away.
Track selection is final (RWX Blast Radius only). Nothing in this folder builds the competition solution, modifies the starter or executes kit code.

## Ten findings that matter
1. **Exact score model (VERIFIED FACT, S-003):** per commit, max worker load in ms + 2000 ms × workers (0 if none), + 300 s per miss. Plus container CPU. Median of 3 runs, rounded half-up to 0.1 s. It is coded and tested in `tools/ref_scorer.py`: 26 checks, all pass, built from the text alone.
2. **One miss = 300 s,** more than double the current best practice total (131.5 s, team "67", 228 teams, S-002 at ~10:02 UTC). Zero misses on unseen change kinds decides the final (INFERENCE).
3. **Free capacity (INFERENCE, exact from the formula):** only the busiest worker's load is charged. Tests added to other workers up to that load, and the 94 tests with 0.000 s, cost nothing. The packer should be "fill to max load with the most likely extras", not "minimal set".
4. **Break-even thresholds:** a new worker is worth it if it removes > 0.667 % miss probability; each extra second on the busiest worker if it removes > 0.333 %.
5. **Heavy tests set the floor:** running everything costs at best 36.817 s per commit (`test_max_nodes` 28.817 s + 4 workers). Selecting a heavy test needs strong evidence.
6. **Failure = failure, error, timeout, or unimportable file;** subtests roll up to the parent. Import-breaking edits fail every test in the affected files. The labelling timeout value is **UNRESOLVED** (U-02); sqlglot sets none itself.
7. **Comment-only is not promised harmless.** All 3 sample comment commits break nothing, but a rule built from those labels would be a prohibited edit-kind table (06).
8. **Compliance boundary:** maps from the pinned commit (coverage, imports, fixtures, static structure) are allowed. Patch-keyed and edit-kind-keyed tables are prohibited. Pre-computed mutation tables and shipped trained models are **UNRESOLVED → treated as prohibited**. That corrects my own pre-P01 blueprint (D-08).
9. **Runtime:** 2 cores, 3 min per batch (4.5 min final, ~1.5× commits), read-only disk, 64 MB /tmp, user nobody. CPU is score: `import sqlglot` alone costs ~112 ms in my sandbox. Precomputed maps committed as files (≤ 20 MB) are the right build strategy.
10. **Final:** unseen commits including new kinds; top ≥ 5 rescored 5× on one idle machine; scores within 1 s of the best tie and the earliest submission wins. Submit the final candidate early and pick the final commit explicitly.

## Folder map
| File | Content |
| --- | --- |
| 01 | 39 numbered official requirements (RQ-01…RQ-39) |
| 02 | formulas, variables, 11 boundary cases, valid/invalid examples, sensitivity economics |
| 03 / 04 | input and output contracts, robust-parser cases, 11-point emit checklist |
| 05 | failure semantics, timeout/subtest/comment analysis, safe zero vs unsafe omission |
| 06 | allowed/prohibited table (A1–A7, P1–P5, G1–G3) and auditability |
| 07 | build/runtime limits and implications, measured CPU floor and tree sizes |
| 08 | final procedure, board snapshot, floor estimate, overfitting risks |
| 09 | requirement → obligation → verification → protocol |
| 10 | 13 unresolved questions + 9 technical questions for Phase 2 |
| 11 | RTS/TIA/scheduling/risk classes with citations; 7-mode and 30-skill relevance |
| 12 | P02 source register (official, academic, own experiments) |
| tools/ | `ref_scorer.py`, `test_ref_scorer.py`, `sensitivity.py`, `oracle_check.py` and their outputs, `cpu_floor.txt` |

## Evidence discipline
Facts quote official text. Every figure computed by me points to a script in `tools/` that reproduces it. Estimates (practice size ≈ 40, oracle ≈ 126 s practice / ≈ 189 s final) are labelled ESTIMATE/INFERENCE. No hidden answers were inferred. Practice-board rank is not treated as a final prediction.
