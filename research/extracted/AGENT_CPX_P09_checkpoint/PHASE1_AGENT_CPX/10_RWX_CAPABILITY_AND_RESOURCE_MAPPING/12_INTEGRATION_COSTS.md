# 12 — Integration Costs and Ranking of Additional Capabilities

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. Time left to the cutoff (Sun 22 Nov 16:00 UTC): ≈ 29.2 h. All hours are **ESTIMATES** by me, unless a measurement is named.

## A. Integration cost per adopted resource

| Resource | Setup | Ongoing cost | Footprint | Exit cost | Basis |
| --- | --- | --- | --- | --- | --- |
| Claude Code (primary harness) | 0.5 h (install, 2 subagents, 2 hooks; 06 verification steps) | API usage (team plan; unknown) | CLI | low (plain git fallback) | S-073, S-076, S-077 |
| Second-family reviewer (Codex CLI or API) | 0.3 h | per review | CLI | none | S-074 |
| Karpathy principles → our CLAUDE.md | 0.1 h | 0 | one file | none | S-043 |
| Superpowers (TDD/plan subset) | 0.2 h | some context tokens per session | plugin | uninstall | S-040 |
| Graphify (AST only) | **measured:** install < 1 min in sandbox; graph build ≈ 10 s | 0 | Python tool env + 6.9 MB graph | `uv tool uninstall` | E-P4-2 |
| gstack review pattern / Ponytail review | 0.1 h (copy prompt text) | per review | none | none | S-052, S-044 |
| Diagram Design | 0.3 h, once | 0 | committed SVG | none | S-063 |
| Headroom (optional) | 0.2 h | 0 | pip package | uninstall | S-055 |
| Docker Desktop (Rosetta) on Mac | 0.3 h if not installed | disk ≤ 40 GB cap | VM 10 GB RAM | — | S-078, S-081 |
| GitHub Actions x64 job | 0.5 h (workflow: build, run under limits, time) | minutes quota (UNVERIFIED) | — | — | S-092 |
| Own map builder (import + symbol + fixture) | 2–3 h | — | ≤ 1 MB data | — | E-P4-1 scale |
| Coverage map build | 1–1.5 h code + ≈ 4 min compute per rebuild | — | ≪ 20 MB (HYPOTHESIS) | — | IR-010 |
| Corpus + labeller (E-P3-1) | 3–4 h code + labelling compute (09) | — | outside the product repo | — | 09 |

**Rejected because of cost:** ECC (global config, heavy), BMAD/GSD (process overhead), Understand Anything (LLM tokens per file, non-deterministic), Hermes Agent / DeepSeek Harness (second harness learning curve; DSH breaking changes), Claude-Mem (telemetry, sign-in).

## B. Additional capabilities ranked

Scale: impact on the final score (misses dominate: 300 s each). Cost and time in hours. Evidence = the strongest available class. Risk = what goes wrong if adopted.

| Rank | Capability | Expected score impact | Engineering cost / time | Evidence | Risk | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Mutation testing (offline, held-out corpus)** | Highest: it is the only practical way to measure misses on change kinds absent from practice (D-16) | 3–4 h + labelling compute | Jia & Harman S-087; P03 public use (09/06 §3) | corpus not representative; P4 risk if anything ships (it must not, D-15) | **ADOPT (dev-time)** |
| 2 | **Static program analysis (import closure, entity extraction)** | High: catches import-breaking and uncovered-code edits that coverage misses | 2–3 h | STARTS S-021; E-P4-1 cost | over-selection (seconds) | **ADOPT (product)** |
| 3 | **Adversarial test generation** (reviewer-built counter-patches → corpus) | High: targets the blind spots of our own rules | 1 h per gate | INFERENCE; Luo S-086 (problems are cheapest to catch early) | reviewer time | **ADOPT (dev-time)** |
| 4 | **Benchmark automation** (eval harness + scorer) | High (enabling): every decision needs numbers | 1.5 h (scorer exists: P02, 26 checks) | 08 tools | none | **ADOPT** |
| 5 | **Reproducible environments / deterministic builds** | High (protective): a failed final rebuild or non-deterministic stdout can cost everything | 1 h | S-080, S-082; D-13/D-17 | — | **ADOPT** |
| 6 | **Symbol resolution** (read-site maps, G3) | Medium: seconds saved at 0 misses on constant/attribute edits | 2 h | HyRTS S-016 (granularity); O-4 | unsound name resolution → misses; mitigated by import-level fallback | **ADOPT if E-P4-4 passes** |
| 7 | **Differential testing** (candidate vs candidate vs run-all) | Medium (enabling) | 0.5 h on top of #4 | McKeeman S-090 | — | **ADOPT** |
| 8 | **Property-based testing** (packer, parser) | Medium: prevents packer and parse bugs that would be systematic misses | 1 h (hand-rolled generators; no Hypothesis dependency in the product) | Claessen & Hughes S-089 | — | **ADOPT (dev-time tests)** |
| 9 | **Regression tracking** (results per candidate in git) | Medium (process): prevents silently shipping a worse candidate | 0.3 h | Foundation 8 | — | **ADOPT** |
| 10 | **Structured logging** (JSON lines to stderr in eval; none in product) | Low–medium: faster triage | 0.3 h | — | stdout pollution if misrouted (C-10) | **ADOPT (dev only)** |
| 11 | **Profiling** (selector CPU on native x86) | Low: CPU is small next to test seconds | 0.5 h | 08/07 cpu_floor | measuring on emulation (R-25) | **ADOPT late** (after correctness) |
| 12 | **Program slicing** (true data-flow slices) | Low to negative within the window | 6 h+ | Weiser S-085: minimal slices undecidable; approximations only | unsound slices → misses | **REJECT** (G3 is the cheap approximation) |

## C. Totals (ESTIMATE)
Adopted engineering ≈ 16–20 h of agent work across 7 agents. On the 04 parallel plan this is ≈ 8–10 h on the critical path. That leaves ≈ 19 h for iteration, practice measurements and the early final pick (D-12, O-5), assuming the parallelism hypothesis holds. That is measured in Phase 2 (01 §2).
