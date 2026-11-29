# 15 — Red Team and Failure Scenarios

## Failure case 1 — Dynamic dispatch hidden from AST
**Scenario:** Test calls through callback, descriptor, metaclass, monkey-patched attribute or dynamic `getattr`; static call graph misses edge.  
**Impact:** Missed failing test → +300 seconds for commit.  
**Mitigation:** Do not rely on call graph negative evidence; widen on dynamic-risk flags; union coverage/import/fixture evidence.  
**Rejection condition:** Any held-out miss traced to static pruning.

## Failure case 2 — Baseline coverage false negative
**Scenario:** Changed code activates a path not executed during baseline test run; coverage shows no direct relation.  
**Impact:** Test omitted although patch causes failure.  
**Mitigation:** Coverage is positive evidence, not sole exclusion proof; union with structural/import/fixture maps; fallback on changed control or module behavior.

## Failure case 3 — Name collision cascade
**Scenario:** Common name such as `parse`, `visit`, `name`, `sql` matches many code elements.  
**Impact:** Candidate explosion; baseline score advantage evaporates.  
**Mitigation:** Scope-aware names, module/import visibility, conservative pruning only after validation.

## Failure case 4 — Unsafe pruning in NameRTS-style graph
**Scenario:** Context pruning drops path because prior test behavior did not expose a global/shared-state dependency.  
**Impact:** Missed test.  
**Mitigation:** Mark critical/shared/dynamic elements; do not prune without evidence; test interference in sample and stress scenarios.

## Failure case 5 — New/deleted/renamed symbol mapping
**Scenario:** Patch adds a new definition, deletes a module, or renames a path absent from the baseline AST index.  
**Impact:** Changed hunk cannot map to baseline element.  
**Mitigation:** Widen to changed file and importer/coverage scope; full fallback when ambiguous.

## Failure case 6 — Package initializer or import-time side effects
**Scenario:** Changed `__init__.py` or module top-level code changes import side effects/registry behavior.  
**Impact:** Many tests can be affected even without direct symbol calls.  
**Mitigation:** Global-risk path list and broad fallback.

## Failure case 7 — Fixture / conftest / pytest config
**Scenario:** Shared fixture or autouse fixture changes.  
**Impact:** Many tests may fail without source direct references.  
**Mitigation:** Complete fixture consumer maps, explicit fallback for conftest/config changes.

## Failure case 8 — Comment-only patch assumed harmless
**Scenario:** Comment or source annotation affects parser directives, doctests, source introspection, encoding/type/lint or hidden semantics.  
**Impact:** Empty selection misses failing test.  
**Mitigation:** Official challenge says comment-only changes are not promised harmless; do not skip solely based on changed-line classification.

## Failure case 9 — Worker over-parallelization
**Scenario:** Scheduler always uses eight workers.  
**Impact:** Adds 2 seconds per worker without sufficient makespan reduction.  
**Mitigation:** Evaluate all k and minimize `B_k/1000 + 2k`.

## Failure case 10 — Real multiprocessing mistaken for virtual workers
**Scenario:** Product launches child processes for each scoring worker.  
**Impact:** Actual CPU rises, process cap/limits risk, but scorer only requires worker lists.  
**Mitigation:** Use deterministic virtual partitions; no OS workers required for simulated scheduling.

## Failure case 11 — AST/name index license or compliance ambiguity
**Scenario:** Static maps are stored beyond categories explicitly named by rules; NameRTS runtime accessed-name metadata may not be treated as permitted coverage.  
**Impact:** Organizer questions/disqualification risk.  
**Mitigation:** Keep metadata provenance clear, ask organizer, ship only approved baseline maps unless clarified.

## Failure case 12 — Runtime package or data mismatch
**Scenario:** wrong sqlglot commit, Python version, stale map, test numbering mismatch.  
**Impact:** selection incorrect or output invalid.  
**Mitigation:** Build manifest with commit hash, interpreter/tool versions and checksums; startup validation; full fallback on mismatch.

## Strongest argument against G-Lite

G-Lite may be an overengineered system for a 30-sample benchmark and a small codebase. The baseline maps could already provide the best achievable score; graph/AST processing might add CPU, implementation defects and compliance ambiguity without meaningfully reducing simulated seconds. The P03 visible leaderboard suggests strong solutions score far below the 1,614.1-second baseline, but leaderboard scores do not reveal their implementation. The only honest resolution is staged ablation.

## Red-team kill-switch

If A+E already reaches a competitive and stable score, or if B/C additions do not improve the official score on held-out commits while maintaining zero added misses, do not integrate those layers.
