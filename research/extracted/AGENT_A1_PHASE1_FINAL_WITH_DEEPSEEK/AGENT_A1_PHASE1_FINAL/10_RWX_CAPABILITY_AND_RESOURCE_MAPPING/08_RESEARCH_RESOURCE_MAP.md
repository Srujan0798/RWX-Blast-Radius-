# Research Resource Map — P04

P04 identifies source families and candidate methods. P05 is responsible for the deep, paper-by-paper technical review. No paper's claimed speedup is treated as a prediction for RWX.

## Research areas and RWX translation

| Area | What to study | Translation into RWX | Evidence requirement |
|---|---|---|---|
| Safe regression test selection | Change-based selection, safe vs minimization techniques, assumptions for safety | Understand when a selected subset can guarantee no missed regression under stated model | Prove assumptions match Python/sqlglot; test unseen changes |
| Dynamic test coverage | Per-test line/context recording | Build baseline test→line coverage map | Officially allowed map category; exact collection process inspected in Phase 2 |
| Static dependency analysis | Python imports, AST definitions, calls and module dependencies | Connect changed source entities to likely affected tests | Resolve dynamic imports/calls; measure false-negative cases |
| Program slicing | Backward/forward slice and relevant data/control dependencies | Narrow affected test candidates when syntactic coverage is coarse | Must not under-approximate relevant behavior; runtime cost measured |
| Test impact analysis | Historical/structural change-to-test relationships | Estimate relevant tests from current diff and pinned base maps | Do not use prohibited precomputed patch or edit-kind lookup |
| Test prioritization | Order likely high-value tests early | May help only if the scored worker assignment permits partial/failure semantics; verify scorer behavior | Exact output/scorer contract, no assumed early-stop behavior |
| Parallel scheduling | Makespan minimization under machine/worker limits | Partition already-selected tests across workers | Include 2s per non-empty worker and global CPU cost |
| Uncertainty-aware selection | Conservative fallbacks / risk constraints | Expand tests when static relationship is uncertain | Measure recall/misses first; 300s per missed commit |

## Starting references

1. Rothermel & Harrold, *Analyzing Regression Test Selection Techniques*, IEEE TSE (1996/1998 versions are cited differently by mirrors). Source: https://userweb.cs.txstate.edu/~rp31/papersSQ/RothermelHarroldtse96.pdf. Framework for comparing regression-test selection techniques.
2. Rothermel & Harrold, *Empirical Studies of a Safe Regression Test Selection Technique*, IEEE TSE 24(6), June 1998. https://digitalcommons.unl.edu/csearticles/11/. Reports that costs/benefits depend on suite characteristics; coverage-based suites may provide better selection results in the studied setting. Do not assume this result directly transfers to sqlglot.
3. Coverage.py measurement contexts: https://coverage.readthedocs.io/en/7.14.3/contexts.html. Dynamic contexts can associate executed lines with test functions; pytest-cov exposes `--cov-context` to record test contexts. This is a candidate for test-to-code map extraction, subject to official build-time permissions and actual starter compatibility.
4. pytest-xdist: https://pytest-xdist.readthedocs.io/en/stable/. It distributes pytest execution across worker processes and offers load/loadscope/loadfile strategies. This is a development/test execution aid; its scheduler is not the RWX scorer's custom test-to-worker assignment and does not determine the submitted algorithm.
5. Python AST: https://docs.python.org/3/library/ast.html. Standard-library structural parsing; it does not resolve every dynamic Python runtime relationship.
6. Docker multi-platform builds: https://docs.docker.com/build/building/multi-platform/. For `linux/amd64` on ARM, strategies include QEMU, multiple native nodes and cross-compilation; Docker warns QEMU may be much slower for compute-heavy compile/compress tasks.

## Paper triage protocol for P05

For each paper: cite canonical venue/arXiv/DOI, publication date, problem assumptions, method, evaluation data, limitations, code availability, relevance to pinned Python repository, implementation complexity, compliance risk and one falsifiable Phase 2 test. Prioritize papers with direct regression-test selection evidence over generic graph or agent papers.

## Rejected research shortcut

A generic “multi-agent coding improves productivity” paper does not justify putting agents in the product. P04 requires evidence of a concrete developer task improvement; the offline selector's quality must be measured through the official scorer.
