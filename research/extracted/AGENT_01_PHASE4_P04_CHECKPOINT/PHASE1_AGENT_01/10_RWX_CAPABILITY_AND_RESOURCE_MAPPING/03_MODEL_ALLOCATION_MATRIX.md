# 03 — MODEL ALLOCATION MATRIX

**P04 §6 asks for a routing policy, not a benchmark.** We publish **no model
benchmarks** and assume no model is universally superior. What follows is a
routing rule derived from the *shape* of the work and from what our three
independent seats actually did.

## 3.1 The three tiers, and the rule for assigning a task to one

| Tier | Definition | RWX tasks in this tier | Why |
|---|---|---|---|
| **HIGH-INTELLIGENCE** | the decision is irreversible, the evidence is contested, or a wrong choice costs 300 s | the scoring model; the compliance position; the three mechanism designs (B/C/D); the adversarial review of the map's soundness; the final pick; the red-team pass | these are the tasks where a wrong answer is fatal and where a second opinion changes the answer |
| **MEDIUM-TIER** | the task is bounded, the spec is known, and correctness is checkable | implementing a mechanism; writing the fixture/dialect maps; writing the golden harness; writing the mutation generator; reviewing a diff for scope | the fitness function decides, so intelligence is not the bottleneck |
| **LOW-COST EXECUTION** | the output is mechanical and machine-checkable | reformatting; renaming; running the scorer; appending ledger rows; file organisation; regenerating the map | these consume wall-clock and tokens for zero reasoning |

**The routing principle we use:** *route by the cost of being wrong, not by the
apparent difficulty of the task.* The map build looks like the hardest thing we
do and it needs **one** well-specified agent; the partition optimiser looks
trivial and it is worth 13.6 % of the score.

## 3.2 The routing table for RWX

| Task | Tier | Tool use | Context needed | Frequency | Review |
|---|---|---|---|---|---|
| Scoring model / cost arithmetic | **HIGH** | none (reasoning over `SCORING.md`) | `SCORING.md` + the four controls | once | **mandatory** — done (A2, reproduced exactly) |
| Compliance position | **HIGH** | fetch the rules | track page + `SCORING.md` + README | once, then on any new artefact | **mandatory** — done (A3) |
| Competitive landscape | **HIGH** | web search | leaderboard + public repos | ongoing (a snapshotter runs) | done (A4) |
| Mechanism design (B/C/D) | **HIGH** | AST tooling, coverage data | the map + the failing commits | 3 times | **mandatory** — each mechanism gets an adversarial pass |
| Adversarial soundness review | **HIGH** | the selector + the map | full dossier | once per mechanism | that *is* the review |
| Final pick under the 1 s band | **HIGH** | the ledger | every candidate's score + timestamp | once | mandatory |
| Fixture / dialect / statement maps | MEDIUM | `ast` | the pinned tree | once each | machine-checked (the golden gate) |
| Selector implementation | MEDIUM | editor + tests | the map format + `CONTRACT.md` | per module | the golden gate |
| Golden harness | MEDIUM | the organisers' `score.py` | the contract | once | machine-checked |
| Mutation generator / oracle runner | MEDIUM | pytest | the pinned tree | once | machine-checked |
| Ledger rows, file organisation | LOW | shell | the ledger schema | continuous | sampled |

## 3.3 What we observed about model behaviour (not a benchmark)

**VERIFIED from our own seats.** The three independent seats each produced
*different kinds* of value, which is the argument for a council over a single
model:

- **A2** did the thing a single model would have done — re-derived the
  arithmetic — and did it *better* than we did, because it was forbidden from
  seeing our reasoning and therefore found a stronger proof (the physical CPU
  bound) that we had not.
- **A3** found a *compliance* objection we had not raised ourselves, and then
  ran an *experiment* (four comment syntaxes in a fixture) that turned a
  qualitative worry into a measured one.
- **A4** found a public implementation we did not know existed, and the
  integrity-relevant chat claims.

**INFERENCE:** the value of the council came from *different framings*, not
from more tokens. **A single model asked the same three questions would have
answered all three consistently with our own (partly wrong) framing.** That is
the empirical basis for the council, and it is why the red team must be a
*different seat*, not a re-run of the author's own prompt.

## 3.4 The rule for disagreement

**No majority voting.** The resolution order is:
1. **Can a cheap experiment separate the hypotheses?** If yes, run it — that is
   how A3's fixture experiment settled a question that four paragraphs of
   argument could not.
2. **Is one hypothesis a superset?** If A's evidence implies B, take B.
3. **Is it a matter of fact or of judgement?** Facts go to an experiment;
   judgement goes to the chief architect, who records the reasoning.
4. **If it cannot be resolved, record it as UNRESOLVED with the experiment
   that would settle it** — and *do not act on it*. That is what "when
   uncertain, mark the matter unresolved" means in practice.

**Escalation to a premium model** is warranted only for a HIGH-tier task
whose evidence is contested. Everything else is routed down.
