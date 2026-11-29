# RWX Blast Radius — P07 Executive Summary (v1.0)

- Agent: CPX (Perplexity Computer).
- Protocol: P07, Winning Technical Hypotheses & Algorithmic Architecture Design.
- Track: RWX — Blast Radius (final selection, not reopened).
- Status: Phase 1 design. **Nothing here is built, and no end-to-end result is claimed.** Evidence classes:
  - VF — verified fact
  - RR — research result
  - TI — technical inference
  - AH — architecture hypothesis
  - EV — experimentally validated
  - UN — unresolved

## 1. What the official score actually rewards (VF: SCORING.md re-fetched 2026-11-21T12:53:10Z, unchanged since P02)
- Per commit: largest worker load + 2 s per worker, plus 300 s per miss, plus all container CPU charged 1:1. An empty answer costs 0.
- Exact consequences (E-P7-4):
  - Dropping a test pays only if P(fail) < d/300. That is 1.7e-5 for a 5 ms test and 9.6% for the heaviest test.
  - `[]` instead of one worker pays only if P(breaking) < (2 + L)/300 ≈ 0.7–1.3%.
  - k → k+1 workers pays only if the total load > 2k(k+1) s.
- Sample oracle (EV on the 30 kit samples only): 94.351 s. 12/30 commits are harmless:
  - 3 are AST-identical Python-only edits;
  - 9 are real code edits that break nothing.
- 10/10 commits that touch only non-Python files (fixtures) break something; 7/16 code-edit commits break something.

## 2. Leaderboard context (VF, retrieved 2026-11-21T12:53:21Z; changes continuously)
- 252 teams.
- #1 "67" 130.8; #2 136.1; #3 138.1; #5 145.6.
- 15 of the visible top 50 are below 160.
- **Inference (TI, conditional on the practice batch resembling the samples):** the sample-rate oracle for ≈40 commits is ≈125.8. The leader therefore has ≈5 s of headroom for CPU and over-selection combined. Under that assumption, first place requires:
  - zero misses;
  - `[]` on most harmless *code* edits;
  - selector CPU on the order of ≤ 0.1 s/commit.

## 3. Portfolio (eight architectures; details in 01–08)
| Architecture | Verdict |
| --- | --- |
| A file-level conservative | floor and fallback only |
| B AST static | only its no-op detector survives |
| C NameRTS-inspired | its name edges are used only for new/overriding code |
| D coverage + static rules | the strongest individual architecture |
| E evidence tiers | policy layer, no invented probabilities |
| F scheduling | separate from selection; k = 1 for most commits, k = 4 for run-all, never "8 by default" |
| G incremental | collapses into D + E + F, because every patch is against the same pinned commit |
| **H execute-to-certify (new)** | run the cheap candidate tests in-box and answer `[]` if all pass |

H is explicitly permitted: "running sqlglot's tests while you decide is allowed and charged" (VF, track page).

## 4. Preferred hypothesis: CPX-1 (file 17)
- **Backbone:** D's coverage map plus rules R1–R8, built from the pinned commit. This is allowed: "Maps built from the pinned commit (coverage, imports, fixtures) are allowed" (VF).
- **Policy and packing:** T1 no-op detector, E tiers, F packing with slack fill.
- **Gated XC-lite:** runs only when no heavy test is a candidate, and ships only if Phase 2 experiment X-01 shows zero false passes over ≥ 448 harmless certifications at ≤ 0.1 s/commit CPU on amd64.
- **No-XC variant:** without XC, the same design is "D + E + F". It is the safest competitive option.

## 5. New measured facts in P07 (EV, sandbox x86, not the grader)
- In-box test-run overhead: fork + unittest 0.173 s, fork + pytest.main 0.307 s, fresh pytest 0.482 s, `import sqlglot` 0.121 s. These exceed the inferred budget, so XC must be selective and cheaper (partial re-import, N-3).
- **Fidelity hazard observed:** a pytest child silently imported the original sqlglot instead of the patched overlay (rootdir prepend). Any in-box execution must assert `sqlglot.__file__`.
- Source facts (VF):
  - subprocess tests (`test_dialect.py:237`) and process pools (`test_executor.py:176`, `test_optimizer.py:111`);
  - string-computed dispatch (`generator.py:4421`) and lazy dialect `__getattr__` (`dialects/__init__.py:120–126`);
  - a test that reads sqlglot sources as text (`test_typing.py:56–60`). This matters because the track page says comment-only changes are "not promised to be harmless".
- Scale facts from `tests.json` (EV): run-all costs 36.817 s at k = 4, and the top-2 tests are 48.8% of all test time.

## 6. Recorded discrepancies and errata
- The P07 brief's "30 samples, baseline 1,614.1": the official baseline is for the ≈40-commit practice batch (40 × 40.349). The official rule is used.
- **Erratum:** since P05 our dossier carried a wrong NameRTS title. The real title is "Names Are All You Need: Effective and Safe Regression Test Selection for Python" (arXiv:2605.25356; author PDF checked 13:10Z). P05 is preserved and corrected by D-48.
- The council was three same-family designers; the cross-family spawns failed (R-51).

## 7. Strongest counterargument against our own preference (file 17 G)
- XC's measured overhead already exceeds the inferred budget.
- One false pass costs 300 s.
- The practice/final mix may differ from the samples.

If X-01 fails, we ship D + E + F and compete on precision and CPU minimalism.

## 8. Next (Phase 2, file 15)
X-04/X-08 → X-02 → X-06 → X-03 → X-01/X-01b → X-07 → X-09 → X-10. None has been performed.
