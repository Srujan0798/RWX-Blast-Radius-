# 12 — Final Acceptance Gates AG1–AG7 (Stage L; the brief's GATE 1–7)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Gate rules:**
- A gate is **PASS** only when every criterion has a ledger row (14) with `VALIDATION_STATUS = PASS`, on the stated `ENV`, for the candidate's tagged commit and image digest.
- Any change to `product/` or `maps/` after a gate passes reopens AG2–AG6 for the new tag. Docs-only changes reopen AG7 only.
- **Gate order:** AG1 → AG2 → AG3 → AG4 → AG5 → AG6 → AG7. A later gate cannot pass while an earlier one fails.
- **The BACKUP (CPX-B) and the floor (run-all, best k) are gated too:** AG1–AG3 and AG7 for each. The floor's AG4 holds by construction (all tests), but must still be shown on S30.

**Relation to the P08 gates:**
- P08 19 defined G1 to G3 as **integration milestones**: G1 = harness and maps, G2 = selection, G3 = final.
- The G1–G7 here are **acceptance gates**. The P08 milestone names are kept; P09 gates are cited as "AG1–AG7" wherever both could be confused (D-73).

## AG1 — Environment
| # | Criterion | Measurement | Threshold | ENV |
| --- | --- | --- | --- | --- |
| 1.1 | the image builds from a fresh clone | `docker build --platform linux/amd64 --no-cache` | exit 0; ≤ 8 min wall (official 10 min) on a 4-core x86 runner | x86-native-image |
| 1.2 | only allowed downloads during the build | build log + a network audit (pip index URL, git remote) | only PyPI / Docker Hub / sqlglot at the pinned commit (README rules) | build log |
| 1.3 | sqlglot checkout is the pinned commit | `git rev-parse HEAD` in the build = `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`; tree hash check | equal | build log |
| 1.4 | runs as `nobody` with the official flags | `make`-equivalent `RUN_FLAGS` (`--user 65534:65534 --read-only --network none --cpus 2 --memory 4096m --pids-limit 256 --tmpfs /tmp:size=64m`) | exit 0; valid stdout | both |
| 1.5 | every file the product reads is readable by `nobody` | `find /app -type f ! -perm -o=r` | 0 files | both |
| 1.6 | no network needed at run time | covered by `--network none` in 1.4 | — | — |
| 1.7 | repository limits | `du -sb` of a fresh clone without `.git`; `git count-objects -vH`; no submodules / LFS | ≤ 20 MB (README); 0 submodules; 0 LFS pointers | any |
| 1.8 | `/tmp` and pids | harness `du /tmp`, cgroup `pids.peak` | < 64 MB; < 256 | x86-native-image |

## AG2 — Contract
| # | Criterion | Measurement | Threshold |
| --- | --- | --- | --- |
| 2.1 | input contract | B1/B2 suites (02) | 100% pass |
| 2.2 | output contract | B3 suite + ref_scorer and the kit `score.py` on every produced stdout | 0 rejects |
| 2.3 | serialization | B3 byte checks: UTF-8, no BOM, one line per commit, `\n` endings, ints only | 100% |
| 2.4 | no invalid worker assignments | per line: ≤ 8 non-empty workers; no repeated test; all numbers in the catalog | 0 violations over S30 + SYN-dev + AD-13/16 |
| 2.5 | robustness | B4 suite + AD-01, AD-17, AD-18, AD-23..AD-25 | 100% pass |
| 2.6 | ref_scorer = score.py | E-P9-2 corpus + all produced outputs, both scorers | identical verdicts and identical simulated ms; the 4,301-digit case documented |
| 2.7 | stdout size | 90-commit run-all stress (X-15) | < 2,000,000 B (UE-10 conservative reading) |

## AG3 — Correctness
| # | Criterion | Measurement | Threshold |
| --- | --- | --- | --- |
| 3.1 | official fixtures pass | `make sample` equivalent on S30 (after UE-16 is lifted) | valid; misses = 0 |
| 3.2 | sample behaves as expected | S30 simulated between the oracle (94.351 s) and the run-all best-k cost (1,104.5 s = 30 × 36.817 s) | oracle ≤ value ≤ run-all; a value < oracle → scorer bug |
| 3.3 | ref_scorer reproduces the official S30 number | ref_scorer vs `score.py` on the same output | equal to the ms |
| 3.4 | determinism | DT-01 (5 runs) | 1 distinct stdout hash |
| 3.5 | no hidden assumptions | every assumption in P08 20 (UE-01..UE-17) has a status: decided with evidence, or a conservative default that is tested | 0 rows without a status |
| 3.6 | regression suite | every past miss has a regression test | 100% pass |

## AG4 — Safety
| # | Criterion | Measurement | Threshold |
| --- | --- | --- | --- |
| 4.1 | no known misses in evaluated cases | S30 + SYN-dev + SYN-held + AD | M = 0 on every corpus; any miss blocks the gate until it is fixed **and** a fresh held batch passes |
| 4.2 | strata are powered | n per stratum on SYN-held | ≥ 30, or the stratum's rules are widened to L1 (D-69) |
| 4.3 | uncertainty is conservative | M7 tier audit: every T4 or unknown → L1/L2/L3; no `[]` without the T1 proof | 0 violations |
| 4.4 | fallback validated | AD-01, 02, 03, 07, 09, 11, 17, 18, 20 | 100% pass |
| 4.5 | monotonicity | 04 §5: widening a selection never removes a test | 0 violations |
| 4.6 | safety case complete | 04 §4 table filled; every UA has a DY scenario or a widening | 0 open UA rows |

## AG5 — Performance
| # | Criterion | Measurement | Threshold | ENV |
| --- | --- | --- | --- | --- |
| 5.1 | CPU measured | PH-01, ≥ 5 runs, cgroup `cpu.stat` | median ≤ 0.2 s + 0.025 s × N | **x86-native-image only** |
| 5.2 | memory | PH-03 | peak ≤ 512 MB (budget) < 4 GB (official) | x86-native-image |
| 5.3 | deadline | PH-05; 90-commit batch | wall ≤ 60 s (official 270 s final) | x86-native-image |
| 5.4 | simulated beats the baseline | X-16 (D-65): candidate vs CTRL-0 and CTRL-1 on SYN-held, paired per commit | total(candidate) < total(CTRL-1) with a 95% paired bootstrap CI below 0, **and** AG4 passes | x86 for CPU; any ENV for simulated |
| 5.5 | each kept optimisation shows a gain | D-70 ablation rows | all kept components pass D-70 | as in 06 |

## AG6 — Generalization
| # | Criterion | Measurement | Threshold |
| --- | --- | --- | --- |
| 6.1 | structural holdout passes | GN-01 | M = 0 per GC stratum |
| 6.2 | no prohibited lookup tables | X-14 scan of `product/` and `maps/` for commit ids, patch hashes, mutant ids, kind→test keys; a code review by a second agent (A2) | 0 findings |
| 6.3 | many change types handled | GC strata with ≥ 30 held mutants | ≥ 10 of the 16 GC strata powered; the others are listed as underpowered with their rules widened |
| 6.4 | no leakage | GN-03 | held ≤ dev + noise |
| 6.5 | fallback share | X-09 / GN-05 | RUN_ALL + L2 ≤ 20% (competitiveness; not safety) |

## AG7 — Final submission
| # | Criterion | Measurement | Threshold |
| --- | --- | --- | --- |
| 7.1 | conformance on the final commit | AG1–AG6 rows exist for exactly the submitted commit hash and image digest | all PASS |
| 7.2 | MIT license | `LICENSE` file with the MIT text at the repo root | present (programme rule RQ-36, S-001) |
| 7.3 | attribution | README names reused code and ideas (NameRTS paper, coverage.py, testmon/Ekstazi ideas, the kit starter) with URLs (D-26) | every item in the P08 14 compliance list present |
| 7.4 | public repository | `git ls-remote https://github.com/<team>/<repo>` without credentials; `Dockerfile` at the top | reachable; the commit exists |
| 7.5 | own repository | not a fork of another team's repo; unique commit (README rule) | confirmed by the team |
| 7.6 | the selected implementation is submitted | the commit hash on the track page = the AG-gated tag; the chosen variant (CPX-P or CPX-B) recorded with its gate rows | equal |
| 7.7 | no dev infrastructure ships | D-34 boundary test | 0 dev-layer files in the tree |
| 7.8 | eligibility | team ≤ 2, current students (RQ-36) | the user confirms (OPEN; not ours to verify) |
