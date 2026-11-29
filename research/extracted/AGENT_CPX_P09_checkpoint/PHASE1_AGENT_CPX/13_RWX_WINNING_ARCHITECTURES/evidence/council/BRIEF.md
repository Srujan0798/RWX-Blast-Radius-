# Independent architecture design brief (RWX Blast Radius)
You are one of several independent designers. Do not coordinate with others.

## Problem (official, verbatim rules in SCORING.md in this folder; track page https://www.joinbuilders.org/buildathon/tracks/blast-radius)
- A program receives /data/commits/<id>.patch (one unified diff against sqlglot at commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa; each patch stands alone) and /data/tests.json (1620 numbered tests: id, file, recorded seconds).
- For each commit print {"commit": id, "workers": [[test numbers], ...]} with <= 8 non-empty workers.
- Cost per commit = busiest worker's recorded seconds + 2 s per non-empty worker; "workers": [] costs 0. A commit whose selection omits ANY failing test adds 300 s. The program's CPU seconds (all processes) are added. 3 runs, median counts.
- Runtime: no network, 2 cores, 4 GB, read-only disk, 64 MB /tmp, 3 min per ~40-commit batch (final: ~60 commits, 4.5 min, includes kinds of change not seen in practice). Build: network, 4 cores, 8 GB, 10 min; may run sqlglot's tests to build coverage/import maps. Repo <= 20 MB.
- Rule: "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage, imports, fixtures) are allowed."
- A test fails when pytest reports failure/error/timeout or its file cannot be imported. A comment-only change "is not promised to be harmless".
- Baseline (run all, 3 workers) 1614.1 s on practice. Practice leader currently ~130.8 s (about 40 commits).

## Read-only materials you may inspect (never modify, never execute the kit's selector.py/score.py/Makefile)
- sqlglot source at the pinned commit: /tmp/br/sq (read only; do not run its tests, do not write there)
- sample tests.json and 30 sample patches: /tmp/br/kit/sample/tests.json, /tmp/br/kit/sample/commits/*.patch  (do NOT open answers.json)
- Do NOT read /home/user/workspace (another designer's notes live there; independence matters).

## Your task
Propose ONE complete architecture that you believe gives the lowest expected final score, in your own direction. Then one alternative you rejected and why.
Ground claims in what you actually inspected in the sqlglot source or patches (cite file paths / line numbers), and label each claim: VERIFIED FACT (you inspected it), TECHNICAL INFERENCE, ARCHITECTURE HYPOTHESIS, UNRESOLVED. Never invent benchmark numbers or probabilities. Light read-only Python scripts (AST walks, greps) are fine; keep each under 60 s CPU.

Required fields: technical idea; components with inputs/outputs; how it maps changed lines to tests (incl. Python dynamic constructs in sqlglot that create uncertainty); worker-count/assignment method; build-time vs runtime split; fallback behaviour for unseen change kinds; main advantage; main risk; strongest counterargument against your own design; unknowns; the single Phase 2 experiment that would most quickly falsify it.
Max ~1,200 words. Write it to /tmp/p7/council/<your_task_name>.md, then message /root with the path and a 3-line summary.
