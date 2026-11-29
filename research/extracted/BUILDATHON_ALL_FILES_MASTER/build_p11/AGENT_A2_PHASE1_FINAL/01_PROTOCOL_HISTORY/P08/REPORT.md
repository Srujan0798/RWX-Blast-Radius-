# P08 — Integrated RWX System Architecture & Engineering Blueprint

STATUS: COMPLETED | DATE: 2026-11-21 | Canonical: 08_INTEGRATED_SYSTEM_DESIGN/

P08 resolved the P07 candidates into PRIMARY = INTEGRAL (Bulwark union core) and BACKUP =
SENTINEL+PIVOT (18_PRIMARY_AND_BACKUP_ARCHITECTURE.md, with per-candidate disposition:
retained / removed / simplified / added / justification / rejecting experiment; families
A-J of the protocol's algorithm list all retained, one downgraded — runtime-context
pruning). It froze the engineering blueprint: 14-ADR decision register (01_), system
context (02_), component architecture Layer A build pipeline B1-B9 + Layer B runtime
M1-M10 (03_), build-time pipeline with the 8-artifact register A1-A8 (04_), runtime
execution pipeline — single process, determinism architecture (05_), data-flow diagram
with audit-trail provenance (06_), 10 module interface contracts (07_), data-structure
register DS-1..DS-11 — bitsets + columnar binary, no DB/graph framework (08_),
consolidated selection algorithm, 8 stages + LANCE flag + backup variant (09_), graph
architecture — 6 structures, cycle-safe (10_), scheduling design with kit anchors (11_),
scoring/performance budget — CPU <= 10 s target, artifacts <= 11 MB (12_), 12-row failure
matrix + fallback ladder (13_), compliance & security mapping (14_), product directory
tree (15_), AG-1..AG-7 ownership matrix CORE1-7/F8-F9 (16_), 24-task implementation DAG
(17_), Phase 2 integration blueprint T0-T6 x E-00..E-20 (19_), unresolved engineering
decisions UED-01..14 (20_).
