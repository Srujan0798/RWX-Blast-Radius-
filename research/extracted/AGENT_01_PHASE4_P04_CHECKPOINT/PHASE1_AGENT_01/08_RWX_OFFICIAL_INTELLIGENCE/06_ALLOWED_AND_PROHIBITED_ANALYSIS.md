# 06 — ALLOWED AND PROHIBITED INTELLIGENCE

**Class: VERIFIED FACT** for the quoted rules; **INFERENCE** for our reading
of the boundary; **UNRESOLVED** where the rule's text does not decide.

> A parallel seat (A3) is producing an **independent** judgement of this
> section under the same rules; its result is appended in §06.8.

## 6.1 The rules, quoted

From the track page's Rules section:

> "No answers worked out ahead of time and looked up by patch: no table from
> a patch, or from a kind of edit, to the tests it breaks. Maps built from the
> pinned commit (coverage, imports, fixtures) are allowed. Top entries are
> read."

From the starter README:

> "You may install sqlglot and run its tests during the build to make coverage
> or import maps."
> "A map you make once and commit builds in seconds."
> "Maps built from the pinned commit (coverage, imports, fixtures) are allowed."

## 6.2 The question P02 §8 asks, answered as a sharp test

**The sharpest distinction available is not "permitted vs prohibited" — it is
"is the artefact a function of the pinned repository, or a function of a
patch?"**

| | Function of the **pinned repository** | Function of a **patch** |
|---|---|---|
| Example | "test #1377 executes `sqlglot/optimizer/simplify.py` lines 545–561" | "patch `7q2` breaks tests 12 and 845" |
| Built from | the pinned tree + the test suite | the practice set / the hidden set |
| Stable under unseen patches? | **yes** — it describes the code, not the change | **no** — it is only as good as its key space |
| Rule's verdict | **permitted** | **prohibited** |

A second, equally sharp test: **could the artefact be built without ever
seeing a patch?** If yes, it is a baseline map and is permitted; if it can
only be built by looking at patches and their answers, it is memorisation and
is prohibited.

## 6.3 The permitted categories, precisely bounded

| Category | May contain | May NOT contain |
|---|---|---|
| **Coverage map** | test → (source file, line) executed at the pinned commit | anything keyed by a patch or an edit category |
| **Import map** | module → the modules it imports, derived statically from the pinned tree | — |
| **Fixture map** | fixture file → the pytest function(s) that consume it, derived from the pinned tree's own test framework | — |
| **Definition→use graph** | symbol → the functions that read it, derived by AST analysis of the pinned tree | — |
| **Dialect index** | dialect → the tests that use it, derived from the pinned tree's fixtures and test files | — |

**All four of ours are functions of the pinned repository alone.** Every one
can be rebuilt by anyone with the pinned commit and the test suite, with no
reference to any patch. That is the property we will make explicit to the
organisers.

## 6.4 The prohibited categories, and the specific judgement calls

| Case | Verdict | Reasoning |
|---|---|---|
| A static table keyed by the **patch's text** | **PROHIBITED** | a table from a patch to the tests it breaks — the rule's words |
| A table keyed by a **syntactic category** of the edit ("any patch touching a class constant → tests X") | **UNRESOLVED / leaning prohibited** | the rule names "from a kind of edit" explicitly. Our own system has edit-category rules (comment-only, class-scope, fixture, new file) — but they select *from the coverage graph*, they do not assert which tests fail. See §06.5. |
| A **learned model** trained on the 30 practice commits | **UNRESOLVED** | the model generalises rather than memorises, so it is arguably a derived analysis; but it was trained on patch→failure pairs. **We do not use one**, which removes the question. |
| A rule that special-cases **comment-only patches** | **UNRESOLVED / leaning permitted** | the organisers *warn* that comment changes are not promised harmless, which implies they expect us to handle them; a rule that outputs `[]` for them is an analysis of the *code*, not a memorised answer. Our implementation only does so after proving the comment is inert. |
| A **fixture → pytest function** map | **PERMITTED** (our reading) | it is a property of the pinned repository's own test framework, and the organisers explicitly permit "fixture maps". It cannot be built by looking at patches. |
| Running the test suite **at build time** to make a coverage map | **PERMITTED** (explicit) | "You may install sqlglot and run its tests during the build to make coverage or import maps." |

## 6.5 The one thing that would make us non-compliant, and how we avoid it

Our system *does* contain edit-category logic: a fixture edit maps to one
test; a class-scope change maps to the dialect's users; a comment-only change
maps to nothing. The difference that keeps this inside the rules is that
**every one of those rules selects from the coverage graph — it never asserts
that a particular test will fail.**

Formally:

- **Prohibited:** `f(patch) → {tests that fail}` — a claim about the answer.
- **Permitted:** `f(patch) → {tests that could be affected}`, where the
  "could be affected" relation comes from the pinned repository's coverage and
  structure.

Our selector computes the second. It never stores, learns or infers a
patch→failure answer. **This distinction is the compliance story, and it is
the first thing the README of our repository must say.**

## 6.6 Why general dependency analysis differs from memorised answers

1. **The relation is defined on the code, not on the change.** "Test T executes
   function F" is a fact about the pinned repository that holds for every
   patch, seen or unseen. "Patch P breaks test T" is a fact about a pairing we
   may never be shown.
2. **Coverage is verifiable by anyone.** An organiser can re-run the test suite
   and regenerate our map. They cannot regenerate a memorised table of hidden
   answers — and that asymmetry is precisely why the rule permits the first.
3. **The 300 s penalty makes memorisation useless anyway.** A memorised
   answer is correct for *one* patch; a dependency analysis is correct for
   *all* patches that touch the same code. With ~60 unseen commits, the
   expected value of memorisation is low and the compliance risk is total.
4. **Generalisation is structurally required.** The final explicitly contains
   "kinds of change not in practice". A lookup table cannot generalise to a
   kind it has never seen; a dependency graph can.

## 6.7 What the organisers may inspect, and how we make the architecture auditable

They read top entries, can fetch and restore the repository, and can rebuild
the image. So our repository must make three things obvious:

1. **Provenance** — how each map was generated, by what command, from what.
2. **Absence** — that nothing in the repo is keyed by a patch.
3. **Reproducibility** — that a reviewer could regenerate our map from the
   pinned commit in one command.

**The README structure we recommend** (this is also the structure we ship):

```
## How it works          — the 3-layer impact graph, in plain language
## The committed artefacts — a table: file | size | what it is | how it was built
## Provenance             — the exact commands that regenerate each artefact
## Compliance             — why nothing here is a patch→answer table
## Measured result        — score, misses, oracle floor, leader
## Build & run            — how to reproduce the container
```

**Sentences that create suspicion** (and must be avoided): *"we tuned the
selection on the 30 sample commits"* (true, and it invites the question of
whether we memorised their answers), *"the map was built from the practice
data"* (it was not — it was built from the pinned commit and the test suite).

## 6.8 Independent compliance judgement (seat A3)

A parallel seat is producing an independent reading of this boundary, under an
independence rule that forbids reading our analysis first. Its conclusion —
including any disagreement about the fixture map — is appended here when it
lands. **This section is the single most consequential place where an
independent view could change our design.**

---

## 6.8 Independent compliance judgement (seat A3) — including a disagreement

A second seat produced an independent reading of this boundary under an
independence rule that forbade it from reading our analysis first. Its full
report is at `/workspace/verify/compliance_boundary.md` (57 KB). Summary:

**It agrees with our reading on the central point, and sharpens it.** Its
one-line judgement:

> "Precompute the pinned commit's *structure* — which tests exercise which
> code, which tests read which fixture — and never precompute what a *patch*
> breaks; the map may be keyed by an artefact of the pinned commit and valued
> only as a dependency, never by a patch or an edit-category and never as an
> outcome."

Its four-question decision procedure for any artefact we might commit:

1. Can every fact in it be reproduced from the pinned commit alone? **No ⇒ prohibited.**
2. Is any key derived from a patch, a patch id, or an edit-category? **Yes ⇒ prohibited.**
3. Does any value assert an *outcome* ("this breaks") rather than a *dependency* ("this exercises / reads")? **Yes ⇒ prohibited.**
4. Otherwise ⇒ a permitted map, provided its generation command, its pinned inputs and its sha256 are in the repository.

Our four committed artefacts pass all four: the coverage map, the symbol
index, the fixture map and the dialect index are each a function of the
pinned tree, are keyed by nothing but the tree, and assert dependencies.

### 6.8.1 Where A3 disagrees with us — and it is a real challenge

A3 judged the **hypothetical** rule "a comment-only patch selects no tests"
to be **PROHIBITED by the letter**:

> "A comment-only special case is literally 'a table from … a kind of edit, to
> the tests it breaks', with the degenerate value ∅. […] Treat as prohibited /
> do not do it."

It also raised a **score** objection, and ran the experiment: it inserted
four kinds of comment into `tests/fixtures/optimizer/simplify.sql` on the
pristine tree and ran the real test:

| Variant | Result | Mechanism |
|---|---|---|
| A — `-- comment` at column 0, in the expected half | **PASS** | `_filter_comments` strips it |
| B — `# comment` in the expected half | **FAIL** | `_filter_comments` strips only `--` at column 0; the `#` line becomes part of the expected string, compared literally |
| C — indented `-- comment` in the expected half | **FAIL** | survives the filter → literal mismatch |
| D — `# comment` in the SQL half | **FAIL** | `_extract_meta` raises on a `#` header line without `:` |

**"This is the README's warning made mechanical"** — a comment-only patch can
break a test, and *which comment syntax decides it*.

**We checked both objections against our actual system:**

1. **The score objection is already covered.** A3's four variants are all in
   a **`.sql` fixture**. Our selector's fixture branch fires *before* the
   comment rule and maps the fixture to its exact pytest function. We built
   A3's variant D and ran our selector on it: it selects
   `tests/test_optimizer.py::TestOptimizer::test_simplify` — the test A3
   proved fails. **Not empty, and correct.** Our comment rule applies only to
   `sqlglot/**.py` files, where a `#` comment is inert unless it is inside a
   docstring's text (which we detect explicitly).
2. **The compliance objection is a genuine letter-vs-purpose question**, and
   it applies with equal force to our **Mechanism A** (the `is`→`==`
   equivalence rule), which A3 had not seen and which has the same shape: "if
   the patch has this shape, no test is affected".

**Our reading, stated so it can be attacked:** the prohibition targets
*answers worked out ahead of time and looked up*. Our rules are **runtime
derivations**: each computes a property of the *patched file* — "these two
files are semantically identical" — from the patch text and the pinned source,
by a proof anyone can rerun. Nothing is stored per patch, per patch id, or per
edit-category; the stored artefacts are functions of the pinned tree alone, and
they assert *dependencies*, not outcomes. A rule of the form "if the patch
*changes the code*, the affected tests are the ones that execute the changed
lines" is the same shape and is plainly what the organisers intend to permit.

**The residual risk is a human judgement, and it is fatal if we lose it.** The
organisers publish an address for exactly this (`hi@joinbuilders.org`), and
P02's own rule is *"Ask the organizers if rules.md leaves you unsure."*

> **ACTION (P02 call P12-a): email the organisers two specific questions and
> ask for a one-line ruling.**
> 1. *Is a map from a source file to the tests that execute it, plus an AST
>    index of the pinned tree, a permitted "coverage / import / fixture map"?*
> 2. *Is a runtime derivation that proves a given patch is semantically
>    equivalent to the pinned code (and therefore cannot affect any test)
>    permitted, or does it read as "a table from a kind of edit to the tests it
>    breaks"?*
> **Ask before we ship, and ship the answer in the README.** If the ruling is
> negative, the fallback is A3's "uniform dependency rule" — treat a comment
> (or an equivalence-shaped edit) as an ordinary change to that file and
> over-select — at a cost of ≈ 43 s scaled. We can afford that fallback
> **only if we know before the final**, which is why the email goes out in
> hour one, not hour twenty.

### 6.8.2 A3's other findings worth keeping

- **The starter's fixture framework is confirmed from the source**: a fixture
  file becomes one pytest function whose `subTest`s carry the cases — so a
  fixture edit fails exactly one test, and the map is a property of the
  pinned tree.
- **The organisers read the rules for other precomputation**: A3 checked the
  competition-wide rules and found no other precomputation clause.
- **A3's own summary of what would be non-compliant**: any lookup table from
  patch bytes or edit-kind to failing tests; anything that memorises the 30
  sample commit ids or patch hashes; any per-test "does this test ever fail"
  prior tuned to the 30 sample failure counts (A3 shows test 1490 is 0/30 with
  a 10 % upper bound against a 9.61 % threshold — a coin flip from 30
  observations); anything that assumes the practice mix (40 % of commits break
  nothing) transfers to the final; anything tuned to the practice *wall-clock*
  budget.
- **A3 flags one thing we had not considered**: deliberately landing ≈0.9 s
  behind a rival to exploit the tie band is fragile, because it depends on a
  rival's score, which we do not control. **Agreed — we will not do it.**
