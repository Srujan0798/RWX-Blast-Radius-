# 18 — PRIMARY AND BACKUP ARCHITECTURE

P08 FILE 18 | AGENT A1 | 2026-11-21 | Protocol §6: the resolved designs. Per-candidate disposition
(retained / removed / simplified / added / justification / rejecting experiment) for every P07 design
and every §6 algorithm family (A–J). Non-claim honored: neither design is benchmark-validated.

## 1. PRIMARY — INTEGRAL (BULWARK core) [DECISION + HYPOTHESIS layers]

**Composition**: L1 coverage-hash ∪ L1b function refinement (inside selected files, advisory) ∪ L2
name-graph reachability (Visible-scoped, string-literal edges, never-prune classes) ∪ L2b import
backstop + import-failure insurance ∪ L1f fixtures ∪ L3 trigger tiers ∪ R-rules → AEGIS tier union →
calibrated empty-plan gate → M8 exact scheduling → fail-safe emitter.

**Retained from P07**: BULWARK union semantics (06_/D1); NAMER static core (05_); AEGIS tiers + gate
(07_); PIVOT exact scheduling (08_); THRIFT budget (09_); P07 additions AD-11/AD-09.
**Removed**: runtime probes, modified xdist, any runtime evidence capture (contract+CPU).
**Simplified**: SCRYER folded into M3 (no separate AST stack); two hybrid variants collapsed to one
union core with LANCE as a flag; symbol graph = A2 view, not a second system.
**Added (P08)**: module decomposition M1–M10 with frozen contracts; artifact integrity/defensive
mode; audit-trail requirement; chaos-tested fallback ladder; packaging checks.
**Justification**: scorecard top (7.95); every score term attacked (12_ §2); audit story coherent (14_).
**Rejecting experiment**: E-12 (< 15% skipping → L2 demotion), E-14 (any corpus miss → demote the
failing layer), E-16 (> 20 s CPU → artifact downgrade), E-17 (kind miss → tier boundary fix or demote).

## 2. Candidate-by-candidate disposition (protocol §6 required fields)

| Candidate | Retained | Removed | Simplified | Added | Why | Rejecting experiment |
| --- | --- | --- | --- | --- | --- | --- |
| SENTINEL | whole design | — | — | — | backup + layers | none (survives as backup by design) |
| SCRYER | changed-symbol analysis → M3/A2 | standalone selector role | merged into one extraction pass | structural flag | symbol lookup alone is unsafe (safety 4/10) | E-17 symbol-attributed miss |
| NAMER | static core → L2 | runtime probes, NEM runtime pruning | weakened context gates | string-literal edges | reachability without call graphs (RESEARCH-SUPPORTED) | E-12 < 15% skipping |
| BULWARK | union core | — | — | audit trail | safety composition | E-14 miss on any layer → layer demotion |
| LANCE | gated intersection | default-ON status | single flag | — | precision upside, blind-spot risk | E-14/E-17 imperfect → stays OFF |
| AEGIS | tier policy + gate | — | 4 R-rules when gate disabled | provenance-bound θ0 | calibrated conservatism | E-08 failure → gate OFF permanent |
| PIVOT | exact scheduler | — | best-of-3 may collapse to LPT (E-15) | — | exact arithmetic on known durations | E-15 gap > 0.5 s → bounded BnB upgrade |
| INTEGRAL | becomes primary | — | — | module decomposition | composition beats parts (12_ §2) | E-18 non-monotone rung → demote rung |

## 3. BACKUP — SENTINEL + PIVOT [DECISION]

**Composition**: the three enumerated permitted maps (coverage reverse, import reverse closure, fixture
map) + content-hash compare (subset of A6) → union selection + conservative expansion (config → SUITE;
unparseable → SUITE; docs → analysis-derived empty via the same gate class but default OFF → defensive
floor) + M8 exact scheduling. No name graph, no function refinement, no LANCE, no gate.
**Justification**: deployable in ~1–2 dev-days; audit-trivial; miss-resistant on sample replay;
file-oracle-scale economics (~342 s/40 est., labeled); satisfies the D-016 earliness ladder while
INTEGRAL is gated.
**Removed vs primary**: L1b, L2 (graph), gate calibration, LANCE — each removal documented as a
deliberate precision forfeiture (~216 s/40-class gap, 13_/01 §6.2).
**Rejecting experiment**: none intended — it is the fallback of record; E-13 efficiency measurement
documents its real replay cost.

## 4. §6 algorithm families A–J → final disposition

A conservative file-level: RETAINED (Stage 1/4, backup core) · B import dependency: RETAINED (L2b) ·
C AST changed-symbol: RETAINED (M3/A6) · D NameRTS name deps: RETAINED (L2, static core only) ·
E baseline coverage: RETAINED (L1, authoritative) · F fixture analysis: RETAINED (L1f) ·
G graph reachability: RETAINED (reverse BFS; precomputed closures) ·
H context-aware pruning: RETAINED IN WEAKENED BUILD-TIME FORM (Visible scoping; runtime-context
pruning REJECTED — needs runtime evidence we cannot capture within contract) ·
I risk-based fallback: RETAINED (M7 + AD-12 ladder) · J score-aware scheduling: RETAINED (M8, AD-08).
No family dropped; two downgraded with reasons (H).
