# 06 — ALLOWED AND PROHIBITED INTELLIGENCE (THE COMPLIANCE BOUNDARY)

P02 v2.0 FILE 06 | AGENT A1 | 2026-11-21 | Sources: S002 L45-L47 (verbatim), kit README Rules, S005. Gray zones marked UNRESOLVED; no permissive interpretation invented.

## The official text (complete, verbatim)

1. "No answers worked out ahead of time and looked up by patch: no table from a patch,
   or from a kind of edit, to the tests it breaks. Maps built from the pinned commit
   (coverage, imports, fixtures) are allowed. Top entries are read." [S002 L47]
2. "Your build may download only from public package registries (PyPI, npm, Docker
   Hub), GitHub releases at a fixed tag, and sqlglot at commit eb11aec. Nothing from an
   address your team controls, because the final rebuilds every image after the cutoff."
   [S002 L46]
3. "No sharing code between teams: top entries are compared, and you may be asked to
   explain yours. A submission with the same repository, commit or archive as another
   team's is disqualified, the later one." [S002 L45]
4. "Keep your repository public, with every commit you submitted still in it, until
   results are published." [S002 L48]

## 1. What baseline analysis is PERMITTED

All analysis derived from the PINNED COMMIT's static properties, independent of any
observed patch->failure outcomes:
- Coverage maps: which tests execute which source lines/modules (instrumentation run at
  BUILD time is explicitly contemplated: "You may install sqlglot and run its tests
  during the build to make coverage or import maps" [S002 L30]).
- Import maps: which modules each test's file imports (static or dynamic).
- Fixture maps: which tests use which fixtures/data files.
- Any other pinned-commit-structural artifact: AST call graphs, module dependency
  graphs, test-to-module reachability, file sizes, historical structure.
- Build-time computation is UNCHARGED and unconstrained by the run-time CPU budget
  (within the 10-minute/4-core/8-GB build envelope).

## 2. What maps can be produced from the pinned repository

- Per-test -> covered-modules / imported-modules / fixtures-used (three officially named).
- Module -> dependent-modules graph (transitive closure for impact propagation).
- Test-duration tables (already supplied in tests.json).
- Symbol-level maps (function/class -> defining module) to resolve patch hunks to
  modules at RUN time (live computation from the patch, which is not a lookup table).
All committed as plain files (<= 20 MB budget; git submodules/LFS NOT fetched [S002 L29]).

## 3. What patch-specific precomputed answers are PROHIBITED

- A table keyed by patch (hash, id, content, filename) -> failing tests.
- A table keyed by EDIT KIND -> failing tests — explicitly banned even though it
  generalizes ("or from a kind of edit"). The ban is on answer-encoding, not granularity.
- Anything equivalent: precomputed per-commit output lines for known future commits;
  memorized sample answers baked into the product; mappings derived from observed
  breakage on the 30 sample commits and replayed by matching patch structure.

## 4. Why general dependency analysis differs from memorized answers (the auditable line)

The decisive property is the DERIVATION CHAIN, visible in the shipped code:
- PERMITTED chain: pinned-commit properties -> maps -> (live: patch -> changed symbols
  -> map intersection -> selected tests). The answer is COMPUTED at run time from
  patch content + codebase structure. It would still work on commits that did not exist
  when the maps were built (that is also what the final demands: unseen change kinds).
- PROHIBITED chain: observed failures -> table -> (live: patch matched to table entry ->
  replayed answer). The answer is LOOKED UP from outcomes. It cannot generalize beyond
  observed kinds except by luck — which is exactly why it is banned ("Top entries are read").
- Live test execution at run time is legal (charged as CPU) — it derives evidence from
  the codebase + patch, not from memorized outcomes.

## 5. What the organizers may inspect

- "Top entries are read" [S002 L47]; "top entries are compared, and you may be asked to
  explain yours" [S002 L45]. The repository, its history, the maps, and the selector
  source are all inspectable. An entry whose derivation chain cannot be explained is an
  audit risk even if technically legal.

## 6. How to make our architecture auditable (design principles for P07/P08)

1. Derivation provenance: every committed map file carries a generator script + the
   pinned-commit id it was derived from; the build regenerates or verifies them.
2. No outcome-keyed structures: grep-clean rule for the repo — no artifact keyed by
   patch id/hash/kind in the product path.
3. Explainability: the selector's per-commit decision is reconstructible as
   (patch hunk -> changed symbols -> map hit -> selected tests) with no hidden tables.
4. Documented gray zones (below) resolved BEFORE submission, with conservative choices
   where unresolved.
5. MIT-licensed, README-documented provenance of pre-event code (S001 L166).

## 7. Gray zones (UNRESOLVED — conservative treatment until closed)

G-1: How much sample-answer-derived TUNING of map parameters/thresholds is acceptable?
(Development-time use of answers.json is unavoidable and unregulated; baking constants
derived from answer statistics into the product is a judgment call. Conservative rule:
any tuned constant must have a pinned-commit-structural justification, not an
answer-statistical one.)
G-2: Are derived STRUCTURAL categories computed live from the patch (e.g., "touches
fixture files") a "kind of edit"? My reading (INFERENCE): the ban targets PRECOMPUTED
lookups; live computation from the patch over permitted maps is the permitted path by
the rule's own words ("Maps built from the pinned commit... are allowed"). Marked
UNRESOLVED pending P10 red-team; conservative fallback: keep live categories few,
structural, and explainable.
G-3: Is caching intermediate analysis results inside the image (built from the pinned
commit, not from patch outcomes) unambiguously fine? Reading: yes — that is exactly
"maps built from the pinned commit". Confidence high; still documented for the audit.
