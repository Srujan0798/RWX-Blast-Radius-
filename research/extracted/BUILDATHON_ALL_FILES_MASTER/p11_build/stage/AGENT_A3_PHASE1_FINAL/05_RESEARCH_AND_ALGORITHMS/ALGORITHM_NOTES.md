# ALGORITHM NOTES — ADAPTATION SKETCHES AND COMPLEXITY

All sketches target the kit-verified cost model (`02_.../SCORING_MODEL.md`). Runtime
algorithms must be worst-case small under the 3-minute whole-batch budget and the CPU charge;
build-time algorithms are uncharged but must fit 10 minutes / 4 cores / 8 GB. The original
dossier's module names (M1–M10, layers L1/L1b/L2/L2b/L3, AEGIS gate, PIVOT scheduler, THRIFT
CPU discipline) are preserved in `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/13_/14_/16_/`; the
letters A–O here are the P11 re-presentation.

## AN-1 Coverage inverted index (components F, I) — layer L1

- Build time: run sqlglot's tests (officially permitted) under coverage → per-test exercised
  lines/defs; invert to `def → [test IDs]`; completeness assertion (COR-07): collected tests
  == tests.json entries; record-less tests get structural fill (import/fixture grounds).
- Runtime: changed symbols s → union over layers; O(s + |selected|).
- Kit context: suite is small (103.047 s; 1,620 tests) — surgical selection, not statistics.

## AN-2 File-level dependency sets (Ekstazi-lineage layer L2b/L1)

- `test → {files}` from coverage + import analysis; select tests touching changed files.
- Over-approximates by design; part of the safety wall (union layer), not precision.

## AN-3 Declaration diff (STARTS-lineage, component C/D)

- Parse only changed files at runtime (stdlib `ast`); map changed lines to enclosing
  defs/classes; compare against build-time symbol tables.

## AN-4 Name-element propagation (NameRTS donor, layer L2) — PRECISION, NOT SAFETY

- Build-time name-element maps; runtime lookup. **Module granularity ON; function granularity
  OFF until E-12 (≥15% duration-weighted skipping) AND E-14 (zero corpus misses) pass**
  (XD-01/COR-01). Strict Visible scoping; ambiguity widens to module tier; never narrows on
  unresolved binding. The original dossier found sqlglot's string-registry idioms adversarial
  for name-graph narrowing — transfer claims from the paper are not accepted without E-12/E-14.

## AN-5 Impact propagation (H) — build-time closures only

- Precompute reverse closures (imports, fixtures) at build; runtime = set intersection/union.
- **No runtime graph traversal** (P10 invariant — CPU + wall discipline).

## AN-6 Selection policy (I) — evidence union + conservative expansion

- Safety wall first: L1 coverage ∪ L2b import reverse closure ∪ L1f fixture closure ∪
  import-failure insurance (changed module's importer files selected whole) ∪ config→SUITE
  rule ∪ R-rules (rename-as-delete+add, new-file parent-package chain, delete closure).
- Precision layers (L1b function refinement) earn in via experiments; never file-removing.
- Expansion rungs quote their own price (COR-09).

## AN-7 Scheduler (K, L) — corrected per COR-02 [KIT]

- `k* = argmin_{1..8} (makespan(S,k) + 2000k)` per commit (fee-aware; kit shows 21 W-flips).
- Exact assignment for W ≤ 2 (ms-bitset subset-sum); LPT + pass-bounded local search for W ≥ 3;
  CPU budget < 5 ms/commit. LPT alone is NOT exact (counterexample; kit-data gaps ≤ 2,000 ms/
  commit; ≈ 18.4 s per 40-commit batch upper bound).
- Heavy-test dominance: one 28.817 s test pins the makespan at ≥ 28.817 s for W ≥ 2 — tiny
  tests pack free around it; scheduler must handle the heavy-tail explicitly.
- Slack-aware hedging: add miss-risk-ranked hedge tests inside slack below the current makespan
  at zero cost (invariant enforced by the replica; never raise the max).

## AN-8 Scorer replica (M)

- The **official scorer ships in the kit (score.py)** — the replica's role narrows to: (a)
  fast in-process scoring during tuning loops, (b) the contract battery, (c) bit-match checks
  against score.py on every changed rule interpretation (server parity is documented by RWX:
  "the two are compared on thousands of outputs before the event").
- Contract guards (COR-05/06): enumerate `/data/commits` DIRECTORY first (every file gets a
  line; parse-fail → safe plan); key artifacts by test-ID string with live number join; every
  emitted number validated against live tests.json.

## AN-9 Empty-plan gate (I/J) — corrected per COR-03

- Empty plans (k=0, cost 0) are legal and valuable (12/30 sample commits break nothing).
- Gate default-OFF; ON only after re-deriving θ0 from the actual defensive-plan cost class
  (break-even band 0.33–1.67%); never an unconditional empty plan; comment-kind commits are
  NOT promised harmless.

## AN-10 CPU discipline (N, THRIFT)

- Single runtime process; stdlib + unidiff; zero subprocesses; metadata read-only from the
  image; writes only to /tmp (64 MB); stdout ≤ 2 MB asserted; lazy imports (import time is
  charged); no threads (parallelism saves wall only — CPU sums 1:1; wall headroom sufficient).

## AN-11 Heavy-file economics [KIT]

- 4 test files hold 84.7% of suite time (executor 31.6 s, parser 29.1 s, optimizer 19.8 s,
  generator 6.8 s); 14 tests > 1 s hold 76.2%. Precision is only worth money inside these
  files; file-level skipping of an untouched heavy file saves whole seconds per commit, while
  intra-file precision inside touched heavy files is the ~216 s/40 differentiator.
