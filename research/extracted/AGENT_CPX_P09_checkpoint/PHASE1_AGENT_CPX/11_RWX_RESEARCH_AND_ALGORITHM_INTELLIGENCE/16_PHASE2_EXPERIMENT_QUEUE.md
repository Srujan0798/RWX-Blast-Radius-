# 16 — Phase 2 Experiment Queue (P05 v1.0)

The experiments below continue the P04 queue (E-P4-3..8, DAG N1–N12 in `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/14_PHASE2_RESOURCE_BLUEPRINT.md`); they do not replace it. **Nothing here is run in P05** (no product build). Priority order = expected information per hour.

| ID | Question | Method | Inputs | Pass / fail (objective) | Owner | Depends on | Est. effort |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-P5-Q1 | Is C3 safe? Which components are necessary? | build a blind held-out corpus of synthetic edits on eb11aec, stratified: function body, class table, dialect module, add/remove method, fixture, comment/format. Label by running the suite on the patched tree. Evaluate C0, C1, C2, C3 | sqlglot public repo; target image | C3: 0 misses (flaky-explained excluded, with evidence). Each removed component must produce ≥ 1 miss in its stratum, or it is dropped as unnecessary | A6 (corpus), A3 (selector) | E-P4 N2 interfaces | 3–4 h |
| E-P5-Q2 | Precision: selected seconds per commit | same corpus; cost via `ref_scorer.py` | as Q1 | C3 median cost < C1 median cost; report full distribution, not a single mean | A3 | Q1 | 1 h |
| E-P5-Q3 | Scheduler optimality and slack filling | LPT + LB for k = 1..8 on all Q1 selections; slack-fill simulation | Q1 selections, tests.json | H-01 and H-10 thresholds (15) | A4 | Q1 | 0.5 h |
| E-P5-Q4 | 3.13 vs 3.14 map drift; selector CPU on amd64 | rebuild E-P5-2/3 maps inside python:3.13-slim on native x86 (GitHub x64 runner per D-23); time the selector | Docker image | H-08 decided; H-09 CPU budget met | A5 | image build | 1 h |
| E-P5-Q5 | Is in-box confirmation running ever net-positive? | measure the CPU of running k cheap tests vs their recorded seconds | target image | net gain > 0 on ≥ 1 stratum, otherwise U2 is rejected for good | A5 | Q4 | 0.5 h |
| E-P5-Q6 | Determinism / isolation of the sqlglot suite | 5 baseline runs + 2 random orders (pytest-randomly is not in the product; dev only) | target image | list of nondeterministic tests (expected 0); any found → R-35 mitigation | A6 | image | 1 h |
| E-P5-Q7 | Can prediction-based dropping be certified? | only if Q1–Q2 leave ≥ 10 s/commit of headroom: tune one global constant on the dev split, test on the blind split | Q1 corpus | Clopper–Pearson 95% bound < Δ/300 (09 §3) | A6 + A2 reviewer | Q1, Q2 | 1–2 h |
| E-P5-Q8 | Checksum rule safety (docstrings, line numbers) | grep tests for `__doc__`, `inspect.getsource`, line-number assertions; targeted edits | sqlglot tests | 0 failing tests on checksum-equal edits | A3 | — | 0.5 h |

Gate: no candidate enters the product unless its Q1 stratum shows 0 misses and its Q2 cost improvement is positive (D-27).
