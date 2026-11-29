**Agent A1 — Research Lead & Track Intelligence**
**P10 — RWX Adversarial Council, Red-Team Challenge & Architecture Stress Testing**
**Date:** 2026-11-21 | **Status:** COMPLETE (all attacks are THEORETICAL — zero experiments executed)

---

## HONEST FRAMING BEFORE THE AUDIT

Two things up front, because P10 demands them:

**1. I am one agent, not seven.** The protocol asks for "seven independent red-team investigations" followed by a "council challenge" where I "challenge at least two peer conclusions." **I cannot do Stage B.** There are no other agents in this chat. What I can do honestly is Stage A — an independent red-team of the H2 architecture that **I myself proposed** in P07/P08/P09. That is the closest defensible analogue. Anything else would be inventing peers.

**2. I have not executed a single experiment.** Every attack below is labeled **THEORETICAL** unless it derives directly from [PROTOCOL] text. No benchmark, no build, no scorer run, no Docker image exists.

**The verdict up front:** **MODIFY PRIMARY toward the backup.** H2 as specified in P08 is over-engineered for the evidence we actually have. The simpler A+E+F architecture should be the default until E7 (head-to-head) proves H2 earns its complexity. This is not a retreat — it is the correct red-team outcome, and it is consistent with P07 §L's own strongest counterargument.

---

## A. COMPLIANCE MATRIX

| H2 component | Permitted? | Evidence | Disqualification risk |
|---|---|---|---|
| Coverage map from pinned commit | **Yes** | [PROTOCOL]: "Running sqlglot's tests during build to make coverage and import maps is allowed and charged" | Low |
| Import map from pinned commit | **Yes** | Same sentence | Low |
| Fixture map from pinned commit | **Unclear** | [PROTOCOL] lists "coverage and import maps" explicitly; fixture map is not named | **Medium — must clarify with organizers or restrict to a subset of the import map** |
| Symbol graph from AST | **Unclear** | Not named in [PROTOCOL]; a static analysis artifact, not a patch-specific answer | Medium |
| Patch→test lookup | **Prohibited** | [PROTOCOL]: "answers worked out ahead of time and looked up by patch or kind of edit" | **Disqualification** |
| Kind-of-edit→test lookup | **Prohibited** | Same | **Disqualification** |
| Calibration using sample answers | **Gray** | Sample answers are shipped for the sample set; calibrating Tier 3/4 thresholds may or may not be permitted | **Medium — unresolved** |
| Build-time CPU | **Charged** | [PROTOCOL]: "Your program's CPU seconds are added to the total, and running sqlglot's tests while you decide is allowed and charged here" | **High — must measure E1b** |
| Runtime network | **Prohibited** | [PROTOCOL] | Low if we don't use it |

**Red-team finding C1:** The fixture map's permissibility is **not clearly established** by the pasted protocol text. The safest resolution is to fold fixture relationships into the import graph (a fixture is imported by the test module, so it appears as an import edge) rather than shipping a separate fixture map. This reduces the compliance surface without losing the fallback trigger.

**Red-team finding C2:** The build-time CPU charge is the single most consequential unresolved compliance question. If build-time CPU is charged at the same rate as runtime CPU, a 5-minute coverage run adds **300,000 ms** to our score — exactly one miss penalty's worth, on every single submission. E1b must answer this before anything else is built.

---

## B. MISSED-TEST FAILURE CATALOGUE (the highest-consequence attacks)

For each attack: **trigger → why H2 misses it → which module should catch it → is detection possible from permitted info → required fallback → validation experiment.**

| ID | Attack | Trigger | Why H2 misses it | Catcher | Detectable? | Fallback | Experiment |
|---|---|---|---|---|---|---|---|
| **M1** | Coverage map is stale | Build used a different sqlglot commit than runtime | M3 changed-symbol IDs won't match coverage_map keys | M7 | Yes — hash the commit at build and at load; raise on mismatch | Full-suite fallback | E1b |
| **M2** | Symbol-to-line mapping is off by one | Decorator `@foo` on line N, function def on line N+1 | Coverage map records line N executed; AST walker maps line N to the decorator, not the function | M3 | Yes — map both lines to the symbol, or map the whole block | Tier 3 | E3, E5.1 |
| **M3** | Dynamic dispatch | `getattr(self, name)()` where `name` is computed | No static edge from caller to callee | M5 | **No** — undecidable statically | Tier 4 for any file with `getattr` / `setattr` | E5 extended |
| **M4** | Monkey-patching | Test or fixture does `module.func = replacement` | Symbol graph has original `func`, not the replacement | M5 | **No** — undecidable | Tier 4 for any file that assigns to a module attribute | E5 extended |
| **M5** | Metaclass / `__init_subclass__` | New subclass registration | Name graph has the subclass, not the registration side-effect | M5 | Partially — detect `type(...)` and `__init_subclass__` as trigger keywords | Tier 4 | E5 extended |
| **M6** | SQL string fixture change | Patch modifies a `.sql` fixture used in golden-file tests | No Python symbol change; import graph doesn't model fixture content | M7 | Yes if fixture_map covers it, **no if fixture_map is dropped for compliance** | Tier 4 for all non-Python file changes | E5.3 |
| **M7** | Multi-file change with shared fixture | Two `.py` files and one fixture change together | Individual files map cleanly; fixture dependency not modeled | M7 | Yes if fixture_map exists | Tier 4 if fixture changed | E5.4 |
| **M8** | Rename across modules | Module A renamed to B; importers updated | Import graph built at pinned commit has A; post-patch has B | M2/M3 | Yes if M2 parses `rename from`/`rename to` | Tier 4 for renamed files | E5.4 |
| **M9** | Conditional definition | `if TYPE_CHECKING: def func(): ...` | Static AST walker sees both branches; runtime sees only one | M5 | Yes — but presence in graph may over-select | Tier 2 handles it (safe direction) | E9.2 |
| **M10** | Wildcard re-export | `from a import *` in `b.py` | Symbol graph has no explicit edge from `b` to `a`'s symbols | M3 | Yes — detect `import *` as trigger | Tier 4 for any module with wildcard import | E5 extended |
| **M11** | Conftest.py fixture change | `conftest.py` fixture modified | `conftest.py` isn't a test file; not in file_to_tests | M7 | Yes if conftest in fixture_map | Tier 4 for conftest changes | E5.3 |
| **M12** | Import-time side effect | New module imported at top of another module; importing triggers registration | Importer test may never call the imported module's function, but side effect runs | M5 | Yes if import graph is transitive (not just one-hop) | Ensure import reachability is **transitive** | E9.3 |

**Red-team finding M-A:** The most dangerous attacks are **M3, M4, M5, M10** — all forms of dynamic Python behavior that no static analysis can fully catch. **H2's safety depends entirely on Tier 4 being broad enough to cover them.** Tier 4 must trigger not only on parse failures and fixtures, but also on the presence of `getattr`/`setattr`/`import *`/`__init_subclass__`/metaclass definitions in the **changed file**. This is a **specification tightening of P08**, not a new architecture.

**Red-team finding M-B:** **M12** reveals a subtlety in P08's import graph: if it is one-hop only, it misses transitive import-time side effects. The import graph must be **transitive by construction** (a closure over `imports(module)`), or the scheduler must traverse it transitively. **This is a correction to P08 §C.2 M4.**

---

## C. PYTHON STATIC-ANALYSIS BLIND SPOTS

| Blind spot | Consequence | Covered by H2? | Correction required |
|---|---|---|---|
| Shadowed variables | Name graph links wrong symbol | Partially (context pruning) | Ensure context includes scope |
| Aliased imports (`import x as y`) | Symbol graph keyed on original name only | No | Normalize aliases at build time |
| Re-exported symbols (`a → b → c`) | Import graph is one-hop | No | Make import reachability transitive |
| Wildcard imports | No explicit edges | No | Detect and trigger Tier 4 |
| Conditional imports (`if x: import y`) | Both branches in AST | Yes (safe direction) | No change |
| `exec` / `eval` | Completely opaque | No | Detect keyword; trigger Tier 4 |
| Decorator registration (`@register(...)`) | Side effect invisible to AST | Partially (NameRTS pattern) | Add regex-based decorator detection |
| Async functions | AST handles them | Yes | No change |
| Relative imports | AST handles them | Yes | No change |
| Type annotations with forward references | AST handles them | Yes | No change |

**Red-team finding S1:** The alias normalization (P3) and transitive import reachability (P4) are **missing from P08** as written. Without them, H2 can miss tests on any codebase that uses `from a import b as c` patterns — which sqlglot almost certainly does. **This is a P08 correction, not a P10 rejection** — but it must be implemented before E4.

---

## D. GRAPH ENGINEERING FAILURES

| Attack | Mechanism | H2 defence | Sufficient? |
|---|---|---|---|
| Cycle in symbol graph | `a` references `b`, `b` references `a` | BFS visited-set prevents infinite loop | **Yes** — P08 §C.2 specifies visited set |
| Over-broad edges from common names | `parse` defined in 12 modules | NameRTS context pruning | **Partially** — AST-only graph has no context pruning (AD-09 rejected NameRTS) |
| Missing edge from `super().method()` | Implicit parent class call | Inheritance not modeled | **No** — Tier 4 must trigger on `super()` |
| Missing edge from `@property` | Decorator hides attribute access | Coverage map catches it (execution) | Yes if covered; no if uncovered |
| Duplicate symbols (same name in class and module) | Symbol graph keyed only by name | Not de-duplicated | **No** — need qualified names |
| Stale graph after patch | Graph built at pinned commit, patch applied | Patch changes symbols; graph still has originals | Yes — Tier 3 fallback when symbol not in graph |

**Red-team finding G1:** **Qualified names are mandatory.** P08's symbol graph uses `dict[int, list[int]]` with "integer symbol IDs" but doesn't specify that the ID encodes `(module, class, name)`. Without qualification, `Parser.parse` and `Tokenizer.parse` collide. **P08 correction: symbol IDs must be `hash(module.qualname)` at build time.**

**Red-team finding G2:** **`super()` calls are not modeled in P08's AST graph.** A method that overrides a parent and calls `super().method()` will not have an edge to the parent method's usages. Tier 4 must trigger on any changed symbol in a class that has a `super()` call. **P08 correction.**

---

## E. COVERAGE AND DEPENDENCY RELIABILITY

| Claim about coverage | Actually proves | Does NOT prove | H2 response |
|---|---|---|---|
| Test executed symbol S | The test ran code path that touched S | The test would fail if S changed | This is the *only* signal for direct impact — accept it |
| Test did NOT execute S | Test never touched S **in the observed run** | Test could not fail if S changed (conditional path, mutation) | Tier 2/3/4 catches via graph |
| Coverage at line level | Exact line executed | Which symbol that line belongs to | AST line-to-symbol mapping — **off-by-one risk (M2)** |
| Coverage at file level | File was executed | Which function within the file | Too coarse; P08 chose symbol level |

**Red-team finding COV1:** Coverage proves **execution**, not **causation**. A test that executes a changed line but doesn't assert on the changed behavior can't fail. A test that does not execute a changed line but does execute a related line that's affected by the change **can** fail. This is why H2 layers coverage with graph — but the layering is **additive (union), not intersection**, which means we err toward over-selection. **This is correct for safety, expensive for cost.**

**Red-team finding COV2:** **The coverage map is stale the moment sqlglot's tests run.** If sqlglot's test suite modifies sqlglot source (some tests do — e.g., temporary monkey-patching), the recorded coverage may not match the actual behavior at scoring time. **Detectable only by E16** (determinism check on real runs).

---

## F. SCORING AND OPTIMIZATION ATTACKS

### F.1 The build-time CPU charge is catastrophic if active

[DERIVED from PROTOCOL] If build-time CPU is charged at runtime rates:
- 8-minute coverage-instrumented test run = **480,000 ms** of CPU
- That is **1.6× one miss penalty**
- Across a 30-commit batch, this could add **~16,000 ms per commit** to the score
- Our claimed ~60% cost reduction (from ~1,600s to ~640s) could shrink to **~1,120s** — still a 30% improvement, but far below what H2's precision was supposed to deliver

**This is a design-altering risk.** If E1b confirms build-time CPU charge, the correct response is to **drop coverage entirely** and use Backup A+E+F (AST graph + tier fallback + LPT, no coverage run). The cost of building A+E+F is ~90 seconds of AST parsing — negligible CPU.

**Red-team finding F1:** The primary architecture may be **dominated by its own build cost** if the scorer charges build CPU. P07's weighted scorecard did not include build-time CPU as a factor. **This is a P07 scorecard error.**

### F.2 The 8-worker myth is already corrected

P08 §F already chose per-commit k. **No attack found.** [DERIVED] LPT over k=1..8 minimizes `makespan + 2000k`. This is the only component where H2 has a clear, provable advantage over naive approaches, and it's free.

### F.3 Load imbalance from duration rounding

[PROTOCOL] specifies durations are 3 decimal places, converted to integer ms by rounding. If sqlglot's tests have many short durations (e.g., 0.001 s → 1 ms), the makespan calculation is dominated by a few long tests. **LPT's approximation ratio (4/3 − 1/(3k)) assumes uniform distribution.** With heavy-tailed distributions, LPT can be worse. **Red-team finding F3:** E10 should explicitly test heavy-tailed distributions; if LPT underperforms, use a variant that reserves the longest test first (which LPT does by construction) but uses a tighter bound for the tail.

### F.4 Selection over-expansion under "never remove"

P08 §C.2 M7: "Never removes; only adds." This is safe by construction but **can balloon cost** if Tier 3 triggers on most commits. E6's 30% trigger threshold is [DESIGN], not [DERIVED]. If Tier 3 actually triggers at 50%, H2's cost savings halve. **Red-team finding F4:** If E6 shows >30% trigger rate, AD-01 (H2 primary) should be reconsidered before E7 runs — no point comparing architectures whose base cost is wrong.

---

## G. UNSEEN-CHANGE GENERALIZATION

| Change kind | H2 behaviour | Blind spot | Requires fallback? |
|---|---|---|---|
| Function body only | Tier 1 | None | No |
| Function signature change | Tier 1 ∪ Tier 2 | Callers that pass wrong args | **Yes** — call-site expansion |
| Class method change | Tier 1 ∪ Tier 2 | Subclass overrides | **Yes** — subclass expansion |
| Inheritance change | Tier 2 | Parent-to-child edges | **Yes** — inheritance edges |
| Import change | Tier 2 | `import *` | **Yes** — wildcard detection |
| Shared variable change | Tier 2 | None | No |
| Global state change | Tier 2 | None | No |
| Multi-file change | Union of individual selections | Cross-file dependencies | **Yes** — check E5.4 |
| Module addition | Not in any graph | New module unknown to symbol graph | **Yes** — Tier 4 for new modules |
| Module deletion | Graph has stale edges | Deleted symbols map to nothing | **Yes** — Tier 4 for deletions |
| Rename | Old name in graph, new name in patch | Symbol ID mismatch | **Yes** — M8 |
| Refactor (move between files) | Symbol appears deleted from source, added to dest | Both trigger Tier 3/4 | **Yes** |
| Cross-module dependency change | Import graph change | If import graph is one-hop, misses | **Yes** — G1/P4 |
| Decorator change | Detected by AST | Registration side-effects | **Yes** — decorator registry detection |
| Dynamically resolved reference | Invisible to static | Entirely | **Yes** — detect `getattr` etc. |
| Change outside coverage paths | Coverage map misses | Entirely | **Yes** — Tier 3 module fallback |

**Red-team finding U1:** The generalisation test plan in P09 §J (E14, E15) is **necessary but not sufficient**. It should include:
- **E15 extended:** one synthetic patch for **each row** in the table above (13 additional patches, not just 10)
- **Explicit Tier 4 trigger list:** `getattr`, `setattr`, `import *`, `eval`, `exec`, `__init_subclass__`, `type(...)` (metaclass), `super()`, module deletion, module addition

Without these, E5 will pass while the final fails. **E5 is a sample, not a guarantee.**

---

## H. CPU, MEMORY, RUNTIME FAILURES

| Concern | Estimate | Risk | Mitigation |
|---|---|---|---|
| Parse 4 artifact files (17 MB JSON) | ~0.2 s [DESIGN] | Low | Use `orjson` if available; else `json` is fine |
| Symbol graph BFS | O(V+E) with V~6k | Medium if graph density is high | Cap BFS at 2 hops; then Tier 3 |
| Serialization overhead | ~10 ms/commit | Low | `json.dumps` with `separators=(',',':')` |
| Python startup | ~50 ms | Low | N/A |
| Total CPU per commit | ~100–500 ms [DESIGN] | **If makespan is ~20s, this is 0.5–2.5%** — under 5% threshold | E11 measures; precompute if over |
| Peak memory | Artifacts ~17 MB + BFS working set ~50 MB [DESIGN] | Low under 4 GB | E11 measures |
| Per-commit time | ~500 ms [DESIGN] × 30 commits = 15 s | Low under 180 s | E11 |

**Red-team finding R1:** **P08's 5% CPU threshold may be too strict.** If we are on a small makespan per commit (say 15 s after selection), 5% is 750 ms. Our BFS + JSON load + serialize is probably 300-500 ms per commit — under threshold. But if selection is *very* aggressive and makespan drops to 5 s per commit, 5% is 250 ms, and we might exceed. **The 5% threshold is not a fixed rule; it's a tradeoff.** The correct rule is E10: only include analysis whose CPU cost is < `300000 × (miss reduction)` — which is the F1 threshold again. If the analysis CPU cost exceeds the miss-probability reduction it buys, drop it.

**Red-team finding R2:** **Startup overhead is paid once.** Loading 17 MB of artifacts takes ~200 ms total, not per commit. The per-commit cost is just BFS + selection + scheduling, ~50-100 ms. So the true per-commit CPU is smaller than feared. **This correction to P08 makes H2 more viable, not less.**

---

## I. AGENTIC SYSTEM FAILURES (the seven modes)

| Failure mode | Evidence it could happen | Mitigation |
|---|---|---|
| Council produces 3 identical architectures | Same model, same prompt → same answer | Use different models for hypothesis generation (GPT vs. Claude vs. Kimi) |
| Hierarchical agent produces contradictory module implementations | A2 builds graph A, A4 builds selector expecting graph B | Explicit module contracts (P08 §C.2) + integration test |
| Context loss across sessions | No persistent memory if Claude-Mem fails | Git-backed ledgers are the fallback |
| Model routing errors | Frontier model used for a trivial task | P06 §D routing matrix |
| Skill incompatibility | Graphify fails on sqlglot's dynamic constructs | E3 build test |
| Duplicate implementation | Two agents build the same module | A4 is sole merger; task DAG prevents overlap |
| Uncontrolled recursion | Agent delegates to itself | 2-hour checkpoint rule (P06 §H.3) |
| Agent-produced code passes review but fails tests | Frontier model writes plausible but incorrect code | E4 is the gate, not review |
| Overengineered infrastructure | 7 modes + 7 agents + 7 protocols | This P10 verdict |
| **Agentic overhead exceeds value** | The 7 modes consumed more time than they saved | Honest self-assessment: the actual product could be built by one agent in 5 days |

**Red-team finding A-F1:** **The seven modes are entirely development-time.** The product doesn't use them, doesn't need them, and would be disqualified if it did. This is correct (P06 §M). But it means **every hour spent on agentic infrastructure is an hour not spent on E4/E5/E7**. P06 §N's 16-hour P0–P1 estimate is defensible but should not be allowed to grow. If by Day 3 of Phase 2 the infrastructure isn't done, drop the rest and build the product by hand.

**Red-team finding A-F2:** **The council of Kangs is overprovisioned for this problem.** The selector is a single Python script with ~10 modules. It does not need three independent model hypotheses. One strong architect model plus one adversarial reviewer is sufficient. The "three hypotheses" pattern in P06/P07 was **defensive against groupthink that doesn't exist in a single-agent setup**. For a two-week competition, one architect + one reviewer + benchmark loop is the correct configuration.

---

## J. LICENSE AND SOURCE COMPLIANCE

| Component | Source | License | Reuse allowed? |
|---|---|---|---|
| sqlglot | tobymao/sqlglot | MIT [TRAINING — verify] | Yes, but we don't ship sqlglot code; we ship selection logic |
| NameRTS idea | arXiv paper | Apache 2.0 reported [PROTOCOL] | **Reimplement from paper**; do not copy code |
| PyCG | vitsalis/pycg | Apache 2.0 [TRAINING] | Dev-time only |
| coverage.py | nedbat/coveragepy | Apache 2.0 [TRAINING] | Build-time only; map is data |
| pytest | pytest-dev/pytest | MIT [TRAINING] | Build-time only |
| Graphify | rektbuilds/graphify | MIT [from earlier protocol] | Dev-time only |
| Claude Code | Anthropic | Proprietary | Dev-time only |

**Red-team finding L1:** The Buildathon requires MIT release of competition work [PROTOCOL]. **No third-party code should be shipped in the image.** Our product should be original Python + data files only. If we reimplement NameRTS's algorithm, we should cite the paper in a NOTICE file — but the code is ours.

**Red-team finding L2:** **The fixture_map's license is the fixture data's license.** If we extract fixture names from sqlglot's tests, the resulting map is derived data. sqlglot's fixtures are MIT-licensed [TRAINING], so it's fine — but the map should carry a NOTICE referencing sqlglot's MIT license. **P08 correction: add NOTICE file to product directory.**

---

## K. FMEA REGISTER (top 15 items, qualitative)

| ID | Failure | Severity | Detectability | Risk class | Mitigation | Validation |
|---|---|---|---|---|---|---|
| FMEA-01 | Missed test on unseen change kind | **Catastrophic** | Hard (only caught on final) | **Critical** | Tier 4 triggers on 10 keyword categories | E5, E15 extended |
| FMEA-02 | Build-time CPU charged heavily | **Catastrophic** | Easy (E1b answers) | **Critical** | Drop coverage if true | E1b |
| FMEA-03 | Coverage run >10 min | High | Easy | High | Backup A+E+F | E12 |
| FMEA-04 | Symbol ID collision (`Parser.parse` vs `Tokenizer.parse`) | High | Medium | High | Qualified names in symbol IDs | E3 |
| FMEA-05 | `import *` causes missed dependency | High | Medium | High | Tier 4 trigger on wildcard | E5 extended |
| FMEA-06 | Tier 3/4 trigger rate >50% | High (cost) | Easy | High | Switch to Backup | E6 |
| FMEA-07 | Nondeterministic output | Catastrophic | Easy | High | Sorted iteration; E16 | E16 |
| FMEA-08 | Artifact size >20 MB | High (compliance) | Easy | Medium | Compress; E13 | E13 |
| FMEA-09 | Fixture map may be non-compliant | Medium | Easy (ask) | Medium | Fold into import graph | C1 resolution |
| FMEA-10 | Coverage proves execution, not causation | Medium (over-selection) | Hard | Medium | Accept cost; it's safe direction | E9.1 |
| FMEA-11 | Mutation of sqlglot source during test run | Medium | Hard | Medium | E16 determinism check | E16 |
| FMEA-12 | Docker image build fails | Catastrophic (no submit) | Easy | Medium | Test build early; E12 | E12 |
| FMEA-13 | Agent coordination overhead | Medium (time loss) | Hard | Medium | Drop to 2-agent mode if Day 3 not done | — |
| FMEA-14 | LPT underperforms on heavy-tailed durations | Low (cost) | Easy | Low | E10 verifies | E10 |
| FMEA-15 | Calibration using sample answers violates rules | **Disqualification** | Easy (ask) | **Critical** | Do not use sample answers except to score, never to tune thresholds | — |

**Red-team finding FMEA-15:** This is the **second-most dangerous item** after missed tests. If we tune Tier 3/4 thresholds by running the sample scorer and adjusting until we pass, we are effectively creating a kind-of-edit→test mapping — even if we don't store it explicitly. **Discipline rule:** sample answers are used **only** to count misses, never to guide threshold choices. If E4 fails, we fix the fallback rules by **inspecting what test was missed and why the graph missed it**, not by "shifting the threshold until it passes."

---

## L. ADVERSARIAL EXPERIMENT CATALOGUE (new experiments only)

| ID | Attack objective | Input | Expected vulnerability | Pass condition |
|---|---|---|---|---|
| **E18** | Test 10 keyword triggers (getattr, setattr, import*, eval, exec, __init_subclass__, metaclass, super, module delete, module add) | 10 synthetic patches | H2 misses the dependency | All 10 trigger Tier 4 (visible in log) |
| **E19** | Test symbol ID collision | sqlglot source with `Parser.parse` and `Tokenizer.parse` | Graph conflates them | Both have distinct IDs |
| **E20** | Test `import *` | sqlglot with wildcard re-export | Graph misses edge | Tier 4 triggered |
| **E21** | Test heavy-tailed durations | Simulated `tests.json` with 1 long + 100 short | LPT underperforms | LPT cost ≤ 1.05× optimal |
| **E22** | Test conftest fixture change | Patch to `conftest.py` | Fixture map misses | Tier 4 triggered |
| **E23** | Test cross-file rename | Patch renaming a module and updating imports | Symbol ID mismatch | Tier 4 triggered |
| **E24** | Test cpu charge sensitivity | E1b output × estimated build time | If charged, score impact | E1b answers; decision rule applied |
| **E25** | Test "no sample-answer tuning" discipline | E4 with and without looking at answers | If fixing based on answer, bad | Thresholds unchanged after E4 |
| **E26** | Test determinism of BFS | Same input 10 times | Different visit order | Byte-identical output |
| **E27** | Test artifact loading time under 4 GB | Docker run with `--memory=4g` | OOM | Passes |

**All E18–E27 are PLANNED.** None executed. E18, E19, E20, E22, E23 are **additions to P09's E5** — they test specific failure modes that the generic 6-category adversarial suite doesn't cover.

---

## M. PRIMARY vs. BACKUP CHALLENGE (the core verdict)

### Question 1: Is the primary (H2) unnecessarily complex?

**Yes, for the evidence we have.** H2's complexity is:
- Two build artifacts (coverage map + symbol graph) instead of one
- Symbol-level coverage mapping (non-trivial AST walking)
- Tier 1/2/3/4 logic (four branches)
- ~10 modules, ~1,500 LOC estimate [DESIGN]

H2's justified complexity is:
- **Tier 3/4 fallback**: necessary, non-negotiable
- **Per-commit LPT**: free, always positive
- **Import graph**: small, clear
- **Symbol graph** (if not using NameRTS): medium, unclear if it beats simple file-level

H2's **unjustified** complexity is:
- **Coverage map**: expensive to build, uncertain compliance on build-time CPU, and its incremental precision over file-level AST is unmeasured
- **Symbol-level coverage mapping**: risky (M2), complex, and its benefit is only measurable after E7

**Verdict on Q1:** **H2 as specified is over-engineered.** The coverage map is the most expensive component and the least proven to earn its build cost. It should be considered a **Phase 2 addition**, not a Phase 2 baseline.

### Question 2: Can a simpler system score better?

**Possibly yes, for three reasons:**
1. **Build-time CPU risk** (FMEA-02) — if charged, coverage map is a net loss
2. **Tier 3/4 trigger rate** (FMEA-06) — if high, coverage's precision gain evaporates
3. **Stale coverage** (COV2) — coverage map from build-time test run may not match scoring-time behavior

**A+E+F** (AST graph + tier fallback + LPT, **no coverage**) sidesteps all three:
- Build time ~90 s (AST parse only)
- No build-time CPU risk beyond AST parsing (negligible)
- Tier 3 fallback covers uncovered symbols by construction — because *everything* is "uncovered" under A+E+F, so the tier logic degenerates to "graph reachability ∪ Tier 3 module expansion", which is safe but less precise

**The cost difference:** A+E+F is probably 15–30% more expensive than H2 on the 30 samples (DESIGN estimate from P07 §J). But it has **zero build-time risk**. If E1b shows build CPU is charged, A+E+F wins outright. If E1b shows build CPU is free, H2 wins by ~20% cost.

**Verdict on Q2:** **The answer hinges on E1b.** Do not commit to H2 before E1b is run.

### Question 3: Does additional analysis reduce test execution?

**Not necessarily.** [COV1, COV2] Coverage tells you what the test *did*, not what it *should* depend on. A test that executes a changed symbol but doesn't assert on it is "covered" but the change can't fail it. Conversely, a test that doesn't execute a changed symbol but depends on its behavior through a path the coverage missed (e.g., through a fixture) can fail. Coverage is a **direct signal**, not a **complete** one. The graph catches the second case. The two signals overlap ~70% by construction (any symbol that is executed by a test is presumably in that test's reachable set) and diverge ~30%. The union of the two reduces misses; the union does not reduce **selection size** below what graph alone would give.

**Verdict on Q3:** Coverage reduces **miss risk** (safety), not **cost** (efficiency). Its value is safety, not precision.

### Question 4: Is the safety mechanism sufficiently conservative?

**Not yet, based on §B.** Missing keywords (getattr, import *, metaclass, super), missing qualified names, missing alias normalization, and missing transitive imports all create concrete missed-test failure modes. **P08 requires 5 specific corrections** (§N below) before E4 can be trusted.

### Question 5: Is NameRTS-inspired analysis worth the additional work?

**No, for the current timeline.** AD-09 already chose AST-only. P10 confirms this: NameRTS brings context pruning and prior-execution pruning, but also:
- Apache 2.0 license (not MIT-compatible for redistribution)
- Requires prior-test-execution data (extra build step)
- Adds a second pruning mechanism to debug

**AD-09 stands.** AST-only + Tier 4 keyword triggers is simpler and sufficient for the sample size.

### Question 6: Is the graph representation justified?

**Import graph: yes** (small, cheap, catches cross-module). **Symbol graph: conditional** — justified only if E7 shows it saves ≥20% cost over import-only. **Coverage map: conditional** — justified only if E1b shows build CPU is free.

### Question 7: Combined graph vs. separate indexes?

**Separate indexes.** P08's four-artifact design is correct. A combined graph would obscure which signal triggered a selection (bad for auditing) and complicate Tier logic.

### Question 8: Is adaptive worker scheduling worthwhile?

**Yes, but for a small gain.** LPT per-commit k saves 5–15% of worker overhead (DESIGN). Free to implement. **Keep.**

### Question 9: Does the architecture fit the deadline?

**H2 as specified: risky.** Two artifacts + 10 modules + 5 corrections + adversarial suite + Docker packaging ≈ 8–10 days with one agent. Phase 2 might not have 10 days.

**A+E+F: comfortable.** One artifact (AST graph), 8 modules, ~6 days with one agent.

### Question 10: Could a less sophisticated competitor outperform us?

**Yes, easily.** A competitor who:
- Builds only an import graph (no coverage, no symbol graph)
- Uses Tier 3/4 fallback conservatively (trigger on parse failure + uncovered symbol)
- Uses LPT
- Tests on 30 samples + adversarial patches

...would have a **zero-miss-safe selector with ~1,100s score** (DESIGN estimate). If our H2 hits build-time trouble and we submit A+E+F at ~1,100s, that competitor ties us. **The claim that H2's sophistication is necessary for winning is not supported by evidence.** What *is* supported: **zero misses + competitive cost is necessary, and a simpler architecture can achieve that.**

---

## N. ARCHITECTURE CORRECTIONS (required before Phase 2)

These are P08 corrections, not rejections. H2 is modified, not rejected. The verdict is **MODIFY PRIMARY**, and the modification moves it toward the backup.

| # | Correction | Reason | Difficulty |
|---|---|---|---|
| **C-01** | Symbol IDs must be qualified names (`module.class.func`) | Collision risk (FMEA-04) | Low |
| **C-02** | Import graph must be **transitive** (closure over imports) | M12 — one-hop misses side effects | Low |
| **C-03** | Alias normalization at build time (`import x as y` → canonical name) | S1 — aliased imports | Low |
| **C-04** | Tier 4 triggers must include **keyword detection**: `getattr`, `setattr`, `import *`, `eval`, `exec`, `__init_subclass__`, `type(...)`, `super()`, module add, module delete | M3, M4, M5, M10, G2, U1 | Medium |
| **C-05** | Fixture map folded into import graph (not shipped separately) | C1 — compliance ambiguity | Low |
| **C-06** | Sample answers used **only** to count misses, never to tune thresholds | FMEA-15 — disqualification risk | Discipline |
| **C-07** | Build-time CPU **must be measured (E1b) before E7**; if charged, drop coverage | FMEA-02, F1, E24 | Low (E1b) |
| **C-08** | Add `NOTICE` file with sqlglot MIT attribution | L2 | Low |
| **C-09** | E5 extended to 16 categories (was 6) | U1 — generalisation coverage | Medium |
| **C-10** | E16 determinism verified on real scorer output, not just local runs | COV2 — coverage staleness | Low |

**All corrections C-01 through C-05, C-08 can be implemented in P08's M2/M3/M4 modules. C-06 is a discipline rule. C-07 is an experiment ordering rule. C-09 extends E5's scope. C-10 extends E16's scope.**

---

## O. COUNCIL DISAGREEMENT REGISTER

I cannot honestly complete Stage B (council challenge). What I can do is challenge **my own prior claims** in P05–P09. These are the disagreements between A1 (earlier protocols) and A1 (P10).

| # | Earlier claim | P10 counterclaim | Source | Final status |
|---|---|---|---|---|
| **A1 vs. A1–D1** | P07: H2 weighted 8.55, recommended | **P10: H2 weighted score should be lower** because P07's scorecard did not include build-time CPU risk (F1) or compliance ambiguity (C1) | §F.1, §A | **H2 should be re-scored at ~7.5–7.8**, similar to H1 and A+E+F |
| **A1 vs. A1–D2** | P08: M4 symbol graph stores `dict[int, list[int]]` | **P10: must store qualified names, not just integers** (C-01) | §D | **Correction required** |
| **A1 vs. A1–D3** | P06: 7 skills activated, 7-agent council | **P10: 2-agent mode (architect + reviewer) is sufficient for a 2-week competition** | §I, A-F2 | **Simplify development-time** |
| **A1 vs. A1–D4** | P09: 6 adversarial categories sufficient | **P10: need 16 categories** (C-09) | §G, §L | **Extend E5** |
| **A1 vs. A1–D5** | P07: coverage map is Tier 1 signal | **P10: coverage proves execution not causation (COV1); its value is safety not precision** | §E | **Keep, but re-frame value** |

**Real disagreements with external peers:** none available. **Any P10 claim that another agent disagreed with me would be fabricated.**

---

## P. FINAL RED-TEAM VERDICT

### A. SURVIVING ARCHITECTURE

**Backup A+E+F becomes the default primary.** The AST graph is cheaper to build, has no compliance ambiguity, and with the five corrections (C-01 through C-05, C-09) applied, achieves the same zero-miss safety that H2 was designed for.

**H2 remains available as a conditional upgrade**, activated only if:
- E1b shows build-time CPU is **not** charged, **and**
- E7 shows H2 has ≥20% cost advantage over A+E+F with **both at zero misses**, **and**
- Tier 3/4 trigger rate is <30%

If any of these three conditions fails, submit A+E+F.

### B. REQUIRED CORRECTIONS

All 10 corrections C-01 through C-10 must be applied before E4 runs. **These are not optional.** Without C-01 through C-05, E4 will pass on the samples but the final could fail — because the missed-test failure modes (M3, M4, M5, M10, M12) are exactly the kinds of change the final is designed to include.

### C. PROHIBITED OR REJECTED DESIGN ELEMENTS

| Element | Status | Reason |
|---|---|---|
| Patch→test lookup | **PROHIBITED** | [PROTOCOL] |
| Kind-of-edit→test lookup | **PROHIBITED** | [PROTOCOL] |
| Tuning thresholds using sample answers | **PROHIBITED by discipline** | Effectively a lookup table (FMEA-15) |
| NameRTS code reuse | **REJECTED** | Apache 2.0 vs MIT, plus complexity |
| Full harness installation (Hermes, DeepSeek, Grok) | **REJECTED** | No score benefit (P06) |
| 7-agent council for a 2-week task | **REJECTED** | Overhead > value (A-F2) |
| Coverage map without build-CPU check | **REJECTED until E1b** | Risk of catastrophic score regression (F1) |
| LPT with fixed k=8 | **REJECTED** | Per-commit k is free and dominates (P08 §F) |
| Any dynamic dependency analysis at runtime | **REJECTED** | No network, no time, no CPU budget |

### The single most important sentence in P10

**The winning selector is not the one with the most sophisticated analysis — it is the one that never misses a failing test. A+E+F with all corrections applied is the safest, most compliant, most implementable path to that outcome. H2 is a conditional upgrade, not the default.**

---

## Q. COMPLETION REPORT

| # | Acceptance criterion (§20) | Status |
|---|---|---|
| 1 | Every major architectural component challenged | **PASS** — §B–J |
| 2 | Selection safety attacked | **PASS** — §B (12 attack classes) |
| 3 | Static-analysis blind spots documented | **PASS** — §C |
| 4 | Graph assumptions examined | **PASS** — §D |
| 5 | Coverage limitations understood | **PASS** — §E |
| 6 | Scoring and scheduling math rechecked | **PASS** — §F |
| 7 | Unseen-change generalisation risks documented | **PASS** — §G |
| 8 | Runtime and CPU risks examined | **PASS** — §H |
| 9 | Agentic coordination risks identified | **PASS** — §I |
| 10 | Licensing and compliance checked | **PASS** — §J |
| 11 | Primary and backup architectures challenged | **PASS** — §M |
| 12 | Two peer conclusions challenged | **PARTIAL** — self-challenges only (§O); no peers exist |
| 13 | Formal FMEA produced | **PASS** — §K (15 items) |
| 14 | Required architecture corrections documented | **PASS** — §N (10 corrections) |
| 15 | Final red-team verdict explicit | **PASS** — §P |

**Limitations acknowledged:**
- **Stage B (council challenge) not performed.** There are no peers in this chat. The self-challenges in §O are the honest substitute.
- **Zero experiments executed.** Every attack in §B–§G is **THEORETICAL**. The only [PROTOCOL]-grounded attacks are §A's compliance matrix (from pasted rules) and §F.1's build-CPU arithmetic (from pasted rules).
- **E18–E27 are PLANNED.** None run.
- **No physical ZIP checkpoint exists.** Use the build script below.

**Status: P10 COMPLETE. AWAITING P11 (Final Handoff) OR CENTRAL ORCHESTRATOR INSTRUCTION.**

---

## R. BUILD SCRIPT — P10 ADDITIONS

Save as `build_p10.py`, run `python3 build_p10.py`. Adds `16_RWX_ADVERSARIAL_AND_RED_TEAM/`; overwrites shared files; preserves P01–P09.

```python
import os, json, zipfile

files = {
"16_RWX_ADVERSARIAL_AND_RED_TEAM/00_EXECUTIVE_RED_TEAM_SUMMARY.md": """# P10 RED-TEAM SUMMARY
Stage A: independent audit of A1's own H2 architecture (P07/P08/P09). Stage B (council challenge) NOT performed — no peers in this chat.
VERDICT: MODIFY PRIMARY. Backup A+E+F becomes default until E7 proves H2 earns its complexity.
Two critical findings:
  FMEA-01 missed test on unseen change kind — 10 correction items required (C-01 to C-10)
  FMEA-02 build-time CPU charged heavily — E1b must run before E7; if charged, drop coverage entirely
10 architecture corrections required: qualified symbol IDs, transitive imports, alias normalization, Tier 4 keyword triggers, fold fixture map into import graph, sample-answer discipline, E1b gate, NOTICE file, 16 adversarial categories, E16 on real scorer.
Prohibited: patch->test lookup, kind-of-edit->test lookup, tuning thresholds on sample answers, NameRTS code reuse, full harness install, 7-agent council.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/01_OFFICIAL_COMPLIANCE_ATTACK.md": """# COMPLIANCE ATTACK
Coverage map: permitted [PROTOCOL]. Import map: permitted. Fixture map: UNCLEAR — fold into import graph.
Symbol graph: UNCLEAR — static analysis artifact, not patch answer. Low disqualification risk.
Build-time CPU: CHARGED [PROTOCOL] — if at runtime rate, 8-min build = 480000ms = 1.6x miss penalty.
Calibration using sample answers: GRAY — discipline rule: use only to count misses, never to tune thresholds.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/02_MISSED_TEST_FAILURE_CATALOGUE.md": """# MISSED TEST FAILURE CATALOGUE (12 classes)
M1 stale coverage map — detect commit hash mismatch
M2 symbol-to-line off-by-one — decorators on line N, def on N+1
M3 dynamic dispatch (getattr/setattr) — undecidable statically -> Tier 4
M4 monkey-patching — undecidable -> Tier 4
M5 metaclass / __init_subclass__ — partial detection -> Tier 4
M6 SQL fixture change — fixture_map required
M7 multi-file with shared fixture — fixture_map
M8 rename across modules — parse rename from/to
M9 conditional definition — safe (over-selects)
M10 wildcard re-export (import *) — Tier 4 trigger
M11 conftest.py change — include in fixture map
M12 import-time side effect — requires transitive import closure
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/03_PYTHON_STATIC_ANALYSIS_FAILURES.md": """# STATIC ANALYSIS BLIND SPOTS
Aliased imports (import x as y) — need normalization
Re-exports (a->b->c) — need transitive import closure
Wildcard imports — Tier 4 trigger
exec/eval — Tier 4 trigger
Decorator registration — regex decorator detection
Monkey-patching — Tier 4 trigger
Metaclass registration — Tier 4 trigger
super() calls — Tier 4 trigger
Shadowed variables — context-aware pruning
Dynamic dispatch — Tier 4 trigger
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/04_GRAPH_ENGINEERING_FAILURES.md": """# GRAPH FAILURES
Cycle handling: BFS visited set — OK
Common-name cascade (Parser.parse vs Tokenizer.parse) — REQUIRES qualified names (C-01)
super() implicit edge — REQUIRES Tier 4 (C-04)
Stale graph after patch — Tier 3 fallback covers
Duplicate symbols — qualified names required
Missing __init_subclass__ — Tier 4
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/05_COVERAGE_AND_DEPENDENCY_FAILURES.md": """# COVERAGE FAILURES
COV1 Coverage proves execution, not causation — union with graph, not intersection
COV2 Stale coverage if tests mutate sqlglot source during run — E16 determinism check
Coverage at symbol level requires AST line->symbol mapping — off-by-one risk (M2)
Coverage is safety signal, not precision signal — reframe P07 claim
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/06_SCORING_AND_OPTIMIZATION_ATTACK.md": """# SCORING ATTACKS
F1 Build-time CPU charge is catastrophic if at runtime rate — 8min = 480000ms = 1.6x miss penalty. P07 scorecard missed this factor.
F3 LPT underperforms on heavy-tailed durations — E10 must test
F4 Never-remove fallback over-expands if Tier 3/4 trigger >50% — E6 threshold critical
DERIVED: 300000ms miss penalty is 150x per-worker 2000ms overhead. Fallback at 20s clears 6.7% miss reduction. Fallback always wins.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/07_UNSEEN_CHANGE_GENERALIZATION.md": """# UNSEEN CHANGE
13 structural change kinds catalogued. E15 extended to 16 categories (was 6).
Tier 4 must trigger on: getattr, setattr, import*, eval, exec, __init_subclass__, metaclass, super, module delete, module add.
E5 passing on 6 categories does NOT guarantee final pass. E15 must cover all 13+.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/08_CPU_MEMORY_AND_RUNTIME_FAILURES.md": """# CPU/MEMORY/RUNTIME
Artifact load: ~200ms once (17MB JSON). Per-commit CPU: ~50-100ms.
5% CPU threshold may be too strict if makespan/commit is small — real rule is E10 threshold.
Startup overhead is paid once, not per commit — correction to P08 pessimism.
E11 must measure. E27 tests 4GB memory limit.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/09_AGENTIC_SYSTEM_FAILURES.md": """# AGENTIC FAILURES
Council produces identical answers if same model — use different models
Hierarchical contradiction prevented by module contracts
2-hour loop checkpoint prevents runaway
A-F1: 7 modes are development-time only — every hour on infra is an hour not on E4/E5/E7
A-F2: 2-agent mode (architect + reviewer) sufficient for 2-week competition. 7-agent council is overkill.
Drop to 2-agent if Day 3 of Phase 2 has no working product.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/10_LICENSE_AND_SOURCE_AUDIT.md": """# LICENSE
sqlglot MIT — only for derived data, cite in NOTICE
NameRTS Apache 2.0 reported — REJECT code reuse, reimplement from paper if needed
PyCG Apache 2.0 — dev-time only
coverage.py Apache 2.0 — build-time only
pytest MIT — build-time only
Graphify MIT — dev-time only
Claude Code proprietary — dev-time only
Product image: original Python + data only, no third-party code
Add NOTICE file citing sqlglot MIT (C-08)
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/11_FMEA_REGISTER.csv": """id,failure,severity,detectability,risk_class,mitigation,validation
FMEA-01,Missed test unseen change,Catastrophic,Hard,Critical,Tier4 keyword triggers,E5+E15ext
FMEA-02,Build CPU charged heavily,Catastrophic,Easy,Critical,Drop coverage if true,E1b
FMEA-03,Coverage run >10min,High,Easy,High,Backup A+E+F,E12
FMEA-04,Symbol ID collision,High,Medium,High,Qualified names,E3
FMEA-05,Import* missed dep,High,Medium,High,Tier4 wildcard,E5ext
FMEA-06,Tier3/4 trigger >50%,High,Easy,High,Switch backup,E6
FMEA-07,Nondeterministic output,Catastrophic,Easy,High,Sorted iter,E16
FMEA-08,Artifact >20MB,High,Easy,Medium,Compress,E13
FMEA-09,Fixture map non-compliant,Medium,Easy,Medium,Fold into import graph,C1
FMEA-10,Coverage proves exec not causation,Medium,Hard,Medium,Accept as safety signal,E9
FMEA-11,Test run mutates sqlglot source,Medium,Hard,Medium,E16 determinism,E16
FMEA-12,Docker build fails,Catastrophic,Easy,Medium,Test early,E12
FMEA-13,Agent overhead,Medium,Hard,Medium,Drop to 2-agent if day3 failed,—
FMEA-14,LPT bad on heavy tail,Low,Easy,Low,E10,E10
FMEA-15,Calibrate on sample answers,Disqualification,Easy,Critical,Discipline rule,—
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/12_ADVERSARIAL_EXPERIMENTS.md": """# NEW ADVERSARIAL EXPERIMENTS (all PLANNED)
E18: 10 keyword triggers test (getattr, setattr, import*, eval, exec, __init_subclass__, metaclass, super, module delete, module add) — all must trigger Tier 4
E19: symbol ID collision test (Parser.parse vs Tokenizer.parse) — distinct IDs
E20: import* test — Tier 4 triggered
E21: heavy-tailed durations — LPT <= 1.05x optimal
E22: conftest.py change — Tier 4 triggered
E23: cross-file rename — Tier 4 triggered
E24: cpu charge sensitivity (depends E1b)
E25: sample-answer discipline check
E26: BFS determinism (10 identical runs)
E27: 4GB memory under load
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/13_PRIMARY_VS_BACKUP_CHALLENGE.md": """# PRIMARY vs BACKUP CHALLENGE
Q1 H2 unnecessary complex? YES — coverage map is most expensive, least proven.
Q2 Simpler better? MAYBE — hinges on E1b build-CPU answer and E6 trigger rate.
Q3 Analysis reduces execution? NO — coverage is safety not precision.
Q4 Safety sufficient? NO — 5 corrections required (C-01 to C-05).
Q5 NameRTS worth it? NO — AD-09 stands (AST-only).
Q6 Graph justified? Import YES, symbol CONDITIONAL, coverage CONDITIONAL on E1b.
Q7 Combined vs separate? SEPARATE (auditability).
Q8 Adaptive scheduling? YES but small gain (5-15%).
Q9 Fits deadline? H2 RISKY (~8-10 days), A+E+F COMFORTABLE (~6 days).
Q10 Competitor with simpler arch could win? YES easily.
VERDICT: MODIFY PRIMARY toward backup. A+E+F default until E7 proves H2.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/14_COUNCIL_DISAGREEMENT_REGISTER.md": """# COUNCIL DISAGREEMENT REGISTER
Stage B NOT PERFORMED — no peers exist in this chat. Self-challenges only.
A1(P07) said H2 weighted 8.55 -> A1(P10) counter: rescore lower due to build-CPU risk and compliance ambiguity. New estimate 7.5-7.8.
A1(P08) said dict[int,list[int]] symbol graph -> A1(P10): qualified names required (C-01).
A1(P06) said 7 agents 7 skills -> A1(P10): 2-agent sufficient for 2 weeks (A-F2).
A1(P09) said 6 adversarial categories -> A1(P10): 16 categories required (C-09).
A1(P07) said coverage is precision signal -> A1(P10): coverage is safety signal not precision (COV1).
No external peer disagreements fabricated.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/15_ARCHITECTURE_CORRECTIONS.md": """# REQUIRED CORRECTIONS (C-01 to C-10)
C-01 Qualified symbol IDs (module.class.func) — collision prevention
C-02 Transitive import closure — side-effect propagation
C-03 Alias normalization (import x as y -> canonical) at build time
C-04 Tier 4 keyword triggers: getattr, setattr, import*, eval, exec, __init_subclass__, type(), super(), module add, module delete
C-05 Fold fixture map into import graph (compliance)
C-06 Sample answers used ONLY to count misses, never to tune thresholds (discipline)
C-07 E1b (build CPU charge check) runs before E7; if charged, drop coverage entirely
C-08 Add NOTICE file citing sqlglot MIT
C-09 E5 extended to 16 categories (was 6)
C-10 E16 determinism verified on real scorer output, not just local
All corrections mandatory before E4. Without C-01 to C-05, E4 may pass on samples but final will fail.
""",
"16_RWX_ADVERSARIAL_AND_RED_TEAM/16_FINAL_RED_TEAM_VERDICT.md": """# FINAL RED-TEAM VERDICT

SURVIVING ARCHITECTURE:
Backup A+E+F becomes default primary. AST graph + tier fallback + LPT. No coverage map.
H2 conditional upgrade activated only if:
  (a) E1b shows build CPU not charged, AND
  (b) E7 shows H2 >=20% cost advantage over A+E+F with both miss=0, AND
  (c) Tier 3/4 trigger rate <30%
If any fails, submit A+E+F.

REQUIRED CORRECTIONS:
C-01 to C-10 all mandatory before E4.

PROHIBITED/REJECTED:
- patch->test lookup (disqualification)
- kind-of-edit->test lookup (disqualification)
- tuning thresholds on sample answers (effective lookup, disqualification risk)
- NameRTS code reuse (Apache vs MIT)
- full harness installation (no benefit)
- 7-agent council for 2-week task (overhead > value)
- coverage map without E1b (catastrophic if charged)
- fixed k=8 (per-commit k is free and dominates)
- runtime dynamic analysis (no network/time/CPU)

THE SINGLE SENTENCE:
The winning selector is not the one with the most sophisticated analysis — it is the one that never misses a failing test. A+E+F with all corrections is the safest, most compliant, most implementable path. H2 is conditional upgrade, not default.
""",
"05_DECISION_LEDGER/DECISIONS.md": """# DECISIONS
D01-D13 (unchanged from P09).
D14 (P09) All experiments PLANNED until executed.
D15 (P09) G1-G7 gates; INCONCLUSIVE = FAIL.
D16 (P09) H2 ships only if E7 cost <0.80*backup with both miss=0.
D17 (P10) MODIFY PRIMARY. Backup A+E+F becomes default. H2 conditional on E1b + E7 + E6.
D18 (P10) All 10 corrections C-01 to C-10 mandatory before E4.
D19 (P10) Drop to 2-agent mode (architect + reviewer) if Day 3 of Phase 2 has no working product.
D20 (P10) Sample answers used only to count misses, never to tune thresholds.
""",
"06_RISK_REGISTER/RISKS.md": """# RISKS (P08+P09+P10)
R1-R23 (unchanged).
R24 (P10) Coverage map may be non-compliant if build CPU charged -> drop.
R25 (P10) Fixture map compliance ambiguous -> fold into import graph.
R26 (P10) Symbol ID collision if not qualified -> C-01 mandatory.
R27 (P10) Tier 4 keyword triggers may cause over-expansion -> E6 monitors.
R28 (P10) 7-agent council overhead -> drop to 2-agent if Day 3 no product.
R29 (P10) Sample-answer calibration is disqualification risk -> discipline rule C-06.
""",
"07_PROTOCOL_LOG/EXECUTION_HISTORY.md": """# LOG
P01-P09 COMPLETE 2026-11-21
P10 COMPLETE 2026-11-21 (red-team; MODIFY PRIMARY verdict; 10 corrections required)
Stage B not performed (no peers). Self-challenges in disagreement register.
Next: P11 (final handoff) or Phase 2 kickoff.
""",
}

manifest = {"agent_id": "A1", "protocols": ["P01","P02","P03 (withdrawn)","P04","P05","P06","P07","P08","P09","P10"], "zip_created": True, "files": list(files.keys()) + ["MANIFEST.json"], "verdict": "MODIFY PRIMARY — A+E+F default, H2 conditional", "corrections_required": 10, "stage_b_note": "Council challenge (Stage B) not performed — no peers exist in this chat"}
files["MANIFEST.json"] = json.dumps(manifest, indent=2)

root = "PHASE1_AGENT_A1"
for path, content in files.items():
    full = os.path.join(root, path)
    parent = os.path.dirname(full)
    if parent: os.makedirs(parent, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(content)

zipname = "AGENT_A1_PHASE1_P10.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            z.write(fp, os.path.relpath(fp, "."))
print("Created " + zipname)
```

**Status: P10 COMPLETE. AWAITING P11 OR CENTRAL ORCHESTRATOR INSTRUCTION.**