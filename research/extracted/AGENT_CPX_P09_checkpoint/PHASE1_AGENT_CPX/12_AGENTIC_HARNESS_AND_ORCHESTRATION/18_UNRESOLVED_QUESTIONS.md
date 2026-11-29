# 18 — Unresolved questions (P06)
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

These are marked unresolved because the evidence I can reach does not settle them. None of them is guessed in the other files.

| ID | Question | Why unresolved | How to resolve | Blocking? |
| --- | --- | --- | --- | --- |
| U-P6-01 | Which models and plans does the team actually have in Claude Code and Codex (opus/sonnet/fable access, rate limits, quotas)? | no account was shown to me; P04 R-26 | T0 check 1 + E-P4-3 | routing defaults only |
| U-P6-02 | Do the documented CC controls behave as documented on the team's CC version: deny hook exit 2, `isolation: worktree`, depth 1, concurrency 3, `failIfUnavailable`, permission rule matching? | CC is closed source; the repo holds no harness code (01); docs may describe a newer version | T0 checks 2–5 | **yes** for N0 (fallback exists) |
| U-P6-03 | Does Codex `exec` in read-only mode give an independent review with no write access in the team's version? | docs read (S-146, S-147), not run | T0 check 6 | G1–G3 quality |
| U-P6-04 | Why does sqlglot `TestGenerator.test_generator_memory` (Trino subtest, tracemalloc delta < 1,024 B) fail in serial runs but pass in concurrent ones? E-P6-4: failed 3/3 serial runs (2 with `-x`), passed 4/4 concurrent runs (x86 sandbox, Python 3.14.8) | single environment; the target is Python 3.13 on amd64; cause unknown (HYPOTHESIS: first-use cache allocations after a different import order or timing) | N13 in the target image, 5 runs + 2 orders (E-P5-Q6) | could affect ground truth for patches touching generator code (R-38) |
| U-P6-05 | Peak memory of CC/Codex processes on macOS | not measurable here | T0 check 7 | allocator token counts |
| U-P6-06 | GitHub Actions concurrency and minutes for a private repo on the team's plan | plan unknown | T0 GH x64 job | N10 timing |
| U-P6-07 | Will "fable" or other CC aliases in the docs (S-130) be available to the team? | alias documented, access unknown | `/model` list at T0 | no |
| U-P6-08 | Grok Build binary vs public source (v1.0.77 vs v1.0.45): which documented features exist in the public code? | source lags the binary (01) | only if Grok becomes the fallback | no |
| U-P6-09 | Real token cost of our workflow vs the vendor multipliers (≈ 15× multi-agent, ≈ 7× teams) | vendor-reported (S-156, S-139); our workflow differs | `ops/costs.csv` after 5 tasks | no |
| U-P6-10 | Does the 3-agent plateau hold once real durations replace estimates? | E-P6-3 uses P04/P05 planning estimates | re-run `taskgraph.py` with actuals at G1 | no |
