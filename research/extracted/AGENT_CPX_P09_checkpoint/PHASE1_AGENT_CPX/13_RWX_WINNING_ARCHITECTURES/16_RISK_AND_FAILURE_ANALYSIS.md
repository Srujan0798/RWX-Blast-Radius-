# 16 — Risk and Failure Analysis (P07 v1.0)

New risks are added to the root RISKS.md as R-47 to R-54. Earlier risks (R-01 to R-46) are unchanged.

| ID | Risk | Class | Affects | Consequence | Detection | Mitigation |
| --- | --- | --- | --- | --- | --- | --- |
| R-47 | pytest rootdir prepend shadows the overlay; in-box runs test the unpatched code | EV (E-P7-3b) | H | false `[]` → 300 s per occurrence | `sqlglot.__file__` assertion in every child | unittest runner or `--import-mode=importlib`; X-01 |
| R-48 | in-box verdict ≠ grader verdict (runner semantics, env, subprocess, ProcessPool, timeouts) | UN; hazard sites VF | H | false `[]` | X-01 full-suite comparison | XC-lite only; ineligible test classes; PYTHONPATH in child env |
| R-49 | the T1 no-op rule is wrong for some comment/docstring edit | VF caveat ("not promised to be harmless"); TI | D/E | false `[]` | X-06 | bytes-parse; bytecode check; source-reading tests block T1 |
| R-50 | heavy tests leak into the max load via coverage of hot paths | TI | D, E, G | up to +28.8 s per commit | X-03 | N-2 finer evidence for heavy tests |
| R-51 | council correlation: three same-family designers | VF (cross-family spawns errored) | process | shared blind spots | adversarial self-challenge (file 17 G); Phase 2 cross-family review if available | evidence-gated decisions, not votes |
| R-52 | XC CPU exceeds its gain (selective application wrong, or amd64 overhead higher than in the sandbox) | TI from E-P7-3/E-P7-4 | H | net score loss of several seconds | X-01 CPU, X-04 | apply XC only when S_h = ∅; N-3 partial re-import; turn off if net negative |
| R-53 | the practice/final mix differs from the samples (harmless share, heavy-failure share) | UN | all; the economics of H | the ranking of architectures may change | our own leaderboard submissions; SYN strata | keep D/E/F competitive without H; H is an increment |
| R-54 | our dossier carried a wrong NameRTS title since P05 | VF (erratum D-48) | traceability | citation error | caught in P07 | erratum; P05 text preserved |

## Failure-mode table per pipeline stage (TI)
| Stage | Failure | Fallback |
| --- | --- | --- |
| read `/data/tests.json` | missing / malformed | no valid test numbers exist, so no answer can be correct. Official inputs guarantee the file (VF), so the product just exits non-zero; nothing is done to mask this |
| parse patch | malformed hunk | A → RUN_ALL for that commit |
| apply patch (for T1 / XC) | does not apply | skip T1/XC; D's answer stands (D works from base-side line numbers) |
| map lookup | file not in maps (new file) | R8 → fallback |
| XC child | crash / timeout / assertion | emit S |
| packer | budget exceeded | LPT result |
| output validator | invalid line | one-worker run-all line |
| global wall governor | approaching 3 / 4.5 min | stop XC; emit D answers for the remaining commits |

The worst-case cost per commit is bounded by run-all (36.817 s on the sample tests.json) whenever the fallback triggers before a wrong `[]`. Misses can occur only through (i) a dependency-model gap that does not trigger the fallback, (ii) a false T1/T1x `[]`, or (iii) flaky tests.
