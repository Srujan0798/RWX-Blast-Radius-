# 18 — Unresolved Questions (P07 v1.0)

Earlier U-items (U-01…U-13, U-P5-xx, U-P6-01…10) remain as recorded. New items:

| ID | Question | Why it matters | How to resolve |
| --- | --- | --- | --- |
| UN-P7-01 | What share of practice/final commits is harmless, and how many are harmless *code* edits? | it decides the economics of XC (break-even 9.6–24.9% in sandbox scenarios) | infer from our own leaderboard submissions (differences between variants); SYN cannot answer it |
| UN-P7-02 | What exact pytest invocation, plugins, Python version and timeouts does the grader use to produce labels? | XC fidelity (R-48) | official docs / organiser question; until then assume the kit's documented environment and test both runners in X-01 |
| UN-P7-03 | Do labels include flaky tests (R-38) as failing on some commits? | unavoidable misses | X-11; official clarification |
| UN-P7-04 | How large are the coverage maps in a compact format, and what is their load CPU? | the CPU lever and the 20 MB repo limit | X-04 |
| UN-P7-05 | Is selector CPU on amd64 grader hardware similar to the sandbox measurements? | the XC budget | X-01/X-04 on amd64 |
| UN-P7-06 | Does partial re-import (N-3) preserve verdicts given module-level caches (`dialects/__init__.py` `globals()[name] = attr`)? | XC CPU | X-01b |
| UN-P7-07 | Do any tests assert on source line numbers or read sqlglot sources beyond `tests/test_typing.py`? | T1 soundness | X-06 + full open-trace at build |
| UN-P7-08 | Does the leader emit `[]` on harmless code edits, or win by other means? | strategic, not technical | not resolvable from public data; it is not used as an input |
| UN-P7-09 | τ (the heavy threshold for XC eligibility) and the XC CPU budget | global constants (A7) | X-01/X-03 |
| UN-P7-10 | Build-time budget for two-pass coverage + heavy-test fine evidence within 10 min at 4 cores | N-5/N-2 feasibility | build dry-runs in Phase 2 |
