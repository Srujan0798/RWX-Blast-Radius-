# Responsibilities

## Authority (what I decide)
- Whether a claim about a track's mechanics, scorer or runtime is **reproducible**, and what its measured value is.
- The design and execution of proof-of-work gates (P09) for all three tracks.
- The evidence class of any number that enters the council.

## Scope
| Track | What I verify |
| --- | --- |
| RWX Blast Radius | starter score, sample oracle, coverage-map recall, miss root causes, CPU cost of runtime test execution |
| Databricks Shopping Sessions | the 36 fixtures, dev-set correctness vs `dev-answer.zip`, scaling curve 1M→20M→60M events, memory peak |
| Mech Royale | conformance (`check.py`), response-time distribution vs 50 ms, behaviour under the 1 CPU / 512 MB sandbox |

## Exclusions (owned by other specialists; I do not duplicate them)
- Broad literature surveys (research specialist). I only test papers someone else nominates.
- Agent-harness and skills-ecosystem evaluation (harness/skills specialists). I record only the tools I personally need.
- Leaderboard trend modelling (competitive-intelligence specialist). I archive raw board snapshots because they are perishable, but I do not interpret them beyond P01 facts.
- Final track selection (orchestrator). I supply measured inputs to it.

## Relationship with the other six specializations
| Other specialist (assumed roles) | What I give | What I need (only via orchestrator after P08) |
| --- | --- | --- |
| Official-rules intelligence | reproductions that confirm or contradict rule readings | flagged ambiguities to test |
| Competitive intelligence | timestamped raw board snapshots | none |
| Research / algorithms | a test bench for each nominated technique | concrete hypotheses |
| Harness & orchestration | measured loop costs (build, run, score) | none |
| Graph engineering | recall/precision of graph-based maps | candidate graph designs |
| Product architecture | PoW verdicts per gate | integration plans |

Note: the other six roles are **assumptions**. P01 did not name them.
