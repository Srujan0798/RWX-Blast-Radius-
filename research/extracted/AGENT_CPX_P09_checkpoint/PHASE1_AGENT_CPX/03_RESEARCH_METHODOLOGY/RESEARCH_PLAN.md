# Research Plan — Agent CPX (P02–P11)

| Protocol | My contribution | Concrete output | Est. wall time |
| --- | --- | --- | --- |
| P02 Official intelligence | re-fetch and diff all rule files; extract every numeric limit; list ambiguities to test | IR: rule-to-test matrix | 0.5 h |
| P03 Competitive intel | archive raw boards (timestamped) for each track; no interpretation beyond counts | snapshots + counts | 0.25 h |
| P04 Capabilities | verify the tools I need actually run (Python versions, Rust toolchain for the Shopping generator) | IR: toolchain check | 0.5 h |
| P05 Research | build bench harnesses for nominated techniques | bench scripts | as nominated |
| P06 Harness | measure the loop cost per track (build/run/score seconds) | IR: loop-cost table | 0.5 h |
| P07 Hypotheses | attach a falsification test to each hypothesis | test specs | 0.5 h |
| P08 Architecture | check every shipped component against the runtime limits | limits checklist | 0.5 h |
| **P09 Proof-of-work** | **run the official gates for all three tracks** | **PoW verdicts with numbers** | **2–4 h; should start in parallel now (D-03)** |
| P10 Red team | reproduce or refute red-team claims | refutation log | 1 h |
| P11 Handoff | evidence summary for the final choice | final evidence table | 0.5 h |

## Carried-forward work (already measured before P01)
See `04_INTELLIGENCE_RECORDS/IR-010`. It covers the Blast Radius PoW: coverage map, 30-commit replay and miss root causes.

## Duplication avoidance
- Every IR has an ID and a source list. Before starting any investigation I search my own IR index first.
- The orchestrator receives an IR index so overlaps with other agents become visible at merge time.
