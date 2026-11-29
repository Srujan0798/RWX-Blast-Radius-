# 17 — UNRESOLVED RESEARCH QUESTIONS

P05 FILE 17 | AGENT A1 | 2026-11-21 | Append-only list. Each question carries: why it matters, current best state, and the closure path. IDs continue the P04 research-question queue (10_/08 §4 items 1–3 are CLOSED by files 05/10 this cycle — recorded in DECISIONS D-029).

## Closed this cycle (from P04's queue)

- CQ-01 Ekstazi/STARTS PDF-level reading for file-dependency edge cases → DONE (file 05: attempted-open tracking, directory tracking, new-entities-always-selected, forcefailing exclusion, reflection-only unsafety).
- CQ-02 Zhang ICSE'18 hybrid details → RESOLVED AS HyRTS (multi-granularity method+file hybrid, Lingming Zhang sole author; abstract-level; mechanism beyond abstract still paywalled — see UQ-04).
- CQ-03 Selection under makespan+per-machine-cost objectives → NO published Graham-style bound found; machine-activation-cost literature exists but not our objective (file 10 §2) — our objective is nonstandard; handled by explicit k search.

## Open research questions

- **UQ-01 | Does "DejaVu" appear in the TOSEM'97 text itself?** Matters only for citation precision. Closure: one ACM DL visit when accessible. Impact: LOW.
- **UQ-02 | Verbatim "mod-causing" safety wording in TOSEM'97.** Full text closed; abstract verified. Closure: ACM DL. Impact: LOW (we use our own over-approximation formalism).
- **UQ-03 | Engström et al. exact technique-class labels.** OA mirror dead this cycle. Closure: CORE/LTH SERG green copy. Impact: MEDIUM (taxonomy precision in file 02 §5 is marked UNVERIFIED).
- **UQ-04 | HyRTS mechanism details beyond abstract** (how method-level and file-level parts are combined). ACM PDF Cloudflare-blocked. Closure: alternative network/library access. Impact: MEDIUM (validates E-06 refinement design).
- **UQ-05 | Pinned sqlglot commit's true shape.** Kit says 1620 tests/58 files; sqlglot main shows 1666/66 — the pin is an older/different state. Closure: E-00 reproduces the pin and reconciles counts. Impact: HIGH for all extraction numbers.
- **UQ-06 | Build-time probed-run feasibility inside 10 min on 4 CPUs.** Suite ≈103 s recorded duration + instrumentation overhead; unknown multiplier. Closure: E-03. Impact: MEDIUM (optional +10–20pp skipping).
- **UQ-07 | NameRTS-SWEB / SWE-bench-RTS-dev repo contents** (do they include sqlglot-adjacent RTS data?). One follow-up fetch. Impact: LOW-MEDIUM.
- **UQ-08 | Registry-decorator keyword derivation for sqlglot.** Paper hardcodes per-project keywords (sympy={register}...); sqlglot equivalent unknown. Closure: E-02 build audit. Impact: MEDIUM (affects trigger completeness).
- **UQ-09 | No dedicated coverage-granularity RTS study found this cycle.** Convergent evidence from Ekstazi/DeFlaker/HyRTS/STARTS stands in. Closure: optional further search; low value. Impact: LOW.
- **UQ-10 | ISSTA 2024 metric set + LRTS hosting.** Abstract does not name metrics; dataset not located. Closure: CC-BY PDF fetch when accessible. Impact: LOW (we rejected TCP for product).
- **UQ-11 | coverage.py exact license text** (PyPI metadata says Apache-2.0-style; not independently verified this cycle). Closure: check LICENSE at integration. Impact: LOW (build-time tool).
- **UQ-12 | gmu-swe/deflaker LICENSE not fetched.** Closure: one fetch if the triage idea is ever revisited (currently REJECTED). Impact: LOW.
- **UQ-13 | STARTS license file vs pom.xml NCSA discrepancy** (R1b GitHub API rate-limited on license field). Closure: fetch LICENSE directly. Impact: LOW (we re-implement anyway).
- **UQ-14 | Flake/order-dependence rate of the pinned sqlglot suite under the final harness.** Determines how much DeFlaker-style caution applies to calibration ground truth. Closure: E-00/E-04 stability checks (repeat runs, reorder runs at build). Impact: HIGH for calibration honesty (a flaky ground truth poisons thresholds).
- **UQ-15 | Whether worker assignment should ever split a parametrized test group.** Scoring treats each numbered test atomically (tests.json numbers); groups may map to one file with shared fixtures — fixture-graph impact unknown. Closure: E-01 fixture scan. Impact: MEDIUM.
- **UQ-16 | "CTAG" org-name meaning** (no prior RTS tool named CTAG found; likely lab-group prefix). Impact: cosmetic; documented to prevent future citation confusion.
- **UQ-17 | Function-level safety semantics inside a selected file.** Our safety is file-level; a failing test outside selected files is the only miss channel — but a mispriced in-file skip (we never skip inside selected files by design) is moot; residual question is whether ORDER inside a file matters for any hidden harness behavior — protocol-irrelevant (simulated). Impact: LOW; recorded to prevent re-derivation.

## Legal/rule flags (P05 §16 requirement to flag unresolved issues)

- FLAG-L1: NameRTS Apache-2.0 with unfilled copyright line — if ANY repository code were ever considered, attribution target is indefinite; our posture (independent re-implementation, D-028) avoids the issue entirely; flag stands for auditability.
- FLAG-L2: Buildathon MIT-release vs research-derived ideas — ideas/algorithms are not copyrightable; expression is. Our artifacts must be original expression; paper citations satisfy scholarly attribution; no NOTICE obligations arise from idea-level reuse.
- FLAG-L3: Sample answers usage — development-only; never mounted at runtime; calibration may reference them only in dev harnesses; the final build's calibration corpus must be self-generated (E-04) to avoid any dependence on sample-set overfitting.
- FLAG-L4: No unresolved rule conflicts remain from P05's research: every proposed artifact (coverage maps, import/name graphs, checksums, trigger registries, thresholds) is derived from the PIN, not from past patches — the banned-table boundary is respected by construction; recorded for the audit trail.

## Monitoring triggers

Re-open this file if: official rules change (R-001/V9), the pin is discovered to differ materially (UQ-05), practice feedback reveals miss-rate surprises (R-005), or any new RTS-for-Python paper surfaces before the cutoff (NameRTS follow-ups, ISSTA 2026 proceedings).
