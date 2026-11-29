# 11 — Generalization to Unseen Changes and Robustness (P07 v1.0)

The final batch is hidden, about 1.5× the practice size (VF). The 30 samples are the only labelled data. Anything tuned to them is at risk, and anything *derived from* them in the form patch/edit-kind → tests is prohibited (VF: "no table from a patch, or from a kind of edit, to the tests it breaks").

## 1. Change kinds we must handle without having seen them (TI from source structure + sample anatomy)
| Kind | Seen in samples? | Mechanism that handles it | Residual risk |
| --- | --- | --- | --- |
| function-body edit in core (parser/generator/expressions) | yes | R1 coverage | heavy-test precision; new branches |
| dialect-layer edit (parsers/generators/dialects) | yes (15 file touches) | R1 + dialect registry | dialect inheritance overrides (R5) |
| class-body table edit (`TRANSFORMS`, `FUNCTIONS`, token maps) | yes (5 commits) | R2 module-users ∩ name readers | dynamic name reads (`getattr`) → module users |
| fixture edit | yes (11 file touches) | R3 open-trace | computed paths; gzip fixtures (`test_executor.py:36–44`, VF) |
| comment/blank only | yes (3 commits) | T1 | official caveat; source-reading tests (`test_typing.py`) |
| docstring edit | not identified | AST differs → R1 (docstring line is covered at def time) → module users | doctest-style tests reading docstrings |
| new function/class | unknown | R5 (callers/overrides) | new dispatch keys (`<key>_sql`) |
| file add/delete/rename | not seen | R8 → fallback | cost only |
| tests/ edits | not seen | R4 | helpers → many users |
| packaging (`setup.py`, `pyproject.toml`, `sqlglotc/`) | not seen | `test_sqlglotc.py` runs `sqlglotc/setup.py` via runpy (VF) → R3/M_open must cover it; otherwise fallback | — |
| multi-file mixes | yes (3 commits) | union of rules; the max tier wins | — |

## 2. Robustness principles adopted
1. **Rules are derived from code semantics, never from sample outcomes.** Example: R3 exists because fixture files are read by tests (source fact), not because "10/10 fixture commits broke" (sample outcome).
2. **Unknown → conservative.** The tier system routes anything unclassified to fallback (T4).
3. **Validation on a corpus the selector never saw.** Synthetic mutations of the pinned commit (operator swaps, constant changes, table-entry edits, fixture byte edits, comment/docstring edits, added methods) are labelled by actually running the suite. It is split blind (A6 owns the split, D-25). Samples are used only as a smoke test.
4. **Stratified reporting.** Per rule tier R1–R8, report n and the zero-miss bound. A stratum with small n is reported as such; we do not pool it away.
5. **Environment fidelity.** Maps are built inside the linux/amd64 target image at build time, never on the Mac (M4 Pro, arm64). The P05 caveat about the 3.14 `__annotate__` difference applies.

## 3. Robustness of each architecture to distribution shift (TI)
- A: misses only through untraced dynamic edges; cost explodes with core edits.
- B: brittle; any new idiom can break its rules.
- C: robust in name space; misses through string-computed dispatch.
- D: robust where coverage exists; R2/R3/R5 are the exposure.
- E: robust by construction (unknown → fallback); its cost depends on the T4 rate.
- H: robust *for detecting harmlessness* (it observes), but cannot recover tests that D left out.

## 4. Robustness hazards specific to the runtime box (VF limits, P02 08/07)
- 2 cores, 4 GB, 3 min/batch (4.5 min final); 64 MB /tmp; read-only disk; user nobody; ≤ 256 processes; no network.
- H must keep its overlay below 64 MB: copying the whole package with pycache costs 8.24 MB (E-P7-3). Copying only changed files and symlinking the rest is smaller.
- `test_sqlglotc.py` and `test_executor` write temp files. In XC these must be classified heavy/ineligible or confined under /tmp.

## 5. What would show the design does not generalize (stop conditions for Phase 2)
- Any miss in a blind synthetic stratum with no rule bug to fix → widen that rule to its module-user superset.
- Fallback rate in the blind corpus > 20% of commits → the design is not competitive (TI from file 10 budget).
- XC false-pass > 0 in X-01 → XC stays off.
