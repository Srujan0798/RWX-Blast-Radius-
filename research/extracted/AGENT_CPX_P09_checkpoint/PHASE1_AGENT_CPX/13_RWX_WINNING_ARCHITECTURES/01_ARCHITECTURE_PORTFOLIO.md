# 01 — Architecture Portfolio (P07 v1.0)

**Status.** Phase 1 design only. Nothing here is built, and no architecture has been run end to end. Each claim carries an evidence class (§16 of the brief):
- **VF** — verified fact
- **RR** — research result
- **TI** — technical inference
- **AH** — architecture hypothesis
- **EV** — experimentally validated
- **UN** — unresolved

## 1. The objective, restated from the official text (VF, S-003 re-fetched 2026-11-21T12:53:10Z, sha256 identical to the P02 snapshot)

Per commit, cost = largest worker load + 2 s × (number of non-empty workers). A commit with no workers costs 0. A commit is a miss when any failing test is in none of the workers, and each miss adds 300 s. The total is simulated + CPU time of every process in the container (user + system, start to exit). The build is not charged. (SCORING.md lines 38–53.)

Consequences (TI, exact arithmetic in E-P7-4):
1. Dropping a test is worthwhile only if P(it fails) < d/300 (d = the seconds it removes from the max load). This is 1.7e-5 for a 5 ms test, 2.2% for `test_generator_memory`, 7.2% for `test_execute_tpcds` and 9.6% for `test_max_nodes`. Cheap tests are therefore essentially "free to include" and "never worth gambling on".
2. Answering `[]` instead of one worker of load L saves 2 + L s; it is worthwhile only if P(commit has a failure) < (2 + L)/300 ≈ 0.67–1.3%. A static rule cannot reach that bar except for provably no-op changes.
3. Selector CPU is charged 1:1 with simulated seconds. 50 ms/commit × 60 final commits = 3 s, which is already larger than the 1 s tie band.
4. On the sample, the oracle cost per *breaking* commit is mostly 2.00–2.6 s (E-P7-2). Over 30 samples, oracle simulated = 94.351 s. The game is decided by (a) never missing, (b) not paying 2 s on harmless commits, and (c) not dragging a heavy test into the max load.

## 2. Evidence base specific to P07

| ID | What | Class |
| --- | --- | --- |
| E-P7-0 | Leaderboard snapshot, retrieved 2026-11-21T12:53:21Z: 252 teams; #1 "67" 130.8, #2 136.1, #3 138.1, #5 145.6; 15 teams < 160 (top 50 visible) | VF (at that time only) |
| E-P7-1 | `tests.json` structure: 1620 tests, 103.047 s; top-2 tests = 48.8% of time; run-all best 36.817 s (k = 4); excluding the 5 heaviest still costs 17.67 s | VF / EV (arithmetic) |
| E-P7-2 | Patch anatomy of the 30 samples (aggregate): fixture/non-Python-only commits 10/10 break; code-edit commits 7/16 break; AST-identical-Python-only commits 0/3 break; 5 commits edit class-body tables | EV (on samples only) |
| E-P7-3 | In-box CPU, sandbox x86 (not the grader): fork + unittest child 0.173 s, fork + pytest.main 0.307 s, fresh pytest 0.482 s, `import sqlglot` 0.121 s | EV (sandbox) |
| E-P7-3b | A pytest child imported the original `sqlglot`, not the overlay copy (rootdir prepend); unittest imported the overlay | EV (sandbox) |
| E-P7-4 | Break-even arithmetic (thresholds, worker k, execute-to-certify scenarios) | EV (arithmetic) |
| Council | 3 independent designers (static / dynamic / economics lenses). All were the same model family, because cross-family spawns failed (S-162 correlation caveat) | AH |

## 3. The eight architectures

Each architecture has a dedicated file (02–08). This table is the summary.

| ID | Name | Core idea | File |
| --- | --- | --- | --- |
| A | Conservative file-level baseline | changed module → test files via import closure + dialect registry + fixture-path map; run-all on doubt | 02 |
| B | AST static symbol reach | AST diff of the patched file → changed symbols → static reach (inheritance, `_sql` dispatch, registry, constants) → tests | 03 |
| C | NameRTS-inspired name graph | bytecode name/def bipartite graph; CF-style pruning replaced by baseline coverage evidence | 04 |
| D | Hybrid coverage + static (P05 "C3") | per-test line coverage map + shared-variable/class-body rules + fixture open-trace + registry + AST/bytecode no-op check | 05 |
| E | Uncertainty-aware tiers | policy layer over D: tiers T1–T4 decide include / emit / fallback using exact break-even arithmetic, not learned probabilities | 06 |
| F | Score-aware scheduling | given a selection: exact/LPT packing, k sweep 1..8, slack fill; separate from selection | 07 |
| G | Incremental hybrid | D + E + F with build-time caches; per-commit delta against the single pinned base | 08 |
| H | Execute-to-certify (XC), new in P07 | candidate set from D/E; run *cheap* candidates in-box on the patched tree; `[]` if all pass (XC-lite) or prune to observed failures (XC-full); heavy candidates emitted, never run | 08 §6, 14 |

Distinctness (TI): A and B are static-only and differ in granularity (file vs symbol). C is static name propagation gated by dynamic evidence. D is dynamic-first with static patches for coverage blind spots. E changes the *decision policy*, not the dependency model. F changes only *packing*. G changes the *engineering* (what is precomputed). H changes the *source of truth* from "might be affected" to "observed to fail in a faithful replica".

## 4. Comparison matrix (§10). Scores are engineering judgements (1 = worst, 10 = best), not measurements

"Simplicity" is scored inversely to complexity (10 = simplest). "Scoring potential" means the expected rank of the official score *if the architecture is implemented correctly*. It is relative judgement, not a predicted score.

| Criterion | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Safety | 8 | 5 | 6 | 8 | 9 | 10 | 8 | 7 |
| Precision | 2 | 5 | 5 | 8 | 7 | 9 | 8 | 10 |
| CPU cost | 9 | 7 | 7 | 9 | 9 | 10 | 8 | 6 |
| Memory | 9 | 8 | 7 | 8 | 8 | 10 | 7 | 7 |
| Build time | 9 | 8 | 7 | 6 | 6 | 10 | 6 | 6 |
| Runtime | 9 | 7 | 7 | 9 | 9 | 10 | 8 | 6 |
| Simplicity | 9 | 4 | 3 | 6 | 6 | 9 | 4 | 4 |
| Compliance | 10 | 9 | 9 | 9 | 9 | 10 | 9 | 9 |
| Generalization | 7 | 5 | 7 | 7 | 8 | 10 | 8 | 8 |
| Maintainability | 9 | 4 | 4 | 7 | 7 | 9 | 5 | 5 |
| Scoring potential | 2 | 4 | 5 | 8 | 8 | 7 | 8 | 9 |

F is not a standalone selector. Its scores are for the packing layer, which any selector composes with.

### Reasons, per score

**A — conservative file-level baseline**
- Safety 8: import closure + registry + fixture map is a superset at file level. Residual holes: dynamic loading not modelled (static imports alone miss modules for 38/60 test files, E-P5-2b, which is why the registry rule is mandatory) and flaky tests (R-38).
- Precision 2: whole files. The parser file costs 31.14 s and the executor 25.45 s (E-P7-1). Any core edit → run-all (36.8 s) or near it.
- CPU 9: a lookup table and the patch header only; no sqlglot import.
- Memory 9: tiny map.
- Build 9: static import scan, seconds.
- Runtime 9: milliseconds.
- Simplicity 9: smallest design.
- Compliance 10: maps keyed by file path (A1/A4).
- Generalization 7: insensitive to change kind, but it cannot certify no-op edits.
- Maintainability 9.
- Scoring 2: tens of seconds per core edit versus a leader at ≈3.3 s/commit.

**B — AST static symbol reach**
- Safety 5: relies on lexical resolution of dynamic dispatch (`getattr(self, f"{node.key}_sql")`, generator.py:4421, VF), the lazy dialect `__getattr__` (dialects/__init__.py:120–126, VF) and metaclass registries. Each missed rule is a 300 s hole.
- Precision 5: core symbols (`Expression`, `Parser._parse_*`) reach most tests statically (P05 E-P5-3: unpruned propagation saturates at a 53.9–68% median).
- CPU 7: parse two versions of a large file per commit (parser.py is large; measure in X-07).
- Memory 8.
- Build 8.
- Runtime 7.
- Simplicity 4: an equivalence prover plus many dispatch rules.
- Compliance 9: risk that "rules" drift toward edit-kind tables (P3) if tuned on samples.
- Generalization 5: rules are written for patterns seen so far.
- Maintainability 4.
- Scoring 4.

**C — NameRTS-inspired**
- Safety 6: the paper reports 99.6% commits safe *at test-file, affected-test level* (RR, B12, re-aggregated E-P5-6: 498/500). That does not transfer automatically to failing-test level at RWX granularity. Unpruned propagation on sqlglot saturates (E-P5-3/3b), so pruning evidence is required. With baseline coverage as that evidence, C converges toward D.
- Precision 5: precise only with CF-style pruning.
- CPU 7: graph walk measured at 0.21 s for all 60 files (E-P5-3); per commit it is far less, but the graph must be loaded.
- Memory 7: 1.87 MB JSON graph.
- Build 7: 2.66 s build (E-P5-3).
- Runtime 7.
- Simplicity 3: re-implementation of NEM/CF without copying code (licence, D-26).
- Compliance 9.
- Generalization 7: name-based reasoning is change-kind agnostic.
- Maintainability 4.
- Scoring 5.

**D — hybrid coverage + static (C3)**
- Safety 8: per-test baseline coverage satisfies the modification-traversing argument (B02, RR) *under its assumptions*. Blind spots that are not traced (28.7% import-time lines, E-P5-4; class-body tables; fixture files) are closed by explicit rules. Residual: under-attribution bugs, flaky tests and interpreter mismatch.
- Precision 8: a random covered line selects 2.89% of tests on average (E-P5-4). The precision loss concentrates on heavy tests that cover hot paths (UN, X-03).
- CPU 9: the map is loaded and looked up; no sqlglot import is needed.
- Memory 8: map size (UN, to be measured, X-04).
- Build 6: a coverage run of the full suite at build time, ~219 s in the sandbox earlier (P05). That fits in 10 min at 4 cores but is not free. It can also be precomputed and committed (A1) as long as it is regenerated reproducibly.
- Runtime 9.
- Simplicity 6.
- Compliance 9: keyed by code location, not by patch.
- Generalization 7: coverage is measured behaviour, but only of the base revision; new code paths introduced by a patch are not covered (handled by "new code → callers' tests" rules).
- Maintainability 7.
- Scoring 8.

**E — uncertainty tiers**
- Safety 9: the tiers only add tests or trigger fallback.
- Precision 7: T3/T4 inclusions add cost.
- CPU 9, Memory 8, Build 6, Runtime 9: same as D.
- Simplicity 6.
- Compliance 9: thresholds are global constants (A7) derived from scoring arithmetic. There is no per-edit table.
- Generalization 8: unseen change kinds fall into the "unknown" tier → conservative.
- Maintainability 7.
- Scoring 8.

**F — scheduling**
- Safety 10: packing cannot cause a miss.
- Precision 9: exact optimum for small sets, LPT 4/3-bound otherwise (Graham 1969, RR, B24).
- CPU 10, Memory 10, Build 10, Runtime 10.
- Simplicity 9.
- Compliance 10.
- Generalization 10.
- Maintainability 9.
- Scoring 7: the worker-count choice matters at the 2 s level per commit. Break-even k→k+1 needs a total load > 2k(k+1) s (E-P7-1), so k = 1 for almost every non-fallback commit.

**G — incremental hybrid**
- Same model as D + E + F, with extra caches.
- Simplicity 4 and Maintainability 5: the base revision is fixed, so "incremental" state across commits adds machinery with no score value (TI, see 08 §2).
- CPU 8: cache load.
- Scoring 8: no better than D + E + F.

**H — execute-to-certify**
- Safety 7: correctness depends on in-box verdict = grader verdict. Two fidelity hazards are already measured or verified:
  - pytest rootdir shadowing (E-P7-3b, EV);
  - subprocess children that ignore an overlay (`tests/dialects/test_dialect.py:237` runs `subprocess.run(["python", "-c", code])`, VF).
  - Further hazards: flaky tests (R-38), timeouts, environment.
  - XC-lite (only decides `[]` vs the full candidate set) limits exposure to the all-pass case.
- Precision 10: approaches the oracle on cheap candidates.
- CPU 6: 0.17–0.48 s/commit measured in the sandbox, plus test CPU.
- Memory 7: forked children; /tmp is 64 MB, so overlay files must be small (patched files only, symlink the rest).
- Build 6.
- Runtime 6: wall time is still well under 4.5 min.
- Simplicity 4.
- Compliance 9: running tests inside the box is permitted and charged as CPU (08/06 A6); no lookup table.
- Generalization 8: it observes the real effect of any unseen change, provided the candidate set has recall.
- Maintainability 5.
- Scoring 9: removes the 2 s fee on harmless commits. In scenario arithmetic with 40% harmless commits, the net gain is ≈ +29 to +37 s per 60 commits (E-P7-4). That is larger than the current gap between #1 and #5 (14.8 s, E-P7-0). This is arithmetic under stated assumptions, not a forecast.

## 5. What the matrix does and does not say

- It does **not** say H wins. H's safety number is the least certain in the table. It is gated on experiment X-01 (verdict fidelity, file 15).
- The data says the score is dominated by two decisions, not by dependency-model sophistication:
  1. whether harmless commits are answered `[]`;
  2. whether heavy tests leak into the max load.
- Inference from the leaderboard (TI, unverified): the leader's 130.8 on the ≈40-commit practice batch is close to the sample oracle rate (94.351/30 × 40 ≈ 125.8). This is consistent with leaders answering `[]` on most harmless commits. The practice batch is not the sample set, so this is a consistency check only (UN-P7-01).

## 6. Council record (§9)

The council produced three independent hypotheses, each with idea, advantage, risk, evidence, unknowns and Phase 2 experiment. They are summarised here; the full texts are in `evidence/council/`. I did not adopt any of them wholesale.

| Designer lens | Technical idea | Main advantage | Main risk | My verdict |
| --- | --- | --- | --- | --- |
| Static | in-memory apply → AST diff (∅ if identical) → symbol reach (dialect hierarchy, `_sql` dispatch, fixture constants, lazy import graph) → LPT | no build-time test run; deterministic | equivalence prover; core modules reach everything | **Partially adopted**: the AST-identity no-op check (supported for 3/30 samples, all empty). Rejected: a static-only selector. Rejected its argument that in-box execution "costs the same as inclusion": it ignores the 2 s worker fee, and E-P7-3 measured 0.17–0.5 s overhead. |
| Dynamic | `sys.monitoring` per-test traces → candidate superset → symlink overlay → run cheap candidates in forked unittest children → emit observed failures + heavy unrun tests | observes real behaviour; change-kind agnostic | runner verdict ≠ grader verdict | **Adopted as H, with corrections**: XC-lite as the default; mandatory `sqlglot.__file__` assertion; `PYTHONPATH` for subprocess tests; heavy tests never run in-box. |
| Economics | include iff P(fail) > d/300; k = 1 below 4 s; two-pass coverage (normal + shuffled, "once-lines"); subprocess coverage; open/listdir trace; heavy tests priced | ties every choice to the score | its probabilities would have to be estimated | **Adopted**: thresholds as exact arithmetic (E-P7-4), once-line detection, subprocess coverage (ProcessPool at `test_executor.py:176` and `test_optimizer.py:111`, VF) and open-trace. Not adopted: any P(fail) estimate. |

Disagreements that were kept, not averaged away:
- Static vs dynamic on whether to run tests in-box. Resolved by experiment X-01/X-02, not by vote.
- Economics vs dynamic on `[]`. Economics allowed `[]` only for byte-identical code. Dynamic allowed it after an observed all-pass. Kept as tier rule T1 (static no-op) vs T1x (XC-certified), with T1x gated.

### 6b. Required per-hypothesis fields (§9)
| Hypothesis | Evidence | Unknowns | Required Phase 2 experiment |
| --- | --- | --- | --- |
| Static (council) | VF code locations verified (generator.py:4421; dialects/__init__.py:120–126); sample anatomy E-P7-2 | completeness of the dispatch rules; cost of parsing large files per commit | X-05 (static vs coverage recall), X-06 (no-op detector) |
| Dynamic (council) | E-P7-3 overhead; E-P7-3b shadowing (EV); subprocess/ProcessPool sites (VF) | verdict fidelity vs the grader's pytest; flaky rate | X-01, X-01b, X-02 |
| Economics (council) | E-P7-4 exact thresholds; E-P7-1 duration concentration | heavy-test coverage leakage size; build-time budget for two-pass coverage | X-03, X-04, X-07 |

### 6c. Process actually followed (§9 steps), with honest limits
1. **Independent design:** three agents with mandatory, different lenses, given a brief without the dossier (`evidence/council/BRIEF.md`), so they did not start from our C3 candidate.
2. **Alternative proposals:** recorded above.
3. **Technical comparison:** this file §4.
4. **Specialist review and research verification:** I re-checked every code citation the council made against the pinned source (VF, files 03/08). Unsupported claims were rejected (the static designer's "in-box run costs the same as inclusion").
5. **Adversarial challenge:** file 17 §G.
6. **Central decision:** file 17. It was taken by evidence, not by vote.

**Limit:** cross-family models (GPT, Gemini, Grok) could not be started in this environment; the spawn attempts errored. All three designers are the same model family as the orchestrator, so their errors may be correlated (S-162). This is recorded as R-51.
