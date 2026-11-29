# 05 — FAILURE SEMANTICS

**Class: VERIFIED FACT** (the definition is quoted from `SCORING.md` and the
track page) with **CROSS-VERIFIED** behavioural consequences.

## 5.1 The official definition

> "A test fails on a commit when pytest reports a failure, an error, or a
> timeout for it, or when its file cannot be imported. A test with subtests is
> one test, and one failing subtest fails it."
> — track page, `What fails means`

> "A commit is a miss when at least one of its failing tests is in none of its
> workers. Each miss adds 300 seconds. The commit's own cost still counts."
> — SCORING.md

**And the warning that matters most for the cheapest-looking optimisation:**

> "A change that only adds a comment is not promised to be harmless."

## 5.2 The five failure mechanisms, and what each implies for selection

| Mechanism | What it means | Selection implication | Class |
|---|---|---|---|
| **assertion failure** | the test's expectations no longer hold | the changed code must be *executed* by the test — coverage is sound for this | VERIFIED FACT |
| **error** (exception) | the test raised | same: the changed code must be executed | VERIFIED FACT |
| **timeout** | the test exceeded its limit | a change can make a test slow without touching its assertions | VERIFIED FACT |
| **file cannot be imported** | the module raises at import — a **syntax error**, a bad decorator, a circular import | **coverage cannot see this**: the failing lines are the module's *import-time* lines, which belong to no test | VERIFIED FACT + CROSS-VERIFIED |
| **subtest failure** | one failing subtest fails the whole test | the optimizer's fixture tests are one pytest function per fixture file, with dozens of subtests — so a fixture edit fails exactly one test but may mean dozens of wrong assertions | VERIFIED FACT |

## 5.3 The cases P02 §7 asks us to investigate

### Changes without failures (12 of 30 sample commits)
The correct answer is `"workers": []`, cost 0. **But this is the dangerous
answer**, because "no failure" is only knowable *after* the fact. The
asymmetric cost says: a wrong `[]` costs 300 s; a needless test costs ~2 s.
⇒ **the asymmetry is 150:1 in favour of running one extra test.**

### Comment-only changes (3 of 30; all three break nothing in the sample)
The rules explicitly warn that a comment change is **not promised** to be
harmless. A comment can matter when it is (a) inside a **docstring** — changing
`__doc__`, which a doc test may assert; (b) a **directive** comment
(`# type: ignore`, `# noqa`, `# fmt: off`) whose meaning is read by a tool;
or (c) inside a **fixture `.sql`**, where sqlglot's own loader filters
comments. A Python comment is otherwise inert: Python's compiler ignores it,
so inserting one *before* a docstring does not change `__doc__` (the string
remains the first statement).
**Selection policy: treat a comment-only change as harmless only after
checking that it is not inside a docstring and not a directive comment.**
This is a *documented inference*, and it is the reason our comment handling
distinguishes "comment at the docstring's first line" (harmless) from
"comment inside the docstring text" (not harmless).

### Changes that affect several tests
The `3utz` sample commit — one line in `sqlglot/serde.py` — breaks **37**
tests. The mechanism is non-obvious and is the most valuable thing this
dossier knows about the failure model: **the optimizer fixture tests submit
work to a spawned `ProcessPoolExecutor`, and the result is pickled back
through `Expression.__reduce__` → `sqlglot.serde.dump`.** So a change in
`serde.py` breaks every fixture test even though none of them touches
`serde.py` in the parent process.
**Selection implication: "which tests execute this file" is not the same
question as "which tests can be affected by it".** Coverage is sound only if
the measurement environment matches the evaluation environment.

### Multiple failing tests in one file
The penalty is per **commit**, not per file or per test. A commit that misses
one of its 37 failing tests costs exactly as much as one that misses all 37.
⇒ **there is no partial credit and no cheap miss.** One wrong decision voids
a whole commit.

### Uncertain dependencies
Where the analysis cannot establish soundness, the rule is the marginal-value
threshold of §02.3: include the test if its failure probability exceeds
`τ/300 000`. Because that threshold is so low for cheap tests, *insurance is
nearly free for cheap tests and expensive for slow ones* — which is exactly
the shape of a sensible insurance policy.

## 5.4 Safe zero-test decision vs unsafe omission — the distinction P02 asks for

| | **Safe zero-test decision** | **Unsafe omission** |
|---|---|---|
| What it is | "no test can be affected, and the analysis *proves* it" | "I believe no test is affected" |
| Evidence required | the changed lines are executed by **no** test, and the change is inside a function body (so there is no import-time effect), and the patched file still parses | none — a prior belief |
| Cost when wrong | +300 s | +300 s |
| Correct rate needed | ≫ 99 % | — |

**The practical rule we ship:** output `[]` **only** when every changed line
is a comment that is not inside a docstring, or when the changed lines are
executed by no test at all *and* the enclosing scope is a function body.
Everything else gets a selection. Our sample measurement: 12 of 30 commits
break nothing, and the three comment commits are selected as `[]` with zero
misses.
