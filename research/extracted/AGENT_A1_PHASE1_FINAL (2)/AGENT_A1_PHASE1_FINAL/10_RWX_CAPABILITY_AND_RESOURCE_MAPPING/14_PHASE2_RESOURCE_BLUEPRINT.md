# Phase 2 Resource Blueprint — RWX

This is an actionable resource allocation plan for the local engineering phase. It does not implement the selector or assume the starter is already inspected.

## Gate 0 — Acquire and inspect official kit

**Owners:** A1 + A6  
**Inputs:** Official starter archive, `SCORING.md`, sample dataset, sample scorer.  
**Outputs:** Archive manifest, source tree map, local run instructions, exact runtime/build contract, known-good base checksum.  
**Gate:** Archive integrity checked; README/scorer/fixtures opened; baseline command runs.

## Gate 1 — Reproduce baseline and harness

**Owners:** A6, A7  
**Resources:** Docker/Buildx, pytest, official local scorer, Git worktree.  
**Outputs:** baseline score components, CPU/time/memory, stdout validator, run ledger.  
**Gate:** Repeated run succeeds and reproduces official baseline or discrepancy is documented.

## Gate 2 — Build baseline knowledge maps

**Owners:** A2, A3  
**Resources:** Python `ast`, unified diff parser, coverage.py/pytest-cov if permitted, fixture collection; Graphify or Understand Anything only as a developer aid.  
**Outputs:** import/definition map, test metadata, baseline coverage/fixture map, provenance.  
**Gate:** maps match inspected source and are reviewed against allowed/prohibited rules.

## Gate 3 — Selector hypothesis

**Owners:** A4 + A2/A3  
**Resources:** high-tier model for design/review, mid-tier coder, unit tests.  
**Outputs:** initial deterministic candidate selection and explicit uncertainty/fallback rules.  
**Gate:** all sample commit outputs valid; miss count reported; false-negative investigation documented.

## Gate 4 — Scheduling and score-aware optimization

**Owners:** A5 + A6  
**Resources:** exact integer-millisecond scoring model, scheduler sweep, container CPU measurement.  
**Outputs:** worker partitioner and comparison table across worker counts.  
**Gate:** optimizer improves scorer under repeatable conditions, not just makespan.

## Gate 5 — Integration, robustness and red-team

**Owners:** A7 independent; A1 integration authority  
**Resources:** adversarial patches from generalized categories, schema fuzzing, corrupted/missing inputs, read-only runtime, offline container.  
**Outputs:** failure list, fixes, residual risk and reproducible test suite.  
**Gate:** no known prohibited lookup, strict output valid, all tests/benchmarks recorded.

## Tool activation plan

1. Use current main coding harness and its native agent facilities first.
2. Activate Superpowers TDD/debug/review workflow(s).
3. Add one compatible set of Matt Pocock / Addy skills only where non-overlapping.
4. Use Graphify as first candidate for structural codebase map; compare Understand Anything if parser evidence or explainability is weak.
5. Use ECC selected components only if the main harness has a missing capability.
6. Keep Claude-Mem optional; the Git project ledger is authoritative.
7. Use Hermes, DeepSeek Harness or Grok Build only if a measured requirement justifies changing/adding a harness.
8. Ignore visual design, slide, video and marketing repos for this benchmark.

## Phase 2 go/no-go records

Every phase gate stores:
- input commit and file hashes;
- exact command and container digest;
- scorer version;
- correctness/miss count;
- simulated CI seconds;
- CPU user+system seconds;
- wall time;
- peak memory;
- repository/image size;
- stdout validation;
- reviewer;
- final decision.

## Non-negotiable product constraints

- Offline at runtime.
- Linux/amd64 compatible.
- Respect CPU/RAM/time/process/filesystem/temp/output/repository limits.
- No external memory, skills, MCP, agent frameworks or remote models in the runtime path.
- No patch→failure lookup or edit-kind→failing-tests answer table.
- All baseline maps must have source commit and reproducible derivation record.
- Official scorer and hidden final evaluation determine success.
