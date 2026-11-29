# Nine-Part Operating Architecture (as I understand it)

| # | Component | Kind | Purpose | My use as CPX | Product-time? |
| --- | --- | --- | --- | --- | --- |
| 1 | Council of Kangs | core mode | independent multi-model reasoning; disagreements settled by evidence, not by vote | I supply the evidence that settles disagreements | no |
| 2 | Hierarchical multi-agent orchestration | core mode | senior / specialist / execution tiers under one authority | I am a specialist; execution workers can run my benchmark scripts | no |
| 3 | Research-paper integration | core mode | papers that become implementable advantages | I test nominated techniques; I do not survey | ideas only |
| 4 | Skills, tools and plugins (30-item catalogue) | core mode | capability inventory | minimal set (RELEVANT_SKILLS.md) | no |
| 5 | Harness and loop engineering | core mode | PLAN→DELEGATE→EXECUTE→TEST→OBSERVE→REVIEW→IMPROVE | my benchmark loop is one instance of this | no |
| 6 | Graph engineering | core mode | graphs only where they help computation | I measure whether graph maps improve recall/precision (e.g. test-impact graph) | yes, if validated |
| 7 | Dual-layer integration | core mode | split dev-time intelligence from the shipped artefact | I check that shipped products run offline within limits | the boundary itself |
| 8 | Memory and state engineering | foundation | persistent, versioned project knowledge | this dossier plus a git history is my memory | no |
| 9 | Deterministic orchestration and control | foundation | state machines, task DAGs, retries, isolation | protocol gates and the MANIFEST hash chain | no |

## How they form one system (my reading)
Foundation 9 sequences the work, Foundation 8 preserves it, Mode 2 assigns it, Mode 1 challenges it, Modes 3/4/5/6 supply means, and Mode 7 decides what ships. Evidence (my role) is the currency that moves a decision between stages.

## Challenge recorded (see D-03)
An eleven-protocol sequential research phase does not fit a ~30 h window that also has to hold the build. The modes are sound. Their **scheduling** needs to change: P09 proof-of-work should run in parallel with P02–P08, not after them.
