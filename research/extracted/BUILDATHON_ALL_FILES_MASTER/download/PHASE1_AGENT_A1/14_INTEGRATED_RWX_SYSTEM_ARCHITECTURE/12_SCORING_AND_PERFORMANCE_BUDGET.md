# 12 — SCORING AND PERFORMANCE BUDGET

P08 FILE 12 | AGENT A1 | 2026-11-21 | Protocol §7/§8: the official scoring function integrated into
the design; an explicit performance-budget allocation (not unsupported exact estimates). Official
semantics VERIFIED (S005/S047); all per-batch scales carry H-B1 (40 practice / ~60 final commits).

## 1. Score decomposition and owning module

| Score term | Definition | Owning design |
| --- | --- | --- |
| busiest worker load | max_w Σ d(n) | M5–M7 (what is selected) + M8 (packing) |
| worker fee | 2,000 ms × W | M8 exact-W (AD-08) |
| miss penalty | +300,000 ms per offending commit | M5–M7 conservatism + M7 rules (AD-01/09/11/12) |
| CPU | user+sys µs, all processes, start→exit; build free | Layer A split (AD-04) + THRIFT (AD-05/06/07) + M10 |
| validity | all 3 runs valid; middle counts | M9 contract + M10 fail-safe (AD-12) |

## 2. Cross-module trade-off matrix (protocol §7: explicit, none optimized in isolation)

| Decision | helps | hurts | resolution |
| --- | --- | --- | --- |
| Deeper impact analysis (L2) | precision → fewer test-seconds | CPU (BFS) + risk if unsound | build-time graph; runtime lookup-only; corpus gate |
| More conservative selection (union) | miss risk ↓ | selected seconds ↑ | priced: 1 miss = 23.8 optimizer-file commits |
| More workers | makespan ↓ | fee ↑ (2 s each) | M8 exact-W; W=8 vs W=4 on full suite = +8 s |
| Intra-file refinement (L1b/LANCE) | heavy-file seconds ↓↓ | unsoundness → 300 s | insurance rule (AD-11) + corpus gates (AD-10) |
| Empty plans | cost → 0 | miss → 300 s | calibrated gate (AD-09), θ0 with 2× safety factor |
| Richer artifacts | runtime precision ↑ | build time (free) + repo size (≤20 MB) | ≤ ~11 MB budget; drop-ladder (AD-05) |
| Fail-safe to SUITE | validity guaranteed | +36.8 s per affected commit | priced insurance; rare by design |

## 3. Performance budget allocation (protocol §8; TECHNICAL INFERENCE — E-16/E-19 verify)

| Budget line | Allocation | Basis |
| --- | --- | --- |
| Runtime CPU total | ≤ 10 s target / 20 s hard (per ~60-commit batch) | vs simulated 150–300 s class; 1:1 charging |
| Startup (M1 load) | ≤ 1.5 s | artifact ≤ 11 MB columnar |
| Per-commit parse+analyze | ≤ 0.25 s avg (≤ 4 s batch) | 05_ step costs |
| Scheduling | ≤ 0.2 s batch | integer ops |
| Emit + flush | ≤ 0.1 s | single buffer |
| Wall-clock | ≤ 3.6 min practice / ≤ 4.5 min final (≥20% margin) | official limits; E-19 gate |
| Memory RSS | ≤ 200 MB est. | 4 GB envelope; 08_ §3 |
| Artifacts | ≤ ~11 MB of 20 MB repo cap | 04_ register |
| stdout | ≤ 0.5 MB worst case (cap 2 MB) | 06_ §2 |
| /tmp scratch | ≤ few KB (cap 64 MB) | 09_ §2 |
| Processes | 1 (limit 256) | 05_ §4 |

## 4. Environment-fidelity rules (protocol §8: no MacBook-benchmark extrapolation)

1. Dev box = Apple Silicon; scorer = linux/amd64 → all absolute numbers come from the official
   container flags (Docker `--platform linux/amd64`, CI x64), never from local timings (R-004).
2. Local numbers are smoke signals only; BENCHMARK_LEDGER records container-run numbers with provenance.
3. Budgets above are ALLOCATIONS with measurement hooks (E-16 CPU attribution, E-19 wall), not claims.
4. The 3-run middle requires byte-identical valid runs — determinism is a performance requirement
   (05_ §3), not a style preference.

## 5. Budget guard rails (enforced in code)

- Startup assertion: artifact load > 3 s → stderr warning + defensive evaluation of `--artifact-mode`
  downgrade (AD-05 ladder).
- Per-batch CPU telemetry to stderr (not stdout) at exit; E-16 consumes it.
- stdout size assertion before flush (M9).
- Any budget breach in replay = gate failure (g3/g4), never a silent acceptance.
