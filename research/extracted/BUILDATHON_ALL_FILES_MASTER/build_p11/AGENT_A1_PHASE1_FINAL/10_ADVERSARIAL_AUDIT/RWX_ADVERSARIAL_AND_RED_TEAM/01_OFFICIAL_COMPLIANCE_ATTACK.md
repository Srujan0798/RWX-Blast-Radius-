# 00 — OFFICIAL COMPLIANCE ATTACK

P10 FILE 01 | RED-TEAM LANE RT-AG7 (contract & runtime audit) | 2026-11-21
Protocol P10 §3. Method: the official contract is reconstructed ONLY from archived official
artifacts (S002 track page, S005 kit_SCORING.md, S009 kit README; re-verified S047 — no
changes), then every P08/P07 architectural component is interrogated against it with the
eight protocol questions. No general research technique is assumed legal. Evidence classes
per P10 §19. Cross-refs: 08_RWX_OFFICIAL_INTELLIGENCE/03_04_06_07_, 13_/12_, 14_/14_.

---

## 1. Verdict up front

No SPECIFICATION VIOLATION was found in the architecture as specified: no component maps a
patch or an edit kind to failing-test numbers; all runtime artifacts derive from the pin and
sanctioned build-time runs; runtime mounts patches + tests.json only. Two contract-correctness
hazards were nonetheless elevated to REQUIRED CORRECTIONS (missing_commit enumeration,
test-number keying), one calibration gray zone remains the top residual compliance unknown
(UQ-23), and one UNKNOWN in the official spec (added-test files at final) is documented.

## 2. The reconstructed official contract (VERIFIED FACT — S005 verbatim, kit_SCORING.md)

| # | Contract rule (S005 semantics) | Rejects / effect |
| --- | --- | --- |
| R1 | stdout = UTF-8 lines split on `\n`; trailing empty piece ignored; BOM NOT removed | `not_json` on line 1 if BOM; `not_utf8` voids run |
| R2 | each line = JSON object with EXACTLY two keys `commit`, `workers` | `wrong_shape` (extra keys included) |
| R3 | `commit` must be an id present in `/data/commits` | `unknown_commit` |
| R4 | no earlier line with same `commit` | `repeated_commit` |
| R5 | `workers` = list of lists of whole numbers (3.0 counts; `true`/`"3"`/`3.5` do not) | `wrong_shape` |
| R6 | every number must be a test number in `/data/tests.json` | `unknown_test` |
| R7 | no number twice in a line (same or across workers) | `repeated_test` |
| R8 | ≤ 8 workers AFTER empty workers dropped | `too_many_workers` |
| R9 | EVERY commit in `/data/commits` must have a line | `missing_commit` (voids run) |
| R10 | no `NaN`/`Infinity` in JSON | `not_json` |
| R11 | duration = `round(seconds*1000)` ms integer arithmetic; worker load = sum; cost = max load + 2,000 ms × non-empty workers; empty plan cost 0 | score |
| R12 | miss = commit with ≥ 1 failing test in none of its workers; +300 s each; commit's own cost still counts | score |
| R13 | total = Σ commit costs + misses + container CPU (user+sys, every process, start→exit); build NOT charged | score |
| R14 | image runs 3×, ALL valid; score = middle total, floor((µs+50000)/100000)/10; lower wins; equal → earlier first | score |
| R15 | stdout ≤ 2 MB (S009/S002); /tmp 64 MB; read-only disk; user nobody; ≤ 256 processes; no network at runtime; 2 CPU / 4 GB; 3 min practice / 4.5 min final | validity/runtime |
| R16 | no patch→tests or kind→tests tables; pin-derived maps (coverage, imports, fixtures) allowed; build may run sqlglot tests for maps; top entries read/compared | DQ |
| R17 | build downloads only from public registries + GitHub fixed tag + sqlglot @ pin; nothing team-controlled (final rebuilds every image) | DQ |
| R18 | one team per person; repo public with all submitted commits until results published; same repo/commit/archive as another team = DQ (later one) | DQ |
| R19 | MIT release of competition work; public, reproducible | DQ/process |

## 3. Component × rule compliance matrix (protocol eight questions per component)

Columns: P=permitted? Q=required? B=build-time available? RT=runtime available? N=network?
D=unavailable packages? I=prohibited information? DQ=disqualification risk?

| Component (P08 ref) | P | Q | B | RT | N | D | I | DQ | Verdict / evidence class |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 coverage reverse map | YES (R16 enumerated) | YES | YES | as artifact | no | no | no | low | COMPLIANT (VERIFIED) |
| A2 function-range table | YES (pin-derived, §5 boundary) | for L1b | YES | as artifact | no | no | no | low | COMPLIANT w/ audit note (UQ-23) |
| A3 import graph | YES (enumerated) | YES | YES | as artifact | no | no | no | low | COMPLIANT (VERIFIED) |
| A4 fixture map | YES (enumerated) | YES | YES | as artifact | no | no | no | low | COMPLIANT (VERIFIED) |
| A5 name graph + AN[t] + Visible | YES (pin static + sanctioned build run; broad reading) | for L2 | YES | as artifact | no | no | no | MEDIUM (audit reading) | COMPLIANT-LEAN (UNRESOLVED UQ-23; drop-ladder pre-committed, 15_/COR-08) |
| A6 checksums | YES (pin content fingerprints) | for L1b/M3 | YES | as artifact | no | no | no | MEDIUM | as A5 |
| A7 trigger registry | YES (static audit of pin) | for L3 | YES | as artifact | no | no | no | MEDIUM | as A5 |
| A8 calibration θ0 | judgment-call (G-1 gray zone) | for gate | YES (dev corpus) | threshold only | no | no | risk if per-patch | MEDIUM | COMPLIANT only as AGGREGATE threshold w/ provenance; never per-patch values (R16) |
| L1 coverage-hash union | YES | core | — | YES | no | no | no | low | COMPLIANT (VERIFIED) |
| L1b function refinement | YES | differentiator | — | YES | no | no | no | low | COMPLIANT (live computation from patch + pin artifacts) |
| L2 name-graph reachability | YES (static analysis of pin) | precision | — | YES | no | no | no | low | COMPLIANT (RESEARCH-SUPPORTED mechanism) |
| L2b import backstop + insurance | YES | safety | — | YES | no | no | no | low | COMPLIANT (VERIFIED semantics: import failure = all file's tests fail) |
| L1f fixture layer | YES (enumerated) | safety | — | YES | no | no | no | low | COMPLIANT |
| L3 trigger tiers / R-rules | YES if structural+live | safety | — | YES | no | no | RISK only if kind→tests table | MEDIUM | COMPLIANT under D-039 ruling; audit chain documented |
| AEGIS empty-plan gate | YES (aggregate threshold) | economics | calibrated dev-time | YES | no | no | RISK if answer-derived per-patch | MEDIUM | CORRECTION COR-03 (θ0 re-derivation); boundary G-1 |
| M8 exact scheduler | YES (pure arithmetic) | required | — | YES | no | no | no | low | COMPLIANT; exactness claim CORRECTED (06_ §4) |
| M9 emitter / M10 guard | YES | required | — | YES | no | no | no | low | COMPLIANT; two hazards → COR-05/COR-06 |
| Runtime test execution | permitted but charged (R13) | NO | — | — | no | no | no | low | REJECTED by design (CPU + wall + flakiness; 13_/05 §5) — NOT a violation, a rejection |
| Runtime network / subprocesses | prohibited/unneeded | no | — | — | YES→no | no | no | high if used | COMPLIANT (single process, no network) |
| B1–B9 build pipeline | YES (R17 paths only) | required | YES | — | PyPI+GitHub fixed tag+pin only | requirements.lock | no | MEDIUM | COMPLIANT (VERIFIED registry discipline) |

## 4. Specification-violation hunt (P10 §3 targets)

| Hunt area | Finding | Class |
| --- | --- | --- |
| Input contract (patch + tests.json mounts) | M1 loads live tests.json and enumerates /data/commits — correct; ids are opaque (e.g. `k7q2`) and must never be parsed structurally | RESOLVED by design |
| Output contract | M9 emits ints (R5), dedupes (R7), caps ≤8 non-empty (R8); exactly-two-keys enforced — no debug fields may EVER reach stdout (stderr only) | RESOLVED by design; verified by E-27/E-108 |
| missing_commit (R9) | HAZARD: a crash before M2 parses a commit must still yield a line for that commit. Correct semantics: M1 enumerates the DIRECTORY first; the fail-safe plan is emitted per enumerated file, not per successfully parsed commit | HIGH-CONFIDENCE RISK → COR-05 |
| unknown_test (R6) | HAZARD: artifacts keyed by test NUMBER silently corrupt if the final tests.json renumbers/extends; DS-1 is number-indexed. Every emitted number must be validated against the LIVE tests.json at load; maps must join by test ID string at runtime | HIGH-CONFIDENCE RISK → COR-06 |
| skipped tests | They "cannot fail and have no number" — they must never appear in plans and never be keyed by number in maps | RESOLVED (M1 keeps skipped_ids; validator asserts) |
| Worker constraints | Empty workers dropped before counting → emitting padded empties is legal but useless; hard cap 8 non-empty in M8 | RESOLVED |
| Runtime limits (R15) | single process, no network, buffered stdout ≤ 0.5 MB worst case, KB /tmp scratch — fits; measured at E-79..E-85 | ALLOCATIONS (not measurements) |
| Build restrictions (R17) | requirements.lock pinned exact; sqlglot cloned at pin; no team-controlled URLs | RESOLVED |
| Filesystem/user/process | read-only disk, user nobody, ≤256 processes — single-process design trivially inside | RESOLVED |
| Public repo / licensing (R18/R19) | MIT release, zero vendoring (D-028), no duplicate-repo risk — process checklist | PROCESS-COMPLIANT |
| Prohibited information | answers.json never mounted at runtime (kit packs patches + tests.json only — structurally impossible to consult) | VERIFIED (S005 §Inputs) |
| Added test files at final | UNKNOWN: if a final patch ADDS a test file, its tests are not in tests.json (no numbers) → cannot be selected or missed by the scorer's number space; official docs do not state how collection-overflow is handled. Conservative posture: ignore unlisted tests; treat test-file-touching patches via R-rules (widen affected file's whole file + importers) | UNKNOWN → logged, no fabricated handling |

## 5. Gray-zone adjudications requested from the orchestrator (updates to 08_/06 §7 and UQ-23/24)

| Zone | P10 red-team position | Recommendation |
| --- | --- | --- |
| G-1 sample-answer-derived tuning | θ0 is an aggregate scalar with provenance — permitted posture; BUT its DERIVATION (COR-03) must come from plan economics, not answer statistics | Adopt COR-03; document derivation chain |
| G-2 live structural categories ("touches fixture file") | still read as permitted (live computation over pin maps; the ban targets precomputed lookups); keep categories few, structural, explainable | Maintain D-039 ruling; audit chain per rule |
| G-3 pin-derived caching in image | permitted (is exactly "maps built from the pinned commit") | No change |
| UQ-23 non-enumerated artifacts A5/A6/A7 | derivation chains documented; broad reading plausible; residual risk real ("top entries are read") | Pre-commit the drop-ladder (COR-08): if any audit doubt at final build → ship three-enumerated-maps + arithmetic layers configuration |
| UQ-24 practice-submission forensics | one instrumented practice run (E-20) remains the cheapest confirmation of H-B1 | Keep P1 priority |

## 6. Disqualification-vector recheck (P10 §3 "creates a disqualification risk?")

| Vector | Architecture exposure | Residual risk |
| --- | --- | --- |
| Patch/kind→tests table | none in design; grep-clean rule E-91 + provenance chains | LOW (audit-dependent) |
| Answer leakage into artifacts | runtime mount impossible; dev-only calibration as aggregate threshold | LOW |
| Duplicate repo/commit/archive | governance + submission checklist (14_/14_) | LOW (process) |
| License contamination | zero-vendoring (D-028); 10_ audits every external implementation | LOW |
| Invalid run (any of R1–R10) | emitter contract + fail-safe + local scorer parity battery (E-21, E-27..E-34) | MEDIUM until E-27 battery passes — the single highest remaining DQ-adjacent exposure is a contract bug, not an analysis bug |
| Non-public repo / scrubbed history | governance | LOW |

## 7. Lane verdict

The compliance architecture is sound in principle and clean in its derivation chains; the
residual compliance exposure is concentrated in (a) two concrete emitter/keying hazards
(elevated to COR-05/COR-06), (b) the unresolved audit reading of non-enumerated artifacts
(UQ-23, drop-ladder pre-committed), and (c) one genuinely unknown official behavior
(added-test files at final). Nothing in the design requires network, prohibited packages, or
prohibited information at runtime; nothing maps patches or edit kinds to failing tests.

STATUS: RT-AG7 independent review COMPLETE. All claims carry the classes above; nothing is
described as reproduced (no experiment has been executed in Phase 1).
