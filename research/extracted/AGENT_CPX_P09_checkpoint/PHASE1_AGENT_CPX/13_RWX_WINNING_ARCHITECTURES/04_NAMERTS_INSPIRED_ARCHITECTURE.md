# 04 — Architecture C: NameRTS-Inspired Name Propagation (P07 v1.0)

Original research: Wang, Pradel, Liu, **"Names Are All You Need: Effective and Safe Regression Test Selection for Python"**, arXiv:2605.25356 v1 (2026-05-25), "Accepted at ISSTA 2026" (B12; S-097/098/099).

**Erratum (P07, VF):** the P05 dossier recorded the title as "Name-Based Dependency Propagation for Regression Test Selection in Python". Both the arXiv abstract page and the author PDF (fetched 2026-11-21T13:10Z) show the title above. The P05 text is preserved unchanged and corrected by this erratum (D-48). The paper's content as analysed in P05 is unaffected: same arXiv ID, authors, PDF and repository. Analysed in full in `11_…/04_NAMERTS_DEEP_ANALYSIS.md`. **Paper results are not RWX results.**

## 1. Original algorithm (RR, paper §3, Algorithm 1–2)
- Elements: Module, Class, Function, SharedVariable, each with a bytecode checksum and `usedNames` (`co_names`).
- Bipartite name/def graph. A test file selects iff its reach (restricted to import-visible modules, plus runtime-accessed names) intersects the modified elements.
- Pruning: top-N "critical" functions are probed, and an element is pruned unless the probe observed it being invoked for that test file. Plus context-aware name→element matching (NEM).
- Reported result (RR, paper's 10 projects / 500 commits): TestR 69.90%, SafeR 99.6% at test-file / affected-test level. Re-aggregated by me from the released JSON: 498/500 safe (E-P5-6, EV of the aggregation only, not of the tool).

## 2. Transferable principle (TI)
The useful principle is not the bipartite graph. It is: **static propagation over-approximates; observed invocations from a baseline run prune it, and the pruning stays safe because execution before the first modified element is unchanged.** (This is B02's modification-traversing argument applied per test.)

## 3. RWX adaptation (AH, our modification, not the paper's)
| Paper | Ours |
| --- | --- |
| test-file granularity | test-ID granularity, starting from the test function + setUp/setUpClass + module body |
| CF probes from a prior run | baseline per-test function invocation sets recorded at build (shipped as a map, A1) |
| AN[t] by monkey-patching while tests run | recorded at build |
| registry keywords (empty default) | explicit dialect registry model (`MODULE_BY_ATTRIBUTE`, `_Dialect` metaclass) |
| "*" shared key | class-body/module-level SharedVariables keyed by name: `TRANSFORMS`, `FUNCTIONS`, `TOKENS` tables |

## 4. Components and interfaces
| Component | Input | Output |
| --- | --- | --- |
| Element extractor (build) | source tree under the target interpreter | elements + checksums + usedNames |
| Invocation map (build) | per-test baseline run | test → set of invoked function elements |
| Modified-set computer (runtime) | patched files | elements whose checksum changed + new/removed elements |
| Propagator | modified set + graph + invocation map | test set |

## 5. Complexity and memory
- Measured on sqlglot without pruning (E-P5-3, VF): build 2.66 s; propagation for all 60 files 0.21–0.22 s; graph 1.87 MB JSON.
- At runtime only the changed files are re-extracted (compile + `dis`), O(changed bytes).
- Loading the graph: a few MB of JSON, which costs CPU (X-04 measures it).

## 6. Correctness assumptions
1. Checksums are computed under the *target* interpreter (python 3.13 in the image; 3.14 bytecode adds `__annotate__`, P05).
2. Per-test isolation: shared caches can break the argument. The paper's own 2 unsafe commits came from a shared `astroid.MANAGER` cache and callback dispatch (RR).
3. The invocation map is complete for the test, including subprocesses and ProcessPool workers (`test_executor.py:176` and `test_optimizer.py:111` use ProcessPoolExecutor, VF).

## 7. Failure modes
- Without pruning, reach saturates: a 68.13% median at test-function granularity, the same as file level (E-P5-3b, VF). Granularity alone does not help.
- Class-body tables are module-level code. Their elements are "invoked" only at import (attributed to no test, 28.7% of covered lines, E-P5-4), so the pruning rule must not prune SharedVariables.
- Licence: Apache-2.0 code cannot be copied into an MIT product without its notice terms. We re-implement the idea and cite it (D-26).

## 8. Relevance to the score
Once pruned by baseline invocation sets, C's selection approaches D's (both reduce to "tests that executed the changed thing"). C adds name-level edges for **new** code that has no coverage yet (a newly added method that overrides a base method). That is its real increment over D (TI).

## 9. Generalization risk
Moderate. Name propagation is change-kind agnostic. Its risks are dynamic features (the `getattr` f-string dispatch at generator.py:4421 is invisible to name use edges unless `<key>_sql` is modelled).

## 10. Fallback behaviour
Checksum failure, extraction error, or an unknown element → A → RUN_ALL.

## 11. Verdict
Not adopted as a standalone backbone (dominated by D on simplicity). **Adopted as a component:** the "new or overriding element → tests that invoked the overridden base element" rule inside D (file 05 §3 rule R5).
