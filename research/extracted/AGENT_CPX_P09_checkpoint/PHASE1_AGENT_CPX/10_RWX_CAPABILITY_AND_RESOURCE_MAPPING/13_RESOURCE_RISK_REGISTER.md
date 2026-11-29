# 13 — Resource Risk Register (P04)

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. These risks are also appended to `06_RISK_REGISTER/RISKS.md` as R-22…R-31.

| ID | Risk | Likelihood | Impact | Mitigation | Owner | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| R-22 | A listed skill, harness or model is **not actually available** on the team Mac or account | Medium | lost setup time | 06 verification steps in the first 30 min; plain git + scripts fallback | A1 | none verified on the Mac (05 §B) |
| R-23 | **Supply-chain risk:** `npx …@latest` / `curl | bash` installers run unreviewed code with dev credentials | Medium | secrets leak, tampered repo | pin versions; install only the 2 ACTIVATE + needed ADAPT items; never on the machine holding the final submission token without review | S-075 ("Tools represent arbitrary code execution") |
| R-24 | **Telemetry / data exposure** of strategy before the deadline | Low–Medium | edge loss (R-18) | reject Claude-Mem (telemetry on by default); no third-party memory services | A1 | S-054 |
| R-25 | **Emulated timings mistaken for scorer timings** | Medium | wrong CPU trade-offs | D-23: CPU only from native x86 (CI); Mac = correctness | A5 | S-079, S-080 |
| R-26 | **arm64 vs amd64 label disagreement** (native wheels: duckdb/numpy/pandas) | Low–Medium | corrupted evaluation corpus | E-P4-8: re-label a 10 % sample on x86; fall back to x86-only labelling | A6 | INFERENCE |
| R-27 | **Graphify INFERRED edges leak into product maps** | Low | unexplainable map → compliance and accuracy risk | C-13: builder imports only stdlib; G9 never an input | A2/A3 | E-P4-2 (2,632 INFERRED edges) |
| R-28 | **Parallel agents conflict** (same file edits, divergent schemas) | Medium | lost hours | path ownership + PreToolUse deny + worktrees + frozen interfaces at N2 (04) | A1 | S-076, S-077 |
| R-29 | **Review theatre:** council/review produces opinions without measurable change | Medium | time sink | findings count only if they change a test or a rule (01 §1); otherwise reduce to G3 only | A1/A2 | V2 rule |
| R-30 | **Harness churn:** breaking changes mid-build | Low (primary) / High (DSH) | broken loop | freeze harness version at start; DSH rejected | A1 | S-071 |
| R-31 | **Labelling compute exceeds the window** (200 mutants × ~103 s CPU) | Medium | smaller corpus → weaker zero-miss evidence | prioritise rare kinds; xdist; measure in hour 1; stratify sample | A6 | 09 (ESTIMATE) |

Existing risks re-checked: R-04 (emulated timing, P01) is now concretised by R-25. R-18 (public-repo exposure) applies to CI too: use a private repo until the publish time.
