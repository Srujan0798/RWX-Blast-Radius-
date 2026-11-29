# 03 — ARCHITECTURE A: SENTINEL (CONSERVATIVE BASELINE SELECTOR)

P07 FILE 03 | AGENT A1 | 2026-11-21 | Family A (first list §4-A; refined §4) — "establish a reliable
reference architecture… preserve it as a potential safe fallback." Role: MVP comparator, permanent
fallback mode, and donor of the L1/L2b layers to INTEGRAL.

---

## 1. Core concept

Select tests using ONLY the three maps the official rules explicitly permit — coverage, imports,
fixtures — built once from the pinned commit, with conservative expansion and a full-suite fallback.
No AST, no name graph, no checksums. SENTINEL's safety story is "superset of every behavioral
relation we observed at the pin"; its weakness is the intra-file precision gap quantified in file 01 §6.2.

## 2. Pipeline

```
PATCH → changed_files
  ├─ changed file is a test file            → select that file's tests (self-inclusion)
  ├─ changed file covered at build          → coverage reverse map → tests that covered it (L1)
  ├─ changed module imported by test files  → import reverse closure → importing test files (L2b)
  ├─ changed fixture/conftest               → fixture map → dependent test files (L1f)
  ├─ non-Python config (setup.py/pyproject/requirements) → FULL SUITE
  ├─ non-source docs/assets (README, LICENSE, .md, images) → structurally no-impact analysis (07 §5)
  └─ unparseable / unfamiliar               → FULL SUITE
Union + dedupe → PIVOT scheduling → emit
```

## 3. Data structures and artifacts (all VERIFIED-permitted: "Maps built from the pinned commit
(coverage, imports, fixtures) are allowed", S002 L29–30)

| Artifact | Contents | Generation | Size est. |
| --- | --- | --- | --- |
| coverage reverse map | {source file → [test numbers]} | one coverage.py run (dynamic_context=test_function) at build | ~200–500 KB |
| import reverse map | {source module → [test files that transitively import it]} | AST import scan at build | ~50 KB |
| fixture map | {fixture/conftest node → [test files using it]} | pytest --collect-only + fixture closure at build | ~50 KB |
| duration table | from tests.json at runtime (given) | none | 0 |

## 4. Expected selection behaviour (VERIFIED arithmetic on kit data)

- On the 8 sample `fixture` commits (each breaks 1 optimizer test): SENTINEL selects all of
  test_optimizer.py → ~12.6 s/commit (W=3) vs oracle ~2.0–3.0 s. **8 × ~10 s = ~80 s of pure
  file-granularity loss on the sample set alone.**
- On heavy `code` commits touching sqlglot/optimizer.py etc.: same file-level inflation, plus
  import-closure may pull test files beyond the coverage hits (safe direction).
- On the 12 zero-fail commits: SENTINEL still selects whatever covered/imported the touched files —
  typically > 0 cost; only structurally-no-impact files (docs) reach an empty plan.
- Estimated replay economics (TECHNICAL INFERENCE, assumption: coverage hits ≈ failing files ∪ small
  over-selection): between file-oracle (256.5 s/30) and full-suite (1104.5 s/30); E-13 measures the
  real value before any target is set.

## 5. False-positive / false-negative ledger

False positives (cost, not danger): coverage of a file ≠ relevance to the change (whole-file coverage
records); import closure pulls in broad importers (sqlglot's star-shaped import graph); fixture map
over-approximation via conftest chains.
False negatives (danger — the miss channel): (a) coverage escape — changed code that no baseline test
covered but whose behavior a test depends on (DeFlaker-class escape ~23% at class granularity —
RESEARCH RESULT R011); (b) import-time behavior changes (module-level side effects) not exercised by
coverage of the changed file; (c) tests added after map build (impossible here — pin is fixed, but the
final batch's patches may ADD tests? No: patches patch source; tests.json is the fixed inventory —
a patch may still modify a test file: self-inclusion covers it); (d) **import-breakage cascade**: if
the patch makes a test file unimportable, ALL its tests fail — file-level selection is actually
resilient here (whole files selected), which is a genuine SENTINEL advantage over naive intra-file
selectors (see 07 §4 for the insurance rule that transfers this protection to INTEGRAL).
Mitigations within SENTINEL: union (never intersect) + full-suite fallback triggers (config/conftest/
unparseable) + import-safety parse check (optional upgrade, 07 §4).

## 6. Compliance (audit-ready)

Every artifact is one of the three sanctioned map types, generated only from the pin and build-time
test runs; no patch- or answer-derived data exists anywhere in SENTINEL. Full-suite fallback is
always legal (it is the starter). Verdict: COMPLIANT beyond dispute — this is why SENTINEL is the
audit-safe backup (16 §).

## 7. Cost and complexity

Build: one instrumented suite run (~103 s test time + instrumentation overhead; build budget is
10 min / 4 cores — comfortable). Runtime: dict lookups + small unions; CPU ≪ 1 s/batch; memory
≪ 100 MB. Implementation: ~1–2 dev-days including scorer replay. Complexity: lowest in portfolio.

## 8. Research linkage

- Rothermel & Harrold safe-RTS framework (TOSEM'97, R001): "select all tests that exercise modified
  code" — SENTINEL is the file-granularity E-class (coverage) instantiation; safe **iff** the coverage
  relation is behaviorally complete, which dynamic Python violates → that is why the union + fallback
  structure exists (empirical risk reduction, NOT a formal guarantee — distinction maintained per 07 §6).
- Ekstazi (R006): SENTINEL's L1 without content hashing (hash upgrade = H-01); STARTS (R008): the
  import backstop (H-03).

## 9. Self-challenge (steelman against this design) and rejection conditions

Strongest counterargument: on a batch where most commits are surgical, SENTINEL's file granularity
forfeits ~200+ simulated seconds vs intra-file rivals — it cannot win, only place. Counter-counter:
it cannot lose to a miss caused by its own pruning either; with the tie-band, a guaranteed ~342 s
beats an ambitious ~150 s that eats one 300 s miss. Rejection conditions: none for its fallback role;
as PRIMARY it should be rejected only if E-12/E-13 prove intra-file layers both safe and ≥80 s better
on replay — which is the expected outcome, making SENTINEL the backup, not the flagship.
Phase 2 validation: E-01 (map build + replay), E-11 (coverage-map validation), E-13 (bounds).
