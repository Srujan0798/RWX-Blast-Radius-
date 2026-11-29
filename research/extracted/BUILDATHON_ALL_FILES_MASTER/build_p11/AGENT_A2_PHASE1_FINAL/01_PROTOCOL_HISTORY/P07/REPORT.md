# P07 — Winning Technical Hypotheses & Algorithm Architectures

STATUS: COMPLETED (DESIGN ONLY) | DATE: 2026-11-21 | Canonical: 07_WINNING_TECHNICAL_ARCHITECTURE/

P07 formalized the optimization problem (01_, with batch-structure forensics: H-B1
40-commit hypothesis; real-kit economics oracle 94.4 s/40 vs file-oracle 256.5 s/40;
intra-file gap ~= 216 s/40) and produced seven competing architectures plus the
integration candidate: SENTINEL (conservative file-level), SCRYER (changed-symbol AST),
NAMER (name-graph reachability), BULWARK (union-of-evidence), LANCE (gated intersection),
AEGIS (uncertainty tiers + empty-plan gate), PIVOT (exact worker scheduling), THRIFT
(artifact/cost budget), and INTEGRAL (composition). Weighted scorecard (11_):
INTEGRAL 7.95, BULWARK 7.75, SENTINEL+PIVOT as the safe simple configuration.
Pseudocode + data structures (13_), compliance & safety audit (12_), experiment queue
E-11..E-20 (14_), red-team failure register (15_), novel-combination verdicts (17_),
research traceability CSV (18_), algorithm portfolio CSV (19_), Mermaid diagram set
(20_), unresolved questions UQ-18..27 (21_).

Non-claim honored: nothing here is validated performance; every configuration is gated
on E-11..E-20.
