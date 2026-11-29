# 12 — COMPLIANCE AND SAFETY AUDIT

P07 FILE 12 | AGENT A1 | 2026-11-21 | Protocol refined §13: every architecture checked against official
restrictions; every precomputed artifact specified (what/how/permitted-basis/patch-specific-answer?/why
compliant); uncertain items marked UNRESOLVED. Rule quotes are from the archived official artifacts
(S002 track page, S005 kit_SCORING.md, S009 kit README; re-verified live S047 — no changes).

---

## 1. Rule-by-rule compliance table

| Official rule (quote/paraphrase) | Architectures affected | Compliance design | Verdict |
| --- | --- | --- | --- |
| "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks." | ALL | No artifact or rule maps patch content or edit kind to test numbers; selection is computed from patch-independent maps + live patch analysis. See §3 ruling on kind-derived POLICY vs kind→tests tables. | COMPLIANT (boundary ruled D-039) |
| "Maps built from the pinned commit (coverage, imports, fixtures) are allowed." | ALL | Artifacts A1 (coverage), A3 (imports), A4 (fixtures) are exactly the enumerated types. | COMPLIANT |
| "You may install sqlglot and run its tests during the build to create coverage or import maps." | ALL | The labeled build-time run (AN[t], coverage) is this clause. | COMPLIANT |
| "Maps made once and committed build in seconds." | ALL | Artifact store ≤ ~11 MB plain files, loaded once. | COMPLIANT |
| "Your repository may hold 20 MB… commit maps as plain files" (no submodules/LFS) | ALL | Budget ≤ 10 MB target; plain files; sqlglot cloned in Dockerfile at the pin. | COMPLIANT |
| "The build may download only from public package registries… Nothing from an address your team controls." | ALL | Product deps: stdlib + unidiff (D-020). Build: PyPI + sqlglot repo at pin only. | COMPLIANT |
| Runtime: no network, 2 cores, 4 GB, 3 min (4.5 final), read-only disk, /tmp 64 MB, user nobody, ≤256 processes, stdout ≤2 MB | ALL | One process, no subprocesses, no writes beyond KB /tmp scratch, buffered stdout ≤ ~0.5 MB worst case, artifacts world-readable (kit README trap). | COMPLIANT |
| Output contract: one JSON line/commit, ≤8 non-empty workers, no dup tests, no missing commit, UTF-8, no BOM | ALL | Emitter contract (13 §4); fail-safe full-suite emission on exception; determinism for middle-of-3 validity. | COMPLIANT |
| "Top entries are read." | ALL | Derivation chain documented for every baked constant; no sample answers shipped; §3 boundary documented in-repo. | COMPLIANT (posture) |
| One team per person; repo public with all submitted commits; same repo/commit/archive as another team = DQ | process | Governance (12_AGENTIC…/12); submission checklist. | PROCESS-COMPLIANT |
| Final rebuilds every image after cutoff; MIT-release requirement | ALL | Zero vendored research code (D-028); clean-license build tools only (UQ-11). | COMPLIANT |

## 2. Precomputed-artifact audit (refined §13 required fields)

| Artifact | Contains | How generated | Only permitted baseline info? | Any patch-specific failure answer? | Why compliant |
| --- | --- | --- | --- | --- | --- |
| A1 coverage reverse map | per-test file sets | labeled coverage run at pin | YES (sanctioned map type) | NO — behavioral record of the BASELINE, not of any patch | enumerated permitted map |
| A2 function-range table | function ranges → tests | AST join over A1 | YES | NO | derived from A1 + pin AST |
| A3 import graph | module import topology | AST scan of pin | YES (sanctioned map type) | NO | enumerated permitted map |
| A4 fixture map | fixture → test files | collection closure at pin | YES (sanctioned map type) | NO | enumerated permitted map |
| A5 name graph + AN[t] + Visible | elements, names, Def/Use, per-test used names | pin AST/bytecode + labeled run | YES (static analysis of pin + sanctioned test run) | NO — AN[t] records what names tests TOUCH, not which tests fail | covered by the build-time clause; broad-reading note §3 |
| A6 checksums | per-file/per-element hashes | compile + hash of pin | YES | NO | content fingerprints of the baseline |
| A7 trigger registry | dynamic-construct sites | static audit of pin | YES | NO | static analysis of pin |
| A8 calibration record | θ0 + intervals + provenance | dev-time corpus (sample answers used DEV-ONLY, never shipped) | YES, with boundary ruling | NO — a risk threshold, not a test mapping | H-07/E-08 methodology; answers never mounted at runtime |

## 3. Gray zones and boundary rulings (D-039)

1. **Symbol/name/checksum artifacts (A2/A5/A6/A7) beyond the three enumerated map types.** Reading: the
   rule says "Maps built from the pinned commit (coverage, imports, fixtures) are allowed" — parenthetical
   may be illustrative, not exhaustive. Conservative posture: every such artifact is (a) derived solely
   from the pin + sanctioned build-time runs, (b) patch-independent, (c) contains no failure information;
   derivation chain documented in-repo for the audit ("top entries are read"). Residual ambiguity →
   UNRESOLVED-lean-compliant (UQ-23); if challenged, A5/A6/A7 can be dropped with documented score cost.
2. **Patch-content-derived POLICY vs banned kind→tests tables.** The ban is on tables from a patch or
   kind-of-edit to the tests it breaks. Ruling: code that CLASSIFIES patch content (e.g., "touching
   setup.py → full suite", "top-level structural change → whole-file importers") maps patches to
   *selection strategies derived from maps and semantics*, never to test numbers; the strategy output is
   recomputed per patch from analysis. What is forbidden and absent: any mapping whose entries encode
   observed sample answers (e.g., "comment-kind commits → empty plan" — that WOULD be answer-derived;
   our design instead responds to comment-only patches via the L1 file-hash layer, i.e., analysis).
3. **Sample answers usage.** Dev-time measurement and calibration only (E-13/E-14/E-18); never shipped,
   never read at runtime (the runtime mounts patches + tests.json only — structurally impossible to
   consult), never used to tune per-patch outputs. Calibration outputs are aggregate thresholds with
   provenance, not per-patch mappings.
4. **Build-time probed run (H-10)**: sanctioned by the build-time test-run clause; asserts restored
   sources (clean diff) so no probe residue enters the image; feasibility-gated (E-03).
5. **CPU-thrift vs safety**: no runtime test execution under any circumstance (charged + contract-risk);
   verified against H-03/R-H3 rejections.

## 4. Disqualification vectors and prevention

| Vector | Prevention |
| --- | --- |
| Duplicate repo/commit/archive with another team | submission checklist + ledger timestamps |
| Non-public repo / history scrubbed mid-event | governance; repo stays public until results published |
| License contamination (Apache-2.0/NCSA/no-license sources) | D-028 zero-vendoring; independent re-implementation from papers |
| Answers leakage into artifacts | artifact audit table above; runtime has no answers mount |
| Invalid run (format) | emitter contract + fail-safe + local scorer replay (E-00/E-19) |
| Env drift (pip install -e .[dev] vs requirements.lock) | build pins requirements.lock exactly (kit README note) |

## 5. Unresolved compliance items

- UQ-23: audit interpretation of non-enumerated baseline-derived artifacts (A5/A6/A7/A8) — mitigation
  documented; final ruling deferred to orchestrator/P10 red-team.
- UQ-24: whether the practice-batch forensic inference (H-B1) may be *confirmed* by a practice
  submission without consuming the 1/h budget unwisely — P09 decision.
