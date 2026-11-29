# 02 — Regression Test Selection Foundations (P05 v1.0)

Evidence classes: VERIFIED (read in the full text named), PAPER-REPORTED (number stated by authors, not re-run by me), INFERENCE (my reasoning), HYPOTHESIS (to be tested in Phase 2). Bibliography ids (Bxx) are in `01_RESEARCH_BIBLIOGRAPHY.csv`.

## 1. Problem definitions (VERIFIED, B03 Definitions 1–3)
| Problem | Given | Find | Complexity / note |
| --- | --- | --- | --- |
| Minimisation | T, requirements r1..rn, satisfying subsets T1..Tn | representative T′ hitting every Ti | minimal hitting set, NP-complete (B03 §2) |
| Selection (RTS) | P, P′, T | T′ ⊆ T to test P′; "modification-aware" | B03 restricts the term to modification-aware selection, following B01 |
| Prioritisation | T, permutations PT, f: PT → ℝ | T′ maximising f | "does not involve selection"; assumes testing may stop at any point |

RWX mapping (INFERENCE, using 08/02_SCORING_MATHEMATICS.md): RWX is a **selection + assignment** problem. The worker load is the sum of the recorded durations, so the order inside a worker has no effect on the score. Prioritisation in the B03 sense therefore has no direct value (file 11).

## 2. The evaluation framework (VERIFIED, B01 §4)
- **Inclusiveness**: if T has n modification-revealing tests and M selects m of them, inclusiveness = 100·m/n (100% if n = 0).
- **Safe**: M is safe if it is 100% inclusive for all P, P′, T.
- **Precision**: if T has n non-modification-revealing tests and M omits m of them, precision = 100·m/n.
- **Efficiency**: space and time. Selection pays off only if selecting costs less than running T − T′.
- **Generality**: how well M handles real language constructs, arbitrary changes and real testing set-ups.
- B01: for arbitrary M, P, P′, T there is **no algorithm** that computes inclusiveness or precision. Safety is proven by showing that M selects a known superset of the modification-revealing tests, e.g. all modification-traversing tests.

## 3. Safety theorem and its assumptions (VERIFIED, B02)
- **Modification-traversing test**: its execution traces on P and P′ are not equivalent.
- Under **controlled regression testing** (same environment, deterministic tests, only the code changes), modification-traversing ⊇ fault-revealing. Selecting every modification-traversing test is therefore safe (B02 Thm 3.1.2.1).
- DejaVu walks the two CFGs in parallel and costs O(|T|·n·n′). It is precise except under the multiply-visited-node condition. Exactly identifying the modification-traversing tests is PSPACE-hard in general (B02).
- PAPER-REPORTED (B02): on the Siemens programs, DejaVu selected 55.6% of tests on average. On `player` it selected 4.8%.

RWX check of the B02 assumptions (INFERENCE):
| Assumption | Holds in RWX? | Consequence |
| --- | --- | --- |
| Deterministic tests, fixed environment | Mostly. The image and commit are pinned; flaky tests exist in general (B25) | a flaky failure looks like a miss; measure it in Phase 2 (E-P5-Q6) |
| Coverage of P is known for every test | Only if we record it at build time or ship it as a map (A1, allowed) | B02 needs traces of the OLD program, which is exactly the baseline-only map |
| Change = code edit | Patches can also edit fixtures, data files, `conftest`, packaging | non-code inputs must be mapped too (A3 fixtures), or the selector falls back to conservative selection |

## 4. Granularity trade-off (VERIFIED, B05 and B06)
- **Ekstazi (B05)** tracks dynamic **file/class** dependencies with "smart checksums" that ignore debug information.
  - PAPER-REPORTED (Java): end-to-end time −32% on average and −54% on longer suites, over 615 revisions of 32 projects.
  - The argument: coarser dependencies select more tests, but analysis and collection are much cheaper.
  - Ekstazi shows that a naive method-level intersection is **unsafe**: adding an overriding method `D.m`, or changing a `final` field read by `C.m`, changes the behaviour of a test that executed no changed method.
- **Legunsen et al. (B06)**, 985 revisions of 22 Java projects:
  - Class-level static RTS is "comparable to Ekstazi … but at the risk of being unsafe sometimes".
  - Method-level static RTS "performs rather poorly".
  - **Finer is not automatically better.**
- **Shi et al. (B08)**: reflection was the only observed cause of static-RTS unsafety.
  - Making static RTS reflection-aware made it safe in their experiments, but at a high cost: at best 85.8% of RetestAll time, versus 69.1% for the reflection-unaware version (PAPER-REPORTED, Java).

Transfer to Python/sqlglot (INFERENCE, measured in file 05/06):
- Python's analogue of reflection is far more common: `getattr`, string-keyed dialect registries, module `__getattr__` lazy loading and class-level tables.
- E-P5-1 counts these constructs in sqlglot. E-P5-2b shows that a static import closure misses import-time modules for 38 of 60 test files.
- The Java result "static ≈ dynamic at class level" therefore **must not** be assumed for sqlglot.

## 5. Systematic-review caution (VERIFIED, B04)
B04 reviewed 27 papers, 36 empirical studies and 28 techniques: "No technique was found clearly superior since the results depend on many varying factors."

For P05 this means every candidate is judged on RWX-specific experiments (file 16), not on reported rankings.

## 6. The RWX objective in this vocabulary (INFERENCE, from 08/02)
For each commit, cost = max worker load + 2 s × non-empty workers, plus 300 s if any failing test is unselected. Selector CPU time is added on top.

Formally: minimise \( \sum_c \left[\mathbb{1}[S_c \ne \varnothing](\max_w L_w + 2|W_c|) + 300\,\mathbb{1}[F_c \not\subseteq S_c]\right] + U \).

- **Safety** is the only part with a 300 s cliff. One miss costs about 8 run-all commits (300 / 36.8).
- **Precision** buys at most 36.8 s per commit (run-all → empty).
- The literature's safety notion (inclusiveness relative to modification-revealing tests) is the right one. RWX's "failing tests" are exactly the fault-revealing tests for that commit.
- Unlike in B01, "fault" here means a test whose outcome changes to fail. Tests that are modification-revealing but still pass cost nothing if they are omitted. RWX safety is therefore weaker than B01 safety (INFERENCE; this matters for file 09).
