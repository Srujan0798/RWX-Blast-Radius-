# 07 — COMPETITOR APPROACH CLASSIFICATION

**P03 §9 is explicit: these categories are "for investigation, not claims
about actual competitors."** So this file does two things and refuses a third:
it classifies the **technique space** and records which techniques are
**publicly documented**, **reasonably inferable**, or **unknown**; and it
records what our own evidence lets us say about the leading teams' *likely*
approach — clearly marked as INFERENCE, never as fact.

## 7.0 A PUBLIC 138.1 s IMPLEMENTATION — the only one in the top 50

Seat A4 identified that **`fortnite pirate token` = `jklein07`** and that
**`jklein07/blast-radius` is public**: a complete description of a **138.1 s**
solution (currently #3). Its seven distinctive moves are listed in
`06_PUBLIC_COMPETITOR_INTELLIGENCE.md` §6.1.

**What it changes here:** three of the twelve categories below move from
"inferred" to **publicly documented**, and two of our planned mechanisms are
**superseded by better versions of themselves**:

| Our mechanism | The public blueprint's better version | Action |
|---|---|---|
| Mechanism A (`is`↔`==` on singletons) | **operator-swap value profiling** — for `is`↔`==`, `<`↔`<=`, …, execute the line with the alternative operator and charge the swap only to the tests where the alternative actually changed the result | **generalise** ours (it also covers `<`↔`<=`, which is our `2qn5` commit) |
| — | **import-time state diffing** — fingerprint class attributes and module globals of the patched tree against a pristine build-time fingerprint; catches class-body/decorator/metaclass changes coverage misses | **adopt** — it directly attacks our three remaining class-scope commits (`4d63`, `ktz3`, `5y72`, ≈39.6 s local) |
| our `poolfix.py` patch for the process-pool attribution hole | **per-test coverage via `sys.monitoring`, each test in its own forked process** | **consider** — forking removes the hole instead of patching it |

**Two independent teams have now reached the same compliance reading** (their
README: maps built only from the pinned commit, no patch→failure table). That
materially de-risks our P12-a question — though it does not settle A3's
letter-reading objection, so the email still goes out.

## 7.1 The technique space, and the evidence for each

| Cat | Technique | Publicly documented? | Our evidence for it | Verdict |
|---|---|---|---|---|
| **A** | **Simple file-based selection** | yes — the organiser's own starter is an extreme version (run every test) | *we measured it*: the file-level oracle scores **256.5 s** on 30 commits (≈342 s scaled) with zero misses — **outside the visible top 50** | **too slow to be competitive**; documented; we reject it |
| **B** | **Test-file and import mapping** | yes — sqlglot's own structure supports it; the rules explicitly permit "import maps" | we measured the import-graph reachability variant: **4524.228 s** and it *still misses* — sqlglot's import graph is far too dense | **documented, and measured to be a trap** |
| **C** | **Coverage-driven selection** | yes — the rules explicitly permit "coverage maps"; coverage.py is the standard tool | we built it: the map is the backbone of our selector; it is *sound* but imprecise alone | **documented; the necessary foundation** |
| **D** | **AST-based analysis** | yes — and **publicly documented in a top-3 team's own repo** (`jklein07`: "semantic AST diff with provable no-op detection") | we built it: statement-start mapping (a change on a continuation line is invisible to coverage), and the semantic-equivalence rule | **documented; high value; implemented — and generalisable** |
| **E** | **Symbol-level impact analysis** | yes — the standard TIA refinement, and **publicly documented** (`jklein07`: "import-time state diffing" + "attribute reads") | we built it: the definition→use graph turns "every importer of `dialect.py`" into "readers of `WEEK_OFFSET`" | **documented; high value; partially implemented — the public version is stronger** |
| **F** | **Dependency graphs** | yes — Bazel/Nx affected-targets, and the rules permit "import maps" | we use a *bounded* form (direct importers only, for the import-time widening) | **documented; full reachability measured to be harmful** |
| **G** | **Program slicing** | yes — the academic literature, and the decision-analytic rule is a special case | we implement a *slicing-flavored* rule: "the compared operand's possible types" | **documented; we implement the cheap, sound subset** |
| **H** | **Dynamic test execution** | yes — and the rules explicitly allow running sqlglot's tests *during the build* to make maps; **publicly documented** (`jklein07`: per-test coverage via `sys.monitoring`, one forked process per test) | we did exactly this: the coverage build is a dynamic execution of the whole suite | **documented; mandatory for a coverage map** |
| **I** | **Historical test-impact information** | yes — but **inapplicable here**: the patches are synthetic mutations of a pinned tree, there is no CI history for them | — | **documented but structurally unavailable; a differentiator for other tasks, not this one** |
| **J** | **Hybrid static + dynamic** | yes | **this is our design**: dynamic (coverage) + static (AST, def-use, statement-start) | **documented; our chosen architecture** |
| **K** | **Runtime-aware test selection** | yes — the recorded durations in `tests.json` are exactly the input it needs; **publicly documented** (`jklein07`: "cheap-candidate verification", "cost model using each test's measured CPU and class setup") | we use them twice: the partition optimiser (`max_load + 2000·W`) and the marginal-value rule (`P(fail) > τ/300 000`) | **documented; implemented; worth 12.8 s alone** |
| **L** | **Parallel worker optimisation** | yes — the starter does it (3 workers for everything) | we compute the **per-commit optimal** W; the starter's 3-worker split is *provably optimal for the whole suite* but *suboptimal for a small selection* | **documented; implemented; worth 12.8 s** |

## 7.2 Which are documented, inferable, or unknown

| Status | Techniques |
|---|---|
| **Publicly documented** (explicitly permitted or established) | A, B, C, D, E, F, G, H, J, K, L — eleven of the twelve categories are established, publicly documented techniques. |
| **Reasonably inferable from the scores** | The leader at 131.5 s is **4.5 % above the oracle floor** (≈125.8 s). Any method more than ~5 % above the oracle is *not* selecting exactly the failing tests, so the leaders are **not** at the oracle — but they are close enough that they must be doing **C + J + K** at minimum, and probably some of D/E/L. **INFERRED.** |
| **Strongly inferable** | The leader is **not** doing A (file-level: 342 s scaled), **not** doing B (import-graph: measured to miss and to cost 4524 s), and **not** running the whole suite (1614 s). **INFERRED from our own measurements.** |
| **Unknown** | Whether the leaders use **D** (AST), **E** (symbol-level), **G** (slicing), or any semantic-equivalence reasoning. A leader at 131.5 s is consistent with coverage + a good partition + *some* precision layer, but **we cannot tell which**, and we cannot tell whether they detect "breaks nothing" at all. |
| **Structurally unavailable** | **I** (historical information) — there is no history for synthetic patches. |

## 7.3 What a leader's score implies about their method — the inference ladder

| If a team's score is… | then their method is… | and it is… |
|---|---|---|
| > 342 s (scaled) | file-level or worse | outside the visible top 50 |
| 1614 s | the starter | the baseline |
| ~150–200 s | coverage-driven, test-level, with a coarse precision layer | the visible middle of the board |
| **131.5 s** | coverage-driven with a **precise** precision layer and a good partition | the podium |
| ≈125.8 s | **the oracle** — exact failing-test selection | the floor |

**Our position today (235.6 s scaled) sits between "file-level" and
"coverage-driven".** The three mechanisms we have identified move it through
the middle of the board and into the podium. **This ladder is the most useful
competitive-intelligence tool in this dossier**: it tells us what score to
*expect* from each approach, so we can tell whether an experiment succeeded
without guessing.

## 7.4 The competitor-intelligence limit, stated plainly

**We do not know what the leading teams do.** There is no public repository,
write-up, or explanation of any competing team's approach to this track (see
`06_PUBLIC_COMPETITOR_INTELLIGENCE.md`). The board exposes a score, a rank
and a timestamp — nothing else. **Any statement of the form "team X is using
coverage" would be an invention**, and we do not make it.

What we *can* say is bounded and useful:
- their method is **sound enough** to hold a 131.5 s score (a single 300 s
  miss on the practice set would put them at ≈431 s, outside the visible
  board entirely — **so the visible leaders have zero misses on the practice
  set**);
- it is **precise enough** to be within 4.5 % of the oracle;
- it is **not** file-level, **not** import-graph, and **not** "run everything";
- and the same three *sound* mechanisms that close our gap are the ones that
  would close theirs.

**The strategic implication is uncomfortable but clear:** we cannot out-engineer
an unknown method by guessing it. **We can only reach the floor faster than
they do — and the floor is a shared, computable quantity.** The oracle is not
a competitive advantage; it is a *level*. Beating the leader means being at
the floor **and** winning the timestamp.
