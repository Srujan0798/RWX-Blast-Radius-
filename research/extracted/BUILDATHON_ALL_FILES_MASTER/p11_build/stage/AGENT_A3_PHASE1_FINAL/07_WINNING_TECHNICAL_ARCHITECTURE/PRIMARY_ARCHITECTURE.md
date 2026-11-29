# PRIMARY ARCHITECTURE — "INTEGRAL" (CORRECTED): 15 COMPONENTS A–O

**Status: design-approved, NOT experiment-validated.** This is the P11 re-presentation of the
surviving P10 verdict architecture — **INTEGRAL (Bulwark union core) as modified by
COR-01..COR-12** — with components A–O mapping the original module names (M1–M10, layers
L1/L1b/L2/L2b/L3, AEGIS gate, PIVOT scheduler, THRIFT CPU discipline; canonical detailed
design preserved in `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/13_/14_/16_/`). All kit-data numbers
are VERIFIED ARITHMETIC; every performance expectation remains a HYPOTHESIS until Phase 2
experiments run. Owners map to the seven roles (`11_.../AGENT_ALLOCATION.md`).

**Two-stage split (ADR-004, official):** BUILD — uncharged (4 cores, 8 GB, 10 min, registry-
whitelisted network; may run sqlglot's tests for coverage/import maps; outputs committed as
plain files ≤ 20 MB). RUN — charged (2 CPUs, 4 GB, 3 min whole batch; no network; read-only
disk; /tmp 64 MB; user nobody; ≤ 256 processes; stdout ≤ 2 MB).

**The safety wall (non-negotiable, VERIFIED-semantics components only):** coverage layer ∪
import reverse closure ∪ fixture closure ∪ import-failure insurance (changed module's importer
files selected whole) ∪ config→SUITE rule ∪ R-rules → per-commit plan → fail-safe emitter that
emits a legal plan for EVERY file enumerated in `/data/commits`. Precision layers are strictly
optional, earn-in, and ablation-revertible.

---

## Component A — Build-time metadata generation  (Owner: A3; original: A1/DS-1)

- **Responsibility.** Offline pipeline producing all lookup tables: coverage-hash layer L1
  (+ function refinement L1b), import graph L2b, fixture closure L1f, name-element layer L2,
  durations, skipped list, R-rule support tables.
- **Inputs.** sqlglot @ pinned commit; tests.json schema; pytest+coverage runs (officially
  permitted at build).
- **Outputs.** Plain-file maps (readable by `nobody` — mode 600 root-owned files are invisible
  at runtime), keyed **by test-ID string with live number join** (COR-06).
- **Dependencies.** None (root producer). **Algorithm.** pytest collection → coverage inversion
  → stdlib-ast symbol tables → name-element maps → closures; completeness assertion
  (COR-07): collected tests == tests.json entries; record-less tests get structural fill.
- **Data structures.** Integer-array inverted indexes; adjacency lists; duration table.
- **Complexity.** Uncharged; 10-min/8 GB build budget.
- **Weaknesses.** Staleness for unseen changes (line D); size pressure (COR-08 drop-ladder).
- **Acceptance criteria.** Maps regenerate deterministically; size gate passes; completeness
  assertion green (E3).

## Component B — Patch parsing  (Owner: A2; original M2, `unidiff`)

- **Responsibility.** `/data/commits/<id>.patch` → structured change records (files, hunks,
  added/removed lines, renames, new/deleted files, binary markers).
- **Algorithm.** `unidiff` library (runtime stdlib+unidiff allowance; attribution per COR-12)
  with tolerant fallback; **parse-fail → safe plan, never a silent gap**; commits enumerated
  from the DIRECTORY, not from parse results (COR-05).
- **Complexity.** O(patch size). **Weaknesses.** Exotic diff shapes → escalation (E7 fuzz).
- **Acceptance criteria.** 30/30 sample patches + fuzz corpus parsed or escalated (E1).

## Component C — Python static analysis  (Owner: A2; original M3)

- **Responsibility.** Parse changed Python files (stdlib `ast`); module structure, imports,
  attribute accesses; changed-line → enclosing-def mapping.
- **Weaknesses.** Dynamic features (getattr, star imports, fixtures) — deliberately
  over-approximate; escalate to J. **Acceptance.** E2: no silent gaps on samples.

## Component D — AST/symbol normalization + change classification  (Owner: A2)

- **Responsibility.** Stable symbol keys; align with metadata universe; classify change
  characteristics. **Compliance scoping:** kinds may condition POLICY parameters (gate
  thresholds, expansion rungs) — never a kind→tests table (C15 banned class).
- **Acceptance.** E2b agreement report; unknown-handling documented.

## Component E — Import relationships  (Owner: A2/A3; original A3 layer L2b)

- **Responsibility.** Precomputed, full, cycle-safe import graph + **reverse closure** (the
  hole-filler for import-only presence and the insurance substrate — XD-04: complements
  coverage, fails in different directions, never dropped).
- **Acceptance.** 100% static import coverage at build; ambiguous `importlib` cases counted.

## Component F — Baseline coverage maps  (Owner: A3; original A1/L1)

- **Responsibility.** Coverage-hash layer L1 (+ fixture closure L1f); reconcile with tests.json
  (skipped excluded); per-test durations.
- **Acceptance.** E3 integrity (100% test-number coverage); size gate; ID-keyed artifacts.

## Component G — Dependency/graph construction  (Owner: A3)

- **Responsibility.** Per-layer indexes (no merged super-graph — P10 simplification set);
  precomputed closures; runtime = set operations only, **no traversal**.
- **Weaknesses.** Over-approximation inflation → telemetry + tier knobs.
- **Acceptance.** E4 selection-size telemetry bounded.

## Component H — Impact propagation  (Owner: A4)

- **Responsibility.** Ranked impacted set from changed symbols/files via precomputed reverse
  edges with distance labels (slicing lineage R8/R9).
- **Acceptance.** Deterministic across runs (E5); hub-module fan-out bounded.

## Component I — Test selection  (Owner: A4; original M5/M6 + BULWARK union)

- **Responsibility.** Safety wall union → plan; then earn-in precision: L1b function refinement
  inside selected files (checksum + name evidence, never file-removing); L2 name graph module-
  granularity default, function-granularity OFF until E-12 (≥15% duration-weighted skipping)
  AND E-14 (zero corpus misses) AND CPU budget hold; LANCE (two-key evidence gate) OFF (XD-11).
- **Algorithm.** Union of evidence layers → conservative expansion rungs (each quoting its
  price, COR-09) → optional empty-plan via AEGIS gate (component J).
- **Acceptance.** **Zero missed failing tests on all 30 samples and every leave-one-kind-out
  fold** (G3); savings vs floor documented per rung (E4).

## Component J — Uncertainty and safety fallback  (Owner: A4/A7; original AEGIS + L3 tiers)

- **Responsibility.** Deterministic escalation + the **empty-plan gate**: default-OFF; ON only
  after COR-03 re-derivation (θ0 from the actual defensive-plan cost class; kit-corrected band
  **0.33–1.67%**); never an unconditional empty plan; comment-kind changes are NOT promised
  harmless. Trigger tiers: parse-fail → safe plan; unknown-kind → broaden; dynamic-feature
  signals → widen; any internal exception or M violation → select-all at fee-aware best W.
- **Acceptance.** Exception matrix test (E7): every upstream path lands on a defined level.

## Component K — Worker-count selection  (Owner: A5; original PIVOT)

- **Responsibility.** `k* = argmin_{1..8} (makespan_k + 2000k)` per commit — kit-proven
  mandatory (W=4 → 36.817 s vs W=8 → 44.817 s on select-all; 21 W-flips across 65 realistic
  selections).
- **Acceptance.** E6: chosen k = replica-best on every sample commit.

## Component L — Test-to-worker scheduling  (Owner: A5; original M8, COR-02)

- **Responsibility.** Exact assignment for W ≤ 2 (ms-bitset subset-sum); LPT + **pass-bounded**
  local search for W ≥ 3 (convergent search rejected — CPU risk, XD-07); CPU < 5 ms/commit;
  slack-aware hedging inside the chosen partition (never raises the max — invariant).
- **Acceptance.** E6: gap-to-exact decomposed; hedge invariant holds; misses stay 0.

## Component M — Output validation & emitter  (Owner: A6; original M1/M10)

- **Responsibility.** Contract battery (all nine rejection codes guarded); enumerate
  `/data/commits` directory first — every enumerated file gets a line (COR-05, `missing_commit`
  voids runs); every emitted number validated against live tests.json (COR-06, `unknown_test`);
  fail-safe emitter produces a legal plan for EVERY enumerated commit under any internal
  failure; stdout ≤ 2 MB asserted; logs → stderr.
- **Acceptance.** 3× valid runs on samples; bit-match vs shipped score.py; emitter fault-
  injection battery green.

## Component N — Runtime and CPU optimization  (Owner: A5; original THRIFT)

- **Responsibility.** Single process; stdlib + unidiff; zero subprocesses; lazy imports;
  read-only metadata; writes only to /tmp; deterministic. CPU charged 1:1 — every operation
  justifies itself; **parallel parsing rejected** (saves wall only, XD-06).
- **Acceptance.** E8: CPU ≤ budget; near-zero variance across runs.

## Component O — Packaging and compliance  (Owner: A7)

- **Responsibility.** Public repo + Dockerfile at top; ≤ 20 MB; MIT + attribution (unidiff,
  coverage.py per COR-12); registry-whitelisted build; reproducible after final rebuild;
  COR-08 drop-ladder (artifact-set posture under audit doubt); files readable by `nobody`.
- **Acceptance.** SUBMISSION_CHECKLIST 100% per submission.

---

## Component dependency summary

```
BUILD (uncharged):  A → {E, F, G}         [maps keyed by test-ID; completeness asserted]
RUN  (charged):     B → C → D → H → I → K → L → M
                    B,C exceptions ──────────↘
                    D unknown-kind ─────────→ J (tiers + AEGIS gate, default-OFF) → overrides I
                    M violations/fail-safe ─→ legal plan for every enumerated commit
                    N, O: cross-cutting
```

## What would falsify this design (pre-registered, updated)

1. E4 shows zero-miss unreachable below the full safety wall on sample kinds → the wall IS the
   product; pivot scoring expectations to wall-minus-precision only.
2. E-12/E-14 fail → function-granularity L2 and LANCE stay OFF permanently (module-tier only).
3. Board CPU accounting diverges from local `--cpu-seconds` measurement → re-derive N budgets.
4. Final tests.json renumbers (OQ-1) → COR-06 ID-keying is already the design; verify at load.
