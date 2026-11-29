# 07 — Competitor approach classification (categories A–L)

Prevalence = share of 95 public READMEs (> 200 bytes) that hit the category keywords (`tools/readme_classify.py`, retrieved 10:19:44 UTC). It is a crude keyword signal (PUBLICLY DOCUMENTED, low precision) and **says nothing about the top 5, whose repos are not identified** (06 §2). Research citations refer to the master SOURCE_REGISTER.

| Cat | Approach | Prevalence | Mechanism on this task | Main failure mode here | Score profile (INFERRED) | Evidence for the mechanism |
| --- | --- | --- | --- | --- | --- | --- |
| A | File-based (changed file → tests in a mapped file) | 20 % | path → test module | sqlglot is hub-shaped: `expressions.py`, `generator.py` reach almost everything → large sets | safe but 300–450 s (one README: file-level 412.8 s on the sample) | [PhoebeY05 README](https://github.com/PhoebeY05/blast-radius-selector) (self-claim) |
| B | Test-file / import mapping | 80 % | static import graph, dialect name → `test_<dialect>.py` | import-time ≠ runtime; class constants read far away (one README reports a miss in `test_simplify` from a `tsql.py` class attribute) | mid; misses on cross-module reads | [yuji128 README](https://github.com/yuji128/RWX-Blast_Radius) |
| C | Coverage (per-test line/function coverage at the pinned commit) | 87 % | changed line ∈ cov(test) | blind to new lines, class bodies, import-time code, spawn children unless traced | the dominant 150–250 s cluster | Ekstazi (S-015), HyRTS (S-016); many READMEs |
| D | AST (no-op / structure-aware diff) | 27 % | identical AST ⇒ select nothing; statement spans | AST-equal but bytecode-different edits are rare; docstrings can change behaviour | saves the comment-only commits (sample: 3 of 30 comment-only) | P02 sample statistics |
| E | Symbol-level (function/attribute/name read sites) | 14 % | edit to symbol X → tests that read X | dynamic dispatch (`getattr`, dialect registries) hides readers | removes heavy tests from class-body edits (one README: 12.7 → 2.9 s on one commit) | yuji128 README (self-claim) |
| F | Dependency graph (call graph / transitive reachability) | 7 % | static reachability | Python dynamism → over-approximation | safe, coarse | STARTS (S-021) |
| G | Slicing | 4 % | data/control-flow slice of the edit | expensive, imprecise for Python | rare; no public score | — |
| H | Dynamic execution (run tests on the patched tree at score time; mutation checks offline) | 34 % | apply patch; run bounded probes; keep on doubt | CPU seconds are charged; 2-CPU limits; timeouts; flaky pools | can reach near-oracle on hard commits if budgets hold (Hermes-25 claims 106 s local) | official README: running tests while deciding is allowed, you pay CPU (S-004 as quoted in public READMEs) |
| I | Historical TIA (git history, co-change, failure history) | 9 % | priors from the history | **no relevant history**: one pinned commit, synthetic patches; per-kind priors are a compliance risk (D-08) | low value here | Machalica et al. (S-017) for the general technique |
| J | Hybrid (tiers: AST → coverage → symbol → fallback) | 26 % | layered | complexity; inconsistent fallbacks | likely shape of the strongest public entries | HyRTS (S-016) |
| K | Runtime-aware (use durations, expected-cost decisions) | 47 % | choose by cost; treat heavy tests specially | estimates can mislead; scored durations are the recorded ones | shaves tens of seconds | P02 `tools/sensitivity.py` |
| L | Parallel worker optimisation | 96 % | LPT over m = 1..8, local search moves/swaps | small gains (Graham bound) | a few seconds per batch | Graham 1969 (S-022) |

## Observations (INFERRED)

1. **Convergence.** The public field has converged on C + D + L with B/E refinements and a run-all fallback. Many READMEs describe the same soundness rules independently, which suggests the rules are forced by the problem (cross-confirmation across repos, still self-claims).
2. **Differentiators.** These are (i) score-time dynamic verification (H) under a CPU budget, (ii) symbol/attribute read-site maps (E), and (iii) mutation-based validation beyond the 30 samples. Only a minority describe them.
3. **ML is rare** (6 % mention). History-based TIA is nearly pointless because there is no history. Both match the P02 compliance view (D-08).
4. **Unknown for the leaders.** The top-5 approaches are UNKNOWN. A score of 131.5 s fits several architectures (coverage + symbols + good packing, or dynamic verification). No architecture is assigned to any team from its score.
