# 11 — ADVERSARIAL TEST CATALOGUE (VALIDATION STAGE K)

PROTOCOL: P09 | STAGE: K — Adversarial failure injection | OWNER: AG-7 (validator) + AG-2 (fallback ladder)
STATUS: PLANNED. Twenty cases. For each: failure mechanism, expected system behavior,
correct fallback, expected acceptance test, compliance implication. Nothing is assumed
handled until its experiment passes (P09 §14 mandate). Cases integrate the P08 chaos
fixtures F1–F11 and the D-048 failure architecture (internal error ≠ analytic
uncertainty; fail-safe = legal plan always).

---

## 1. Catalogue

| ID | Case | Failure mechanism | Expected system behavior | Correct fallback | Acceptance test (experiment) | Compliance implication |
| --- | --- | --- | --- | --- | --- | --- |
| ADV-01 | Malformed diff (truncated hunk) | M2 parser raises | uncertainty path, audit reason on stderr | widen to file/module tier | E-100 (F1) | conservative widening only from allowed artifacts |
| ADV-02 | Empty commit (0-byte patch) | no change detected | minimal legal plan, audit line | risk-tier decision (never silent) | E-100 (F2) | plan always legal |
| ADV-03 | File renamed across modules | rename headers only | rename parsed as delete+add | importer closure union | E-101 (F3) | no name-based guessing of tests |
| ADV-04 | Deleted function | symbol disappears from pin state | deletion closure via A2/A5 | importer/test closure widening | E-101 (F4) | artifacts from pin only |
| ADV-05 | Shared variable modified | module-global mutation | name-use edges fire | widen to all importers of the name | E-102 (F5) | — |
| ADV-06 | Import changed (new dependency) | import graph lacks new edge | import-failure insurance rule fires | module tier of new module | E-102 (F6) | insurance is static, not patch-keyed |
| ADV-07 | Cyclic imports | closure computation loops | cycle-safe closure (P08 graph architecture) | bounded closure + audit | E-103 (F7) | — |
| ADV-08 | Unknown symbol in patch | resolution fails | uncertainty tier expands | conservative widening | E-103 (F8) | never drop silently |
| ADV-09 | Missing coverage entry | test absent from A1 map | treat as uncovered → include on structural grounds | reverse index / file tier | E-104 (F9) | map completeness audited (E-45) |
| ADV-10 | Dynamically resolved attribute | getattr/string dispatch | registry-string edges + trigger | widen to registered owners | E-104 (F10) | — |
| ADV-11 | Unexpected test duration (0 or huge) | cost math distorted | sanitize per M-03/M-04 rules | clamp + audit | E-105 (M battery) | official ms arithmetic preserved |
| ADV-12 | Extremely long-running test (28.8 s class) | makespan domination | scheduler isolates long test on own worker when optimal | k* computation handles tails | E-105 (S6/S9) | — |
| ADV-13 | All tests selected (pathological selector) | plan = full suite | must still be VALID and optimally scheduled | W choice for full suite (k*=4 band) | E-106 | validity > efficiency |
| ADV-14 | No tests selected (empty plan for all commits) | cost 0 but miss risk | gate: empty plan allowed ONLY inside calibrated gate conditions (E-08 lineage θ0) | minimal defensive plan if gate evidence thin | E-106 | no unconditional empty plans |
| ADV-15 | Scheduling imbalance (one worker takes everything) | fee/makespan pathology | scheduler rebalances | best-of generators | E-107 | — |
| ADV-16 | Eight-worker boundary (9th non-empty) | too_many_workers | cap enforcement in M8 | merge smallest workers | E-107 | official ≤ 8 rule honored post-drop |
| ADV-17 | Output serialization failure (non-UTF8 byte, BOM) | stdout corrupted | serializer rejects/normalizes | retry with ASCII-safe path; never emit invalid bytes | E-108 (O battery) | not_utf8 = voided run — prevented |
| ADV-18 | Missing precomputed artifact | A1–A8 file absent/corrupt | integrity check fails at load | defensive mode → module/file tiers → SUITE floor | E-108 (R-03) | defensive mode still fully legal |
| ADV-19 | Memory pressure | RSS approaches cap | streaming/bounded structures | shed caches first (E-68), never shed safety | E-109 (R-04) | within 4 GB always |
| ADV-20 | Runtime timeout approaching | wall deadline | deadline watchdog emits remaining commits with safe plans | partial-quality output beats invalid (voided) run | E-109 (R-02) | watchdog never emits invalid lines |

## 2. Injection harness (Phase 2)

Each ADV case = a fixture directory + an injector script + an expected-behavior spec:
the harness mounts the crafted /data (patches, metadata), runs the image under
OFFICIAL flags, and evaluates output with the E-21-certified scorer + a
case-specific assertion (e.g., ADV-16 asserts validator reports ≤ 8 non-empty
workers; ADV-18 asserts stderr contains the defensive-mode reason and stdout stays
valid). Chaos fixtures F1–F11 (P08) map onto ADV-01/02/08/09/17/18; remaining cases
reuse the same harness.

## 3. Ledger rows E-100..E-109 (all PLANNED)

| ID | Covers | Hypothesis | Acceptance | Failure condition |
| --- | --- | --- | --- | --- |
| E-100 | ADV-01..ADV-02 (parser-level) | parser degrades legally | valid output + audit reason per case | any invalid output |
| E-101 | ADV-03..ADV-04 (structure changes) | rename/delete closures complete | valid output; misses = 0 on labeled variants | miss or invalid |
| E-102 | ADV-05..ADV-06 (dependency edges) | shared/import edges fire | widening logged; misses = 0 | silent drop |
| E-103 | ADV-07..ADV-08 (graph pathologies) | cycle-safe + unknown-symbol tiers | terminates; conservative output | hang or drop |
| E-104 | ADV-09..ADV-10 (artifact gaps) | uncovered/dynamic entries handled | included structurally | omission |
| E-105 | ADV-11..ADV-12 (duration extremes) | cost math robust | clamped values; sane k* | cost pathology |
| E-106 | ADV-13..ADV-14 (selection extremes) | all/none plans legal + gated | valid; empty plans only inside gate conditions | unconditional empty plan |
| E-107 | ADV-15..ADV-16 (scheduling extremes) | rebalance + worker cap | valid plans; ≤ 8 non-empty | cap breach |
| E-108 | ADV-17..ADV-18 (output/artifact integrity) | serializer + defensive mode | valid bytes; defensive reason logged | invalid stdout |
| E-109 | ADV-19..ADV-20 (resource limits) | watchdogs protect validity | valid output within caps | voided run |

## 4. Failure-handling doctrine (binding, from D-048)

INTERNAL errors (bugs, corruption) → stderr trace + fail-safe plan + gate-blocking
counter in replay. ANALYTIC UNCERTAINTY (unknown dependencies, unparseable constructs)
→ ordered conservatism with audit reasons, never silence. Both produce VALID plans;
they differ only in the audit trail. No ADV case may end in an invalid output, a
silent drop, or a prohibited lookup.

STATUS: Stage K PLANNED. All 20 cases specified; none executed.
