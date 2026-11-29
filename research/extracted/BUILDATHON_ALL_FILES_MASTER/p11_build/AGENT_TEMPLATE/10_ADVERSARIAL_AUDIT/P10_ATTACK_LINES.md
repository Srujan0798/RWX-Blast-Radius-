# P10 ATTACK LINES — RED-TEAM REGISTER (RECOVERED IN FULL)

**Recovered:** the complete P10 dossier (17 files) is preserved verbatim in this archive at
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/16_RWX_ADVERSARIAL_AND_RED_TEAM/` — executive summary,
ten attack files, FMEA register (48 rows × 14 columns), adversarial experiments (E-120..E-155),
primary-vs-backup challenge, council disagreement register (XD-01..12), corrections
(COR-01..12) and the final verdict. The earlier "≥2 lines unrecoverable" gap is CLOSED. This
file is the P11-layer map; the originals are authoritative.

## Honesty framing (inherited from the original)

ZERO VERIFIED FAILURE entries exist — Phase 1 executed no experiments and no implementation;
every finding is a mechanism analysis or desk arithmetic with a mandatory validation
experiment. The red-team lanes are independent investigation charters within the dossier
operation, not claims of seven independent model instantiations (council sessions with
independent model drafts remain the Phase 2 mechanism, original D-030).

## The ten lanes (Stage A) and headline conclusions

| Lane | Charter | Top conclusion |
| --- | --- | --- |
| Compliance/contract (01_) | 19-rule contract reconstruction | 0 spec violations; **2 contract hazards elevated to corrections** (missing_commit directory enumeration COR-05; number-keying vs renumbering COR-06); gray zones G-1..G-3, UQ-23/24 |
| Missed tests (02_) | 24 mechanisms FN-01..24 | safety wall = union + insurance + closure + config→SUITE; empty-plan gate is the only component that can miss without an exception |
| Static analysis (03_) | parsing/binding/runtime tables | static core sound only as over-approximation inside a union; NameRTS numbers not transferable to sqlglot's string-registry idioms |
| Graphs (04_) | GF-01..13 | per-layer indexes + union at selection; no merged graph; no runtime traversal |
| Coverage (05_) | proves/does-not-prove matrix | coverage and import layers are complements; completeness assertion (COR-07) is the difference between authority and holes |
| Scoring math (06_) | independent reconstruction | **two mathematical specification errors corrected**: LPT-exactness (COR-02) and θ0 derivation (COR-03); anchors otherwise confirmed |
| Generalization (07_) | GS-01..16, LG-1/2/3 | claim only structural superset laws, never outcome prediction; residuals documented |
| Runtime (08_) | RC-01..15, WC-1..5 | budgets/thresholds/ladders; measurement obligations |
| Agentic system (09_) | AF-01..12 | minimum effective system; Mode-7 wall (nothing agentic in the image); council ≤2 sessions (COR-10) |
| License (10_) | per-source table | zero-vendoring reaffirmed; MIT conformance; attribution obligations (COR-12) |

## Stage B (council)

- Cross-challenge compliance: every lane challenged ≥2 conclusions of another lane, ≥1
  architectural assumption, ≥1 safety/compliance claim. **No majority voting** — official-rule
  or reproducible-arithmetic arguments outrank consensus.
- Disagreements XD-01..12: **7 resolved, 4 unresolved (with paths), 1 hardened** (see
  `13_DECISIONS_AND_RISKS/DISAGREEMENTS.md` and the original register).

## Outcome

- Surviving architecture: **INTEGRAL (Bulwark union core) as modified by COR-01..COR-12**
  (see `07_.../PRIMARY_ARCHITECTURE.md`).
- Backup: **SENTINEL+PIVOT, shipping-first, last-green revert target**.
- FMEA: 48-row register (original `11_FMEA_REGISTER.csv`, authoritative; P11-layer view in
  `13_DECISIONS_AND_RISKS/FMEA.csv`).
