# 11 — ARCHITECTURE SCORECARD (COMPARISON MATRIX)

P07 FILE 11 | AGENT A1 | 2026-11-21 | Protocol §12 (refined): weighted 1–10 scoring with evidence and
confidence per score. Protocol §10 (first list): 11-criterion unweighted matrix with reasons. These are
ENGINEERING JUDGMENTS for architecture selection — not benchmark results; no fabricated win
probabilities anywhere.

---

## 1. Weighted scorecard (refined §12 weights)

Weights: failure-detection safety 30% · expected reduction in simulated test execution 25% · runtime
and CPU efficiency 15% · generalization to unseen changes 15% · implementation feasibility 10% ·
auditability and compliance 5%.

| Candidate | Safety (30%) | Reduction (25%) | CPU (15%) | General. (15%) | Feasib. (10%) | Audit (5%) | **Weighted** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **INTEGRAL — BULWARK core** | 9 | 8 | 8 | 8 | 5 | 7 | **7.95** |
| AEGIS (tier policy over full evidence) | 9 | 8 | 8 | 7 | 6 | 7 | **7.90** |
| BULWARK (union hybrid, selection only) | 9 | 6 | 9 | 8 | 6 | 8 | **7.75** |
| SENTINEL (+ PIVOT in practice) | 8 | 5 | 10 | 7 | 9 | 10 | **7.60** |
| PIVOT (standalone scheduler) | 5 | 6 | 10 | 10 | 10 | 10 | **7.50** |
| INTEGRAL — LANCE variant | 7 | 9 | 8 | 7 | 4 | 6 | **7.30** |
| LANCE (selective hybrid, selection only) | 6 | 9 | 8 | 6 | 5 | 6 | **6.95** |
| NAMER (name-graph, standalone) | 6 | 7 | 8 | 6 | 5 | 6 | **6.45** |
| SCRYER (symbol-level, standalone) | 4 | 7 | 8 | 5 | 6 | 7 | **5.85** |

### Score rationale (evidence and confidence per row; C = confidence H/M/L)

- **INTEGRAL-BULWARK 9/8/8/8/5/7** — Safety 9: union of behavioral + structural + topological + dynamic
  evidence, whole-file import insurance, trigger supersets (M — E-14/E-18 pending). Reduction 8: intra-file
  refinement attacks the ~216 s/40-commit file-granularity gap (M — E-13). CPU 8: build-heavy design,
  runtime is lookups (M — E-16). Generalization 8: artifacts are patch-independent (M). Feasibility 5:
  largest build, ~5–8 dev-days, most components (M). Audit 7: compliant artifacts, more derivation chain
  to document (M).
- **AEGIS 9/8/8/7/6/7** — the policy layer formalizing tiers + gate over the same evidence; feasibility 6
  (policy is cheaper than the graph it rides on); safety 9 conditional on E-08 calibration.
- **BULWARK 9/6/9/8/6/8** — selection-only union; reduction 6 because file-granularity union forfeits
  intra-file savings (VERIFIED gap, H confidence); CPU 9 (pure lookups).
- **SENTINEL 8/5/10/7/9/10** — safety 8: union + fallbacks but no graph backstop for escape (M);
  reduction 5: file granularity, VERIFIED ~342 s/40 estimate; feasibility/audit 9–10: three sanctioned
  maps, trivially auditable (H).
- **PIVOT 5/6/10/10/10/10** — standalone safety 5 is "neutral" (it never causes or prevents misses);
  reduction 6: VERIFIED 8 s/commit on full-suite-shaped loads, ~0 on tiny selections (H);
  generalization 10: exact arithmetic on given durations (H).
- **INTEGRAL-LANCE 7/9/8/7/4/6** — reduction 9 (best case; VERIFIED upper bound = oracle-shaped
  selections), safety 7 NOT 9: two-signal rule has correlated-blind-spot exposure; feasibility 4 (two
  modes to maintain); admissible only corpus-gated.
- **LANCE 6/9/8/6/5/6**, **NAMER 6/7/8/6/5/6**, **SCRYER 4/7/8/5/6/7** — standalone refinement stages:
  their safety scores reflect dynamic-Python incompleteness (SCRYER worst: symbol-level lookup without
  behavioral anchoring is the classic escape profile). Their real role is inside INTEGRAL.

## 2. Unweighted 11-criterion matrix (first list §10; 1–10, reasons keyed below)

| Candidate | Safety | Precision | CPU | Memory | Build | Runtime | Simplicity | Compliance | General. | Maintain. | Scoring potential |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SENTINEL | 8 | 4 | 10 | 10 | 9 | 10 | 10 | 10 | 7 | 9 | 5 |
| SCRYER | 4 | 7 | 8 | 8 | 7 | 8 | 6 | 8 | 5 | 6 | 6 |
| NAMER | 6 | 8 | 8 | 7 | 6 | 8 | 4 | 8 | 6 | 5 | 7 |
| BULWARK | 9 | 5 | 9 | 8 | 6 | 9 | 6 | 9 | 8 | 6 | 8 |
| LANCE | 6 | 9 | 8 | 8 | 6 | 9 | 5 | 8 | 6 | 5 | 8 |
| AEGIS | 9 | 6 | 8 | 8 | 6 | 9 | 5 | 9 | 7 | 6 | 8 |
| PIVOT | 5 | 5 | 10 | 10 | 10 | 10 | 9 | 10 | 10 | 9 | 7 |
| INTEGRAL | 9 | 8 | 8 | 7 | 5 | 8 | 3 | 8 | 8 | 5 | 9 |

Reason notes: Precision — SENTINEL file-bound (4); NAMER/LANCE name/function-level (8–9); PIVOT n/a (5
neutral). Build — anything with a labeled run + graph build ≤6; SENTINEL needs one run (9); PIVOT none
(10). Simplicity — INTEGRAL 3 (eight artifacts, seven switches); compliance — all ≥8; SENTINEL/PIVOT 10
(sanctioned maps / pure arithmetic); NAMER/LANCE/INTEGRAL 8 (symbol/name artifacts rest on the broad
"maps built from the pinned commit" reading — 12 §3). Maintainability — graph+policy code is the
bug-surface (4–5); arithmetic is not (9–10). Scoring potential — VERIFIED-anchored: INTEGRAL 9
(attacks every score term), BULWARK/AEGIS/LANCE 8, NAMER 7, PIVOT 7, SCRYER 6, SENTINEL 5.

## 3. How a high-precision architecture loses (protocol-required statement)

A selector with precision 9 that misses ONE failing test on ONE commit scores +300 s on that commit —
worse than 23.8 optimizer-file commits of pure inflation — while its precision savings on other
commits are single-digit seconds. On a 40-commit batch, precision-9/safety-85% expected-value arithmetic:
roughly 6 expected misses × 300 s = 1,800 s of penalties against ~200 s of selection savings. High
precision does not win; **safety-bounded precision wins** — which is why every refinement stage in this
portfolio lives behind a union, an import-insurance rule, a trigger registry, and a corpus gate.

## 4. Reading discipline

Scores 1–10 are ordinal engineering judgments with stated reasons (protocol §10: "Treat scores as
engineering judgments, not benchmark results"). Confidence tags: H = kit-data arithmetic or official
text; M = awaits E-11..E-20. No number in this file is a measured competition result.
