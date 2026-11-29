# 12 — ADVERSARIAL EXPERIMENT CATALOGUE (CATEGORIES A–L)

P10 FILE 12 | OWNER: AG-7 (catalogue) + AG-4 (attack adjudication) | 2026-11-21
Protocol P10 §14. These experiments ATTEMPT TO DISPROVE the architecture. ID discipline
(D-049 central ledger): new IDs E-120..E-155 allocated by P10; inherited IDs E-100..E-109
(ADV-01..ADV-20) and all other P05/P07/P09 blocks are reused where they already cover a
mechanism — no duplicate claims. STATUS: every experiment below is PLANNED; none executed;
no RESULT fields exist. "Success condition" = the ATTACK succeeds (the architecture fails).

---

## §1 Category → experiment map

| Category (P10 §14) | New experiments | Inherited coverage |
| --- | --- | --- |
| A Static-analysis blind spots | E-120..E-124 | E-41 battery (dynamic features), E-11 |
| B Graph relationship failures | E-125..E-128 | E-103 (cycles/unknown), E-101 (delete) |
| C Coverage relationship failures | E-129..E-131 | E-45 (map completeness), E-58 (ablation) |
| D Dynamic Python cases | E-132..E-135 | E-104 (getattr), E-102 |
| E Multiple-file / renamed-file changes | E-136..E-138 | E-101 (rename), E-136 extends |
| F Selection safety cases | E-139..E-141 | E-49 mutant gate, E-14 corpus replay |
| G Worker imbalance cases | E-142..E-143 | E-70..E-78 scheduling benchmarks |
| H CPU and memory stress | E-144..E-145 | E-79..E-85 profiling |
| I Malformed patch cases | E-146..E-147 | ADV-01/02 (E-100), E-30 rejection parity |
| J Output-contract failures | E-148..E-149 | E-27..E-34 battery, ADV-17 |
| K Reproducibility failures | E-150 | E-94..E-99 determinism |
| L Unseen-category generalization | E-151..E-155 | E-86..E-93 generalization plan |

## §2 Experiment specifications (all PLANNED)

### A — Static-analysis blind-spot experiments

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-120 | Function-level/conditional import hidden from scan | patch adds import inside function; version-gated import branch | import edge missing → under-selection | mutated corpus replay vs official failing sets (E-35 protocol) | fully compliant (pin maps + live patch analysis) | any replay miss attributable to conditional import | whole-tree AST walk asserted; edge-union fallback |
| E-121 | Wildcard import edge blast / annotation-only edges | `from x import *`; `if TYPE_CHECKING` imports | over-selection (cost) or wrong-direction edges | edge census diff vs expectation | compliant | measurable precision loss > agreed band | resolve wildcards to module edge; exclude TYPE_CHECKING from runtime graph |
| E-122 | Name binding wrong under shadowing/alias | duplicate names across scopes; `import a as b` | edge to wrong definition | duplicate-symbol fixtures with asserted owner sets | compliant | any narrowed selection on an ambiguous name | Visible scoping strictness; ambiguity → module tier (COR-01) |
| E-123 | Same as E-121 variants (multiline constructs, decorators on functions) | decorator-stacked functions | refinement drops a needed test inside file | intra-file refinement corpus (E-17 lineage) | compliant | any corpus miss inside selected files | refinement soundness rules |
| E-124 | Relative import resolution failure | package-relative imports in changed modules | wrong module attribution | package-context fixtures | compliant | any unresolved relative import treated as resolved | unresolved → module tier |

### B — Graph relationship failures

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-125 | Re-export chain / edge direction / cycle failure | a.f→b.f→c.f chains; diamond; cyclic imports | closure hole or inversion | diamond+cycle fixtures with asserted closures | compliant | any missing transitive importer | build-time full closure asserted (GF-03/05/06) |
| E-126 | Global-mutation widening fails | module-global written at import; `globals()[name]` | importers not widened | global-state battery | compliant | any importer test omitted on global change | mutation trigger widens ALL importers |
| E-127 | Fixture graph holes | nested conftest chains; autouse fixtures | fixture-dependent tests missed | nested-conftest fixture with ground truth | compliant | any fixture-reaching test omitted | conftest directory closure + request-string edges |
| E-128 | Closure completeness / staleness | deep chains; artifact built at different pin | closure hole; stale metadata used | depth-fixtures; integrity mismatch injection | compliant | closure test failure or staleness accepted silently | integrity header check → defensive mode (GF-11) |

### C — Coverage relationship failures

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-129 | Hub-test concentration distortion | coverage census of heavy hub files (parser/optimizer) | plan floors from heavy files | hub concentration stats on A1 | compliant (measurement) | mis-planned budgets from hub ignorance | cost-aware conservative-expansion ladder (COR-09) |
| E-130 | Coverage marginal value vs import superset | A1 vs import-closure-only comparison on replay | redundant layer or hidden gap | ablation diff (E-58 protocol mirror) | compliant | wrong layer-rank decision from assumed roles | re-rank artifacts per measured roles |
| E-131 | Missing coverage records accepted silently | test absent from A1 (simulated collection crash) | structural fill missing | record-less test injection | compliant | record-less test silently excluded | build asserts collection count == tests.json count; structural fill (COR-07) |

### D — Dynamic Python cases

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-132 | Computed-name reflection | getattr/setattr/importlib with computed names | no static edge | reflection battery vs corpus | compliant | any miss with computed-name root cause | trigger tier + documented residual |
| E-133 | Decorator/inheritance/registry dispatch | decorator registrations; subclass dispatch; string registries | dispatch target missed | decorator+inheritance batteries | compliant | any miss attributable to dispatch | string-literal registry edges; class inverse edges |
| E-134 | Indirect calls; runtime-created deps | callbacks, operator overloads, tmp_path-written modules | invisible dependencies | indirect-call battery | compliant | any miss with runtime-created root cause | documented residual + frequency gate |
| E-135 | sqlglot-style registry dispatch at scale | dialect/tokenizer string-keyed registries (pin-specific) | names-as-data blindness | registry census + corpus replay | compliant | miss on registry-touched change | registry completeness audit (E-153 pair) |

### E — Multiple-file and renamed-file changes

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-136 | Multi-file interaction; rename semantics | 2-file interaction pairs; pure-rename patches | interaction miss; string refs broken | interaction+rename corpora | compliant | any miss on labeled variants | multi-file core rule (+1 ring); rename-as-delete+add closure |
| E-137 | Rename-only patches | similarity-index renames | delete closure missing | rename corpus | compliant | importer test omitted after rename | COR-04 rename rule |
| E-138 | Binary/mode-only changes | binary diffs; chmod-only patches | mis-classification | malformed battery | compliant | wrong tier or crash | structural-unknown tier |

### F — Selection safety cases

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-139 | Insurance + monkeypatch safety | changed module import-fails; patched attributes | importer files not selected | import-failure battery | compliant | any importer file omitted on import risk | insurance rule asserted as invariant |
| E-140 | Config→SUITE trigger + fire-rate economy | pyproject/pytest.ini/conftest patches; trigger census | hidden global effects OR habitual SUITE | config battery + fire-rate measurement | compliant | missed test on config change OR fire-rate > ~3/30 | trigger set fixed both ways |
| E-141 | Gate discipline on out-of-path/no-op commits | dead-code changes; comment-class patches (analysis-derived, not kind-keyed) | silent empty plan; gate miscalibration | gate trace audit + replay | compliant | any empty plan outside re-derived θ0 conditions (COR-03) | per-plan-cost θ0; never silent empty |

### G — Worker imbalance cases

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-142 | LPT-vs-improved scheduler gap on replay selections | 65 realistic selections (script p10_desk_arithmetic.py) | argmin mis-choice, ≤2,000 ms/commit | deterministic replay of cost arithmetic | compliant | correction not adopted despite measured gap | COR-02 exact-W≤2 + bounded local search |
| E-143 | Scheduler CPU cost of correction | same selections, runtime-measured | correction costs more CPU than it saves | CPU attribution | compliant | scheduler CPU > 5 ms/commit budget | pass-bounded local search |

### H — CPU and memory stress cases

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-144 | WC-1..WC-5 worst cases (08_ §2) | 60 messy commits; defensive mode; full-suite plans | CPU/wall/RSS breach | E-79/E-85 instrumentation | compliant | any budget breach without legal degradation | breach ladders (08_ §3) |
| E-145 | Watchdog behavior at wall deadline | simulated deadline exhaustion | invalid output under pressure | deadline injection | compliant | any invalid line emitted by watchdog | safe-plan watchdog invariant |

### I — Malformed patch cases

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-146 | Parser robustness battery (extends ADV-01/02) | truncated hunks; unknown git idioms; 0-byte patches | crash → missing_commit (COR-05 relevance) | chaos fixtures F1..F11 | compliant | any invalid/missing output line | directory-first enumeration (COR-05) |
| E-147 | Scorer rejection-parity fuzz extension | fuzzed outputs against kit score.py semantics | local scorer divergence | E-30 corpus extension | compliant | parity failure on any rejection code | scorer regression battery (R-035) |

### J — Output-contract failures

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-148 | Emitter contract battery extension | BOM, NaN/Infinity, extra keys, floats, dup tests, 9 workers | voided run | adversarial emitter inputs | compliant | any rejection code produced on a legal plan | M9 assertions (already specified — verify) |
| E-149 | ID-keying drift | final-shaped tests.json with reordered/extended entries | unknown_test / corrupt join | live-vs-snapshot drift test | compliant | any artifact keyed by number surviving renumber | COR-06 ID-keyed maps + live join |

### K — Reproducibility failures

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-150 | Byte-identical plans across 3 runs; CPU spread | full replay ×3 | nondeterminism (hash seeds, dict order) | byte-diff of outputs; spread stats | compliant | any byte difference between runs | determinism architecture (E-94..E-99 companion) |

### L — Unseen-category generalization cases

| ID | Attack objective | Input characteristics | Expected vulnerability | Detection method | Compliance | Attack success condition | Required correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-151 | Signature/inheritance generalization | signature-change and inheritance corpora (synthesized) | refinement or edge blindness | corpus replay (self-consistency + sample ground truth where available) | compliant | any LG-1 violation | widen-on-header-change rules |
| E-152 | Module add/delete/refactor corpora | synthetic add/delete/move patches | closure holes | corpus replay | compliant | any LG-1/LG-2 violation | new-file/delete rules (COR-04) |
| E-153 | String-literal registry completeness | census of module-path/registry strings in pin | registry edge gaps | census audit vs A7 | compliant | reachable-by-string module not registered | A7 completeness rule |
| E-154 | Zero-fail commit behavior | the 12/30 zero-fail commits replayed | plans too fat on no-ops | replay cost decomposition | compliant | systematic over-selection on no-ops without gate coverage | gate economics re-derivation (COR-03) |
| E-155 | Added-test-file probe | synthetic patch adding a test file (OFFLINE probe only — no submission) | official handling not specified | offline scorer-semantics analysis | compliant (offline; no hidden-answer derivation) | architecture relies on not-specified behavior | conservative posture (01_ §4 last row) |

## §3 Anti-fabrication and compliance notes

- Every experiment above is PLANNED; the catalogue contains no RESULT fields and claims no
  reproduction (D-050).
- No experiment derives or stores hidden patch→failing-test answers; ground truth is used
  ONLY in the two officially shipped forms (30-sample answers for replay; self-generated
  corpora elsewhere) per R-037/E-91.
- Compliance column is "compliant" for all: every experiment runs at dev/build time on
  permitted artifacts + synthetic inputs; none executes at competition runtime.
- Priority: F and J blocks are P0 (safety and validity); B/D next (P1); the rest P1/P2 per
  D-053 cut order — the mutant-corpus safety gate (E-49) and contract batteries (E-27..E-34)
  are never cut.

STATUS: 36 new experiments specified (E-120..E-155), 12 categories complete, all PLANNED.
