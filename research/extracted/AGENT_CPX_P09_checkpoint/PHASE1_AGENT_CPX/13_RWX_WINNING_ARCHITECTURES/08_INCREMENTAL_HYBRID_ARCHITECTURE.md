# 08 — Architecture G: Incremental Hybrid, and Architecture H: Execute-to-Certify (P07 v1.0)

## Part I — G: Incremental hybrid

### 1. Idea (AH)
D + E + F assembled with build-time caches. The per-commit work is limited to the delta between the patch and the single pinned base revision.

### 2. Key finding: "incremental" across commits has no value here (TI)
- Every commit in a batch is a patch against the **same** pinned base (VF, the kit and P02 08/07).
- So there is no chain of revisions whose dependency state must be updated incrementally, which is what Ekstazi/testmon-style incremental RTS assumes (B05/B15, RR).
- Any cross-commit state (caching patched ASTs, learned outcomes) either (a) gives nothing, or (b) learns from earlier commits' outcomes in the same batch. (b) is not possible anyway: the selector never sees verdicts.
- Conclusion: G collapses into D + E + F. The *only* incremental element worth keeping is the per-commit memoisation of file parses when several commits touch the same file. Its value is milliseconds, and it is optional.
- This is a case of "avoid unnecessary generalized infrastructure" (P07 rule).

### 3. Precomputed / runtime / calibration / generalization / fallback
Same as D (file 05), E (06) and F (07). The difference is engineering:
- one process for the whole batch (amortises interpreter start and map load over ~40–60 commits);
- lazy-loads map shards per changed file.

### 4. Complexity and memory
- Process start + map load once per batch. Per commit, O(changed lines).
- Memory: shards keep resident size proportional to the touched files (4 GB is not a constraint; CPU is).

### 5. Verdict
Keep the **single-process batch loop** and **sharded maps** (CPU savings). Drop "incremental" state.

## Part II — H: Execute-to-certify (XC), new combination from the council dynamic lens, modified by me

### 6. Idea (AH)
1. Get the candidate set S from D/E.
2. Partition S into a cheap part S_c (each d ≤ τ, Σ bounded by a global CPU budget) and a heavy part S_h.
3. Materialise the patched tree in /tmp (64 MB): copy only the changed files, and symlink the rest of the pinned source.
4. Run S_c in forked children of a pre-imported runner. Assert in every child that `sqlglot.__file__` resolves into the overlay.
5. Decide:
   - **XC-lite (default):** if S_h = ∅ and every test in S_c passes, emit `[]` (tier T1x). Otherwise emit S unchanged.
   - **XC-full (gated):** emit S_h ∪ {observed failures in S_c} ∪ {S_c tests whose verdict was not obtained}.

### 7. Why XC-lite first (TI)
- On a breaking commit, pruning passing tests saves only L(S) − L(F), usually milliseconds, since cheap tests share the one worker. The 2 s fee is still paid, so XC-full gains little over XC-lite on breaking commits.
- XC-full's risk is a test that passes in-box but fails in the grader while another test fails. XC-lite's risk is confined to the all-pass case.
- The score gain comes almost entirely from harmless commits (2 + L each), and XC-lite captures all of it.

### 8. Measured costs (EV in the sandbox, not the grader, E-P7-3)
| Runner | Median CPU per invocation |
| --- | --- |
| fork + unittest child (1 cheap id) | 0.173 s |
| fork + pytest.main child | 0.307 s |
| fresh pytest process | 0.482 s |
| `import sqlglot` alone | 0.121 s |

Scenario arithmetic (E-P7-4, assumptions explicit there): XC applied to every commit, candidate CPU 0.05 s. The break-even share of harmless commits is 9.6% (unittest), 16.2% (pytest.main) and 24.9% (fresh pytest). The samples have 12/30 = 40% harmless commits (the practice/final share is UN). At 40% the scenario net gain is +36.9 / +28.9 / +18.4 s per 60 commits.

### 9. Fidelity hazards (each must be closed before XC ships)
| Hazard | Status | Control |
| --- | --- | --- |
| pytest rootdir prepend imports the original package, not the overlay | **EV**: observed in E-P7-3b | use the unittest runner, or `--import-mode=importlib`; assert `__file__` in every child |
| Subprocess tests ignore `sys.path` (`test_dialect.py:237` runs `python -c`) | VF from source | set `PYTHONPATH` to the overlay in the child env, or treat subprocess tests as heavy (never run in-box) |
| ProcessPool tests (`test_executor.py:176`, `test_optimizer.py:111`) | VF from source | spawned workers re-import: same env control, or classify them as heavy |
| Runner semantics differ (pytest fixtures, marks, skip, xfail, subTest reporting) | UN | X-01 verdict equality on 30 samples + synthetic corpus |
| Flaky tests (R-38 `test_generator_memory`, tracemalloc) | known | always heavy (never run in-box); emitted when touched |
| Timeouts / hangs from a patched infinite loop | UN | per-child CPU limit (`resource.setrlimit RLIMIT_CPU`); on timeout → emit S |
| /tmp 64 MB, read-only disk, user nobody, ≤256 processes | VF limits | overlay of changed files only; one child at a time (2 cores; the selector process is charged anyway) |
| Bytecode caches written into a read-only tree | TI | `PYTHONDONTWRITEBYTECODE=1`, `sys.pycache_prefix` under /tmp |

### 10. Training / calibration / precomputed / runtime
- Training: none.
- Calibration: τ and the CPU budget are global constants (A7), chosen by X-03.
- Precomputed: D's maps, plus a classification of tests as XC-eligible (no subprocess, no ProcessPool, not flaky, d ≤ τ). That classification is keyed by test ID, not by patch, so it is allowed.
- Runtime: the patched tree, actual test execution, verdicts.

### 11. Compliance (TI against 08_…/06)
Running tests inside the container is allowed and charged as CPU (A6). There is no patch→failure table.
A note on the line between A6 and P-rules: XC observes failures *of this commit's patched code*. That is computation, not memorisation.

### 12. Generalization risk
XC is change-kind agnostic for **detection of harmlessness**. Its recall still depends on D's candidate set: a test outside S is never run. XC therefore does not repair D's misses. It only removes D's cost on harmless commits.

### 13. Fallback behaviour
Any fidelity assertion failure, timeout, runner crash, or budget exhaustion: emit S (exactly D/E's answer). XC can never make the answer *less* safe than D's, except through a false "pass" in the all-pass case. That case is what X-01 measures.
