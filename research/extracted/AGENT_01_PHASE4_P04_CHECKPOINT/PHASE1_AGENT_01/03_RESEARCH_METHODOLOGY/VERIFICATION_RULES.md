# VERIFICATION RULES — AGENT_01

## R1 — A number without a command is not evidence

Every performance figure in this dossier carries the command that produces
it. The canonical reproduction set:

```sh
# the Track A selector on the official sample set, scored by the OFFICIAL scorer
cd /workspace && python3 harness/golden.py --strategy selector

# the controls (the same harness, three selections)
python3 harness/golden.py --strategy oracle     # 107.194 s  (exact failing tests, 1 worker)
python3 harness/golden.py --strategy all        # 1210.470 s (every test, 3 workers)

# the product, standalone, in the container's data layout
cd /workspace/product && DATA_DIR=/tmp/fakedata python3 app/selector.py > /tmp/out.jsonl
python3 /workspace/br/score.py /workspace/br/sample /workspace/br/sample/answers.json /tmp/out.jsonl

# the unit tests for the patch applier
python3 /workspace/brkit/test_applydiff.py

# the Track B proof of work
cd /workspace/ss_work && python3 scripts/run_fixtures.py fixtures -- python3 pipeline/fast.py
cd /workspace/ss_work && python3 scripts/differential.py --seed 5
```

## R2 — The organisers' scorer is the only scorer

Self-computed scores are cross-checked against `br/score.py` — the file the
organisers say mirrors the server's arithmetic. Agreement to 0.001 s on four
independent selections is the acceptance test for our own cost model.

## R3 — Environment fidelity is a gate, not an assumption

Before any map or timing is used, the environment is compared to the
organiser's:

| Check | Command | Pass condition |
|---|---|---|
| Test set identity | `pytest tests/ --collect-only -q` on sqlglot @ `eb11aec` | node IDs identical in order to `tests.json` (1620 + 1 skipped) |
| Test outcomes | the coverage build's summary line | `1620 passed, 1 skipped` |
| Per-test durations | join our `--durations` output against `tests.json` | no systematic divergence (a >3× divergence on any test is investigated) |

## R4 — A missing failure is a failure of the instrument, not of the data

When the selector misses a test that the ground truth says fails, the
*instrument* is suspect before the data is. Every such miss in this dossier
was traced to a **measurement artefact** (INTEL-003), never to "the rule is
subtle". Each fix is a change to how we measure, and each is stated as such.

## R5 — Rejections are recorded with numbers

"Import-graph reachability is too coarse" is worthless without the number.
Every rejected approach in this dossier carries its measured cost: import
graph **4524.228 s**, file-level **256.5 s**, whole-file selection **451.4 s**,
ML prioritisation **rejected on principle** with the reasoning.

## R6 — Independence is declared, not implied

Findings authored by another seat are marked as such in the record header.
Nothing authored by another agent is presented as this seat's independent
conclusion, and this seat's own implementation is flagged as **not independent
of its own measurements** (see `README.md` §1).

## R7 — No claim of a first-place probability

The charter and the competition both invite a probability estimate. We do not
produce one: the field is dense, the final is unseen, and a fabricated
percentage is the easiest way to make a whole dossier worthless. We produce a
**ranking with reasons, a falsification condition, and a measured gap**.

## R8 — Artefacts over assertions

A claim that could be a file *is* a file. The dossier's intelligence records
point at code, data and logs, not at prose summaries of them.
