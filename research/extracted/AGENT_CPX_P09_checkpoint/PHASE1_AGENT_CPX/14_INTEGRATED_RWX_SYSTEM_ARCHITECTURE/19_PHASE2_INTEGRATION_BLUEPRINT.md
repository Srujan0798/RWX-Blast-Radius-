# 19 — Phase 2 Integration Blueprint
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

This is the sequence Phase 2 follows. It does not contain the implementation (P08 §5). Task IDs refer to 17; experiment IDs to 13/13 (X-01..X-11) plus the new X-12..X-15 defined here.

## 1. Integration sequence
| Step | Gate condition to proceed | Owner |
| --- | --- | --- |
| 0. K00 repo bootstrap (two repos, 15) + K01 kit read-only copy in `vendor_kit/` (dev only) | repos exist; the boundary test skeleton passes | A1 / A7 |
| 1. K02 Dockerfile skeleton that prints run-all through M9 | image builds on linux/amd64 (buildx; local arm64 is not representative, R-31). Output passes M10 under the official flags. | A7 |
| 2. **K03 contract freeze** (07 + schema + error codes; hash recorded) | A2 review; `SCHEMA.sha256` committed | A1 |
| 3. Parallel lanes: A3 builders (K06, K08), A5 coverage (K07), A7 I/O (K04, K05), A4 packer (K14), A6 corpus (K15) | each lane's acceptance test (17 §2) | per lane |
| 4. K09 map pack + K10 M4 queries | X-14 schema/size/hash audit; repo ≤ 20 MB | A3 |
| 5. K11 → K12 → K13 (M3 → M5/M6 → M7) | unit + property tests; X-06 on the dev split | A4 |
| 6. K18 end-to-end in the image | X-15 output stress; runs on all 30 samples with no E-* codes | A7 |
| 7. K19 compliance + boundary tests | X-14 | A7 / A2 |
| 8. **G1** design review (Council + cross-family) | every finding is closed by a test or a rule | A2 |
| 9. K17 eval on dev; K21 CPU profile | X-02 (dev), X-04 | A6 / A5 |
| 10. **G2** practice submission (BACKUP is acceptable) | leaderboard read with the UTC time recorded; the score is recorded, not interpreted as a win | A1 |
| 11. X-02/X-09/X-10 on the **blind** split; decide primary vs backup (18 §5) | A6 runs; A4 has no access to the labels | A6 |
| 12. Optional K20 (N-2) / K22 (XC) only if their experiments pass and there is time | X-03 / X-01 | A4 / A5 |
| 13. **Freeze 2026-11-22T10:00Z** → K23 docs → **G3** → final tag + export | X-14 final; 14 C1–C13 all PASS | A1 / A2 |

## 2. Experiment order
Each experiment is ordered by what it unblocks.

| # | Exp | Question | Unblocks | Pass criterion (pre-registered) |
| --- | --- | --- | --- | --- |
| 1 | X-04 | runtime CPU on linux/amd64 under the kit Makefile flags (`--cpus 2 --memory 4096m --read-only --network none`), for 30 and 90 commits | the budget (12) | p95 analysis ≤ 0.2 s + 0.025 s × N. Otherwise profile. |
| 2 | X-08 | packer optimality vs brute force n ≤ 12 | M8 | exact parity; 0 superset anomalies |
| 3 | X-02 | per-rule safety on dev, then blind | primary/backup choice | 0 misses on the blind split; each stratum ≥ 10 commits, otherwise reported as underpowered |
| 4 | X-06 | T1 false `[]` | T1 | 0 false `[]` |
| 5 | X-12 (new) | coverage blind spots: tests whose measured coverage omits code they run (subprocess, multiprocessing, `exec`, C extensions) | R1 trust | every test with a suspected blind spot is listed in `flags`; injected edits in those regions are all caught (by widening) |
| 6 | X-13 (new) | M2 hunk applier vs `git apply` on all corpus commits | M2/M3 | byte-identical post-images; mismatches → E-PATCH → RUN_ALL |
| 7 | X-03 | N-2 heavy-test precision | K20 | ≥ 1 heavy test removed without misses |
| 8 | X-01 | XC fidelity | K22 | 0 false passes over ≥ 448 broken commits; ≤ 0.1 s/commit |
| 9 | X-07 | order-dependence detection | R1b flags | shuffled pass finds all deliberately order-dependent tests that were injected |
| 10 | X-09 | fallback share | M7 thresholds | RUN_ALL + L2 ≤ 20% of commits on blind |
| 11 | X-10 | total score vs starter on blind | ship decision | improvement reported with a CI; no claim of rank |
| 12 | X-14 (new) | acyclic imports, stdlib-only, boundary allowlist, schema/hash | export | 0 violations |
| 13 | X-15 (new) | output stress at 90 commits, ≥ 2,000,000-byte guard, determinism over 3 runs | M9/M10 | byte-identical outputs; guard triggers RUN_ALL lines correctly |

X-11 (unmapped tests) is covered by D-60: they are always included, so no experiment is needed unless their cost changes.

## 3. Integration rules
- **Never integrate two unvalidated modules at once.** Step 5 integrates M3 → M5 → M7 one at a time, each against fixtures from the previous module's golden outputs.
- **Golden files:** each module's output on the 30 samples is committed under `tests/golden/`. Changes need an A1 ticket.
- **Regression table:** `eval/regressions.csv`. One row per (commit, rule), recording selected cost and misses. No merge may add a miss.
- **Map rebuilds:** any change to the build pipeline rebuilds all maps, records the new manifest hash and re-runs X-02 dev.
- **Emergency path:** if any gate fails after 2026-11-22T06:00Z, submit the BACKUP. If the BACKUP fails, submit the floor (18 §4).

## 4. What Phase 2 must not do
- change the track;
- add dev infrastructure to the image;
- build patch→failure tables (S-174);
- tune on blind labels;
- claim rank;
- run the kit's `make sample` without A1's explicit decision (UE-16).
