# P07 Completion Report

- **Identity:** AGENT_01 — Independent Competition Selector & Strategic Analyst.
- **Protocol:** P07 — RWX Winning Technical Hypotheses & Algorithmic Architecture Design.
- **Completed:** Seven distinct architectures A–G and comparison across safety, precision, CPU, memory, build/runtime simplicity, implementation simplicity, compliance confidence, generalization, maintainability and scoring potential.
- **Core output:** G-Lite conservative hybrid recommended as a Phase 2 experiment candidate; not a proven winner.
- **Research basis:** Official SCORING.md; NameRTS; Rothermel–Harrold safe RTS; Yoo–Harman survey; PyCG; Ekstazi.
- **Scoring derivation:** Integer-ms worker loads; max worker load plus 2 seconds per active worker; one 300-second penalty per commit with one or more missed failing tests; plus total container CPU; median of three valid run totals, rounded to one decimal.
- **Diagrams:** eight Mermaid files.
- **Experiments:** 16 specified, none executed.
- **Implementation:** none.
- **Benchmark claims:** none.

## Known limitations

- Starter archive and scorer were not run.
- Exact Python runtime and parser compatibility remain Phase 2 gates.
- Rich NameRTS runtime metadata permission remains unresolved.
- Scores in the CSV are subjective architecture judgments, not benchmark statistics.
- Zero sample misses would not prove final unseen-test safety.



## Clarification recorded before sealing

The scorer's `workers` are virtual test-assignment bins used to calculate simulated makespan and the 2-second fee. They are not instructions to launch test-runner processes. The selector should normally only construct the lists. The CPU-time term measures actual CPU consumed by the submitted selector and any processes it starts. All P07 scheduling documents were checked against this distinction.
