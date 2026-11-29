# 03 — Test-Selection Correctness Plan (Stage C)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:** specification. The metric code is a Phase 2 deliverable (K17 `eval/`). Only the bounds in §5 are measured (E-P9-1).

## 1. Ground truth: what exists and what may be used
| Corpus | Labels | Source of labels | Allowed use | Not allowed |
| --- | --- | --- | --- | --- |
| **S30**: 30 kit samples | `answers.json`: `failing` numbers + `kind`. Aggregate: code 16 (7 break), fixture 8 (8 break), multi 3 (3 break), comment 3 (0 break). | official (S-186) | smoke test, Stage A, contract checks, per-commit diagnosis of **our** misses | tuning rules on individual samples; any table keyed by patch or kind; reporting S30 as evidence of generalization (n = 30, not blind) |
| **SYN-dev / SYN-held**: synthetic mutants of the pinned commit (K15) | full-suite run per mutant in **our image** with `requirements.lock`, `SKIP_INTEGRATION=0`, pytest flags as labelled officially | our own runs; double-labelled on 10% (K15) | dev: debugging; held: one-shot safety estimates (A6 holds the split) | shipping labels; looking at held labels before the freeze of a candidate |
| **Practice board**: ≈ 40 hidden commits | none; total score only | official | end-to-end validity; a coarse score check | differential "probing" submissions to infer hidden failing tests (D-67: rejected as contrary to the rule's intent and uninformative for the different final set) |

**No failing-test label is invented anywhere.** A label exists only if it comes from answers.json or from an actual recorded pytest run (the `labels/<mutant>.json` file stores the command, image digest and pytest exit summary).

## 2. Per-commit quantities (exact definitions)
For a commit \(c\) with numbered tests \(T\), selected set \(S_c\) (the union of workers), labelled failing set \(F_c\), and durations \(d(t)\) in ms per SCORING.md:

| Symbol | Definition | Meaning |
| --- | --- | --- |
| A | \(S_c\) | selected tests |
| B | \(F_c\) | ground-truth failing tests |
| C | \(F_c \setminus S_c\) | **missed** failing tests |
| D | \(S_c \setminus F_c\) | selected but not failing. Called "false positives", but they are not errors: a safe selector must include tests that **could** fail. |
| E | \(\text{miss}_c = [C \neq \emptyset]\) | per-commit correctness (the official notion) |
| cost | \(\text{cost}_c = \max_w \sum_{t\in w} d(t) + 2000\cdot\lvert\{w: w\neq\emptyset\}\rvert\) (0 if no worker) | official commit cost |
| oracle | \(\text{cost}^*_c\) = the k-sweep cost of \(F_c\) alone | a lower bound on any safe selection's cost |
| excess | \(\text{cost}_c - \text{cost}^*_c\) | the price of not knowing |
| ratio | \(\lvert S_c\rvert / \lvert T\rvert\) and \(\sum_{S_c} d / \sum_T d\) | selection ratio by count and by time |

## 3. Aggregate quantities (per corpus, per stratum)
| Metric | Formula | Role |
| --- | --- | --- |
| **miss count** \(M\) | \(\sum_c \text{miss}_c\) | **primary safety metric** |
| missed commits | the list of \(c\) with \(\text{miss}_c\) | diagnosis (by the rule that fired) |
| missed tests | \(\sum_c \lvert C\rvert\) | diagnosis only (the official penalty does not scale with it) |
| FP count | \(\sum_c \lvert D\rvert\) | diagnosis only |
| candidate selection count | \(\sum_c \lvert S_c\rvert\) | size |
| **official miss penalty** | \(300{,}000\ \text{ms} \times M\) | reported **separately** |
| simulated | \(\sum_c \text{cost}_c + 300{,}000\,M\) | official |
| total (one run) | simulated + measured CPU µs | official |
| test precision | \(\sum\lvert S\cap F\rvert / \sum\lvert S\rvert\) | **secondary only**. It is never used to rank architectures. |
| test recall | \(\sum\lvert S\cap F\rvert / \sum\lvert F\rvert\) | **secondary**. Commit-level safety is what counts. |
| commit-safe rate | \(1 - M/n\) | official-aligned recall |

**Ranking rule (D-68):** architectures are ranked by **(1) M on SYN-held, then (2) simulated + CPU on the same commits**. Precision/recall never override this. Rationale: one miss costs 300 s, more than double the best practice total (P02). A recall of 99.9% at the test level can still mean several missed commits.

## 4. Statistical confidence (what a zero-miss result does and does not mean)
- If \(M = 0\) on \(n\) independent blind commits, the exact one-sided 95% upper bound on the per-commit miss rate is \(1 - 0.05^{1/n} \approx 3/n\) (rule of three).
- Examples:

  | \(n\) | 95% upper bound \(p\) | Expected penalty on a ≈ 60-commit final at that rate |
  | --- | --- | --- |
  | 100 | 2.95% | \(0.0295 \times 60 \times 300 \approx 531\) s |
  | 448 | 0.67% | ≈ 120 s |
  | 1,000 | 0.30% | ≈ 54 s |

  The final has "about one and a half times as many commits" as the practice batch, so ≈ 60 is a HYPOTHESIS based on ≈ 40 practice commits.
- **Consequence:** blind testing alone cannot certify safety at the level the score needs. Safety evidence must combine:
  1. a static argument per rule (Stage D);
  2. structural coverage of rule strata (Stage I);
  3. the blind miss count.

  This combination is reported in a "safety case" table (04 §4). Mutants are not independent draws from the final distribution, so these bounds hold for the SYN distribution only.

## 5. Bounds already measured (E-P9-1, sample, own code)
| Selector | Simulated (30 commits) | Misses |
| --- | --- | --- |
| starter (run-all, k = 3) | 1,210.470 s | 0 |
| run-all, best k (k = 4) | 1,104.510 s (36,817 × 30) | 0 |
| oracle (exact \(F_c\), k-sweep) | 94.351 s | 0 by definition |

Any candidate must lie between the oracle and run-all on S30. A value below the oracle on S30 indicates a scorer bug.

## 6. Procedure (PLANNED, K17)
1. Freeze the candidate: a git tag, and the image digest recorded in the ledger.
2. Run the image on the corpus directory under the Makefile flags. Capture stdout, stderr, `cpu.stat`, peak RSS and wall.
3. Validate stdout with ref_scorer and score.py; a reject stops the run.
4. Compute §2/§3 per commit and per stratum. Write `eval/reports/<exp>/<tag>.json` and one ledger row per (experiment, corpus) (14).
5. For every miss: record the rule trace (M6 audit output on stderr) and classify the gap as **rule bug**, **evidence gap** (coverage/fixture map) or **design limit**. Open a regression test **before** any fix (16 §5 of P08).
6. A held-out run is used once per candidate. Re-running on held after a fix requires a new A6-generated held batch (§7).

## 7. Overfitting controls
- A6 generates SYN-held from a **different seed and operator mix weights**. A4 never sees the held mutants or labels (P04 rule).
- Rules may be justified only by code structure (a research card, P08 16 §4), never by "sample commit X needs it".
- Every held-out set is consumed once. After a fix, a fresh held batch is generated and the old one becomes dev.
- X-14 audit: no artefact in `product/` contains a patch hash, commit id, mutant id or kind→test mapping. Checked by scanning `maps/` keys against the corpora.
