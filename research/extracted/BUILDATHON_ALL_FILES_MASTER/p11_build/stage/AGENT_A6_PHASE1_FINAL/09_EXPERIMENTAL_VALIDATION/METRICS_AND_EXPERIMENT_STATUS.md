# METRICS AND PLANNED EXPERIMENTS — STATUS: NONE BENCHMARKED (KIT ARITHMETIC ONLY)

Metric definitions: `BENCHMARK_METHODOLOGY.md` §M2 and `02_.../SCORING_MODEL.md`. Targets are
proposed until measured. The original dossier's full experiment catalogue (120-experiment
plan; P10 added E-120..E-155) is preserved in `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/15_RWX_EXPERIMENTAL_VALIDATION/`
and `16_RWX_ADVERSARIAL_AND_RED_TEAM/12_ADVERSARIAL_EXPERIMENTS.md` — authoritative and
inherited; the table below is the P11 execution priority view.

## Kit-verified anchors (VERIFIED ARITHMETIC — the yardsticks every experiment quotes)

| Anchor | Value |
| --- | --- |
| Suite | 1,620 tests; 103.047 s; 58 files; max test 28.817 s |
| Full-suite costs | W=1 105.047 / W=2 55.524 / W=3 40.349 / **W=4 36.817 (best)** / W=8 44.817 s per commit |
| Starter baseline | 40.349 s/commit × 40 = 1,613.96 ≈ board 1,614.1 (practice ≈ 40 commits) |
| Test-level oracle | 94.4 s/30 → ~125.8 s/40 |
| File-granularity oracle | 256.5 s/30 → ~342 s/40 (intra-file precision ≈ 216 s/40) |
| Sample facts | 30 commits; kinds code 16/fixture 8/multi 3/comment 3; 12 zero-fail; 73 failing slots |
| LPT exactness | false (counterexample; gaps ≤ 2,000 ms/commit; ≈18.4 s/40 upper bound) |
| Empty-plan gate | corrected band θ0 0.33–1.67%; default OFF |
| Board frontier | best 131.5 s; median 225.4 s; 225 teams (09:41–09:52Z snapshot) |

## Execution priority (Phase 2)

| Order | Experiment | Purpose | Acceptance | Status |
| --- | --- | --- | --- | --- |
| 1 | E0 baseline via kit | run starter selector in Docker (amd64) + score.py; confirm simulated ≈ 40.349×N; measure CPU | matches [KIT] anchors; replica ≡ score.py | PLANNED (executable immediately) |
| 2 | E0b SENTINEL+PIVOT floor | three-enumerated-maps union plan, scored | zero misses; score ≪ 1,614.1; above file-oracle estimate | PLANNED |
| 3 | E4 calibration (wall+L1b) | tier sweep under leave-one-kind-out | zero misses all folds; savings vs E0b | PLANNED |
| 4 | E-142/E-143 scheduler | exact-vs-search gap decomposition; CPU cost | gap ≈ [KIT] bounds; CPU < 5 ms/commit | PLANNED |
| 5 | E7/E-149 robustness fuzz | unseen-kind survival + renumbering join | zero misses; no unknown_test | PLANNED |
| 6 | E8/E-79 CPU audit | runtime CPU attribution | ≤ budget; wall ≤ 3 min with margin | PLANNED |
| 7 | E-12/E-14 precision earn-in | function-granularity L2 decision | ≥15% duration-weighted skipping AND zero corpus misses | PLANNED (gate for LANCe/L2-function) |
| 8 | E-08 lineage re-run | θ0 recalibration with corrected C_def | gate ON with margin or stays OFF | PLANNED |

Full 36-adversarial-experiment register: see original dossier (authoritative). Nothing above
has been executed; no benchmark result exists anywhere in this package.
