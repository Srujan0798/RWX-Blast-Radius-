# 15 — Experimental Decision Rules
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

These rules turn ledger rows (14) into decisions. **They are fixed before the experiments run**, so results cannot be read in a way that favours a preferred design. Changing a rule requires a new D-entry.

## 1. Evidence admissibility
| Rule | Statement |
| --- | --- |
| ER-1 | Only rows with `VALIDATION_STATUS ∈ {COMPLETED, PASS, FAIL}` and a working `REPRODUCTION_COMMAND` support a decision. `PLANNED`, `ILLUSTRATIVE` and `UNREPRODUCIBLE` rows support nothing. |
| ER-2 | The official score is the only ranking metric for whole systems. It is computed as in SCORING.md by ref_scorer, which itself must agree with `score.py` (AG2.6). Precision, recall and false-positive counts are diagnostics and never decide (D-68). |
| ER-3 | CPU, wall and memory are compared only between rows with the **same `ENV`**. Ship decisions on CPU use `x86-native-image` only. MacBook-emulated timings are never used for timing decisions (08 §2). |
| ER-4 | A comparison is valid only on the **same corpus snapshot** (`CORPUS_SHA`), the same `tests.json` and the same packer, unless the packer is the variable under test (06 §1). |
| ER-5 | A result on a corpus the rule author has seen is `DEV`. Only `HELD` results support safety claims. Each held batch is used once (03 §7). |
| ER-6 | The 30 samples are a smoke test. No decision may rest on S30 alone, except "the output is valid" and "0 misses on S30" (necessary, not sufficient). |
| ER-7 | Board results (`OFFICIAL_BOARD`) are recorded with their retrieval time and used only as a coarse end-to-end check. No differential probing (D-67). |

## 2. Safety rules
| Rule | Statement |
| --- | --- |
| ER-8 (D-69) | A rule may narrow selections below L1 only if held-out evidence shows M = 0 on n ≥ 30 commits in its stratum **and** every UA is covered by a DY scenario or a widening. Otherwise it widens to L1. |
| ER-9 | Any miss on any corpus blocks AG4. Fix it as a rule bug, an evidence gap or a design limit (03 §6). Add the regression test before the fix, then pass a **fresh** held batch. |
| ER-10 | A zero-miss result is reported with its rule-of-three bound (\(3/n\)), never as "safe" or "proven" (03 §4). |
| ER-11 | Formal safety is claimed only for properties with a proof basis: monotonicity of widening (04 §5), and T1 when bytecode equality holds and the source-read exclusion applies (P08 09 §3). Everything else is empirical. |
| ER-12 (D-72) | An empty or hunk-less patch is L3 (11 AD-02). |

## 3. Performance and complexity rules
| Rule | Statement |
| --- | --- |
| ER-13 (D-70) | A component stays only if removing it raises M, **or** M does not rise and Δtotal < −ε, where ε = max(1 s per 60 commits, 2σ of the run-to-run total). Ties go to the simpler system. |
| ER-14 | An implementation-level CPU change is accepted only if the PH-04 bootstrap 95% CI of ΔCPU excludes 0 **and** the stdout hash is unchanged. |
| ER-15 | Worker count is never fixed. It is chosen per commit by the k-sweep (E-P9-3: a fixed k is never better than the sweep, and k = 8 is never optimal on the measured families). Re-check on real candidate sets (SG-01). |
| ER-16 | A candidate beats the baseline only if X-16 (D-65) shows a paired 95% CI of Δtotal below 0 against CTRL-1 (run-all with best k), not just against CTRL-0. |

## 4. Architecture switching (P08 18 §5, unchanged; restated with the P09 IDs)
| Observation (ledger) | Action |
| --- | --- |
| X-02 / GN-01: primary 0 misses, backup 0 misses, primary cheaper (ER-16 style CI) | ship CPX-P |
| primary misses in stratum s, backup 0 | primary with backup behaviour for the rules of s |
| both miss in s | widen s to L1/L2 in both; investigate the evidence source (X-12, traces) |
| X-01 passes (0 false passes over ≥ 448 broken commits; ≤ 0.1 s/commit on amd64) | add XC-lite (K22). Note: 13 shows that n = 448 is likely out of reach in the window, so **XC-lite stays OFF by default** (UE-01). |
| X-04 / PH-01 CPU over the budget | profile; lazy decoding; then cut work |
| an official rules update | re-read SCORING.md and the track page; re-run the P08 14 compliance table |
| AG1–AG4 not passed for CPX-P by 2026-11-22T06:00Z | ship CPX-B; if CPX-B fails, ship the floor (run-all, best k) |

## 5. Ledger row kinds (the `ROW_KIND` column of 14)
- **TYPE / DEFINITION:** schema rows.
- **MEASURED_SANDBOX / MEASURED_X86 / MEASURED_MAC_EMUL:** real measurements, tagged by environment.
- **OFFICIAL_BOARD:** a value read from the leaderboard, with its retrieval time.
- **ILLUSTRATIVE:** placeholders only, never values.

## 6. Decisions recorded by P09 (also in DECISIONS.md)
- **D-65:** the experiment "total score vs starter on blind" is renamed X-16. P07 X-10 keeps "end-to-end determinism and limits".
- **D-66:** the product never emits empty workers. This is hygiene; the official rules drop empty workers.
- **D-67:** no differential probing of the practice board.
- **D-68:** ranking order is M on held, then the official total.
- **D-69 = ER-8**, **D-70 = ER-13**.
- **D-71:** the output ordering rules (10 §2).
- **D-72 = ER-12**.
- **D-73:** P09 gates are named AG1–AG7, distinct from the P08 G1–G3 milestones.
- **D-74:** XC-lite stays OFF by default; the X-01 evidence target is likely unreachable in the window (13).
- **D-75:** UE-06 erratum: sqlglot @ eb11aec has 0 `lru_cache`/`@cache` uses, so X-07 is the real detector.
- **New open item UE-17:** behaviour when `/data/tests.json` is missing or malformed (11 AD-26). It must be decided before AG2.
