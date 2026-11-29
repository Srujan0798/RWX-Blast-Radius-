# 11 — PRIORITIZATION VERSUS SELECTION (RESEARCH AREA I)

P05 FILE 11 | AGENT A1 | 2026-11-21 | Sources: R004, R014, R015, R042; kit SCORING.md semantics (verbatim evidence).

## 1. What each optimizes (verified definitions)

Selection: "identify the test cases that are relevant to some set of recent changes" [R004 ABSTRACT, verbatim]. Prioritization: "order test cases in such a way that early fault detection is maximized" [same]. The ISSTA 2024 revisiting study [R014 METADATA+ABSTRACT] and the CI-scale Google study [R015 ABSTRACT] both optimize time-to-failure metrics (e.g., APFD-family / early detection) — a DIFFERENT objective from RWX's cost+penalty total.

## 2. The ISSTA 2024 study (protocol-required starting paper) — verified record

Cheng, Wang, Jabbarvand, Marinov, "Revisiting Test-Case Prioritization on Long-Running Test Suites", **ISSTA 2024 MAIN proceedings, pp. 615–627, DOI 10.1145/3650212.3680307** [Crossref-resolved; full abstract via S2; the protocol's DOI is CORRECT]. Substance:
- Dataset **LRTS**: "first dataset of long-running test suites" — 21,255 CI builds; 57,437 test-suite runs; 10 large open-source projects on Jenkins CI; 2020–2023; average suite run 6.5 h.
- 59 leading TCP techniques studied; also confounding test failures' effect on TCP, and TCP for failing tests with NO prior failures.
- Headline (verbatim): "prioritizing faster tests that recently failed performs the best, outperforming the sophisticated techniques."
- Revisited prior findings: 9 confirmed, 2 refuted, 3 new. Metrics named in abstract: none (APRD-family not confirmable at abstract level — UQ-10). Artifact/dataset hosting not located this cycle.

## 3. The seven protocol questions, answered

1. **What does prioritization optimize?** Early fault detection (order), measured by detection-rate-over-time metrics; it changes NO test membership. [R004]
2. **What does selection optimize?** Subset membership against recent changes — exactly RWX's decision. [R004]
3. **Can execution order affect RWX's score?** NO. Worker load is the SUM of assigned test durations (kit SCORING.md); reordering within a worker is sum-invariant; reordering across workers changes nothing about loads or fees. The scoring is simulated from the plan — there is no time dimension to exploit. Priority/reordering is score-irrelevant in RWX. [kit semantics]
4. **Does the challenge provide relevant historical failure data?** Not usable at runtime: ground truth exists only for the sample set (development-only, never mounted); feedback after scoring gives miss COUNT only, never which commits (S002 L39/L43). Runtime failure-history lookup of any kind is the banned pattern (patch→failure-test tables banned; pytest --lf style caches banned). [kit + S002]
5. **Do the research assumptions transfer?** Partially at best: LRTS suites average 6.5 h (ours: 103 s); TCP assumes real execution over time; RWX simulates from recorded durations. The "faster tests recently failed" signal could, in principle, inform BUILD-TIME calibration priors — but we ship no failure priors (file 09 §5), so nothing transfers into the product. [R014 + kit]
6. **Does worker allocation make prioritization useful?** No — allocation (assignment) affects makespan/fees; order within a worker does not affect the sum. What IS useful from the same literature is DURATION-AWARE ASSIGNMENT (LPT), which is scheduling (file 10), not prioritization. [kit semantics]
7. **Which methods are rejected as irrelevant?** All 59 TCP technique families as scoring devices; FAST-L-style similarity prioritization (R042: detection-speed objective); history-based ordering (Elbaum 2014 post-submit TCP [R015]) — input data banned and objective unscored. [synthesis]

## 4. What the prioritization literature still gives us

- Validation that failure-recentness and test duration are the two dominant covariates of fault-prone tests in real CI [R014/R015] — useful when DESIGNING the Phase 2 calibration stratification (patch classes × test-duration classes), i.e., as experimental-design intelligence, not as a product technique.
- The "no-prior-failure" slice of LRTS (TCP for tests that never failed before) is the only slice matching RWX's no-history condition — worth reading in full if LRTS becomes accessible (UQ-10), for its metric-design lessons only.

## 5. Conclusion list

1. Selection and prioritization optimize different objectives; RWX scores selection and assignment only. [kit]
2. Order cannot move the score — verified from the cost formula's sum-invariance. [kit SCORING.md]
3. The strongest modern TCP evidence (ISSTA 2024) confirms its techniques optimize an objective RWX does not score, using inputs RWX does not permit at runtime. [R014]
4. Retain duration-awareness WHERE IT IS SCORED: assignment (LPT), not ordering. [file 10]
5. Rejection is documented, not accidental: the research is real and good; it answers a different question.
