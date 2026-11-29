# Consolidated A1 risk register

| ID | Risk | Severity | Evidence class | Status / mitigation |
|---|---|---|---|---|
| R-01 | One missed failing test incurs +300s per commit | Critical | Verified specification fact | conservative selection; sample recall gate; fallback |
| R-02 | AST/name metadata may not be permitted | Critical | Unresolved rule interpretation | exclude until organizer clarification |
| R-03 | Python dynamic dispatch hides dependencies | High | Research-supported / theoretical | widen on reflection/dynamic imports; synthetic cases |
| R-04 | Baseline coverage incomplete for unseen paths | Critical | Verified limitation / inference | positive evidence only; never negative-prune |
| R-05 | Graph merge creates spurious or missed edges | High | Theoretical | separate provenance-bearing indexes |
| R-06 | CPU overhead erases simulated savings | High | Verified scoring rule, unmeasured product | profile official user+system CPU |
| R-07 | Starter behavior differs from Phase 1 assumptions | High | Unknown | inspect starter and reproduce B0 |
| R-08 | Unseen final changes differ from public samples | Critical | Verified evaluation design / uncertainty | synthetic holdout and fallback; no guarantee |
| R-09 | Strict JSONL contract violation | Critical | Verified specification | independent validator before stdout |
| R-10 | Runtime cap / OOM / read-only assumptions fail | Critical | Verified limits, unmeasured candidate | official-image profiling |
| R-11 | Stale metadata from wrong base revision | Critical | Theoretical | embed base SHA + content fingerprints |
| R-12 | Hidden sample-answer data leaks into product | Critical | Compliance prohibition | keep evaluation oracle outside build context; scan image |
| R-13 | Third-party dependency license incompatible | High | Unknown | SBOM + exact-version license audit |
| R-14 | Public competitive snapshot becomes stale | Low | Verified volatility | date-stamped refresh before strategy changes |
| R-15 | Seven-agent coordination slows integration | Medium | Inference | one owner per module; bounded council use |
| R-16 | Apple Silicon local measurements differ from official amd64 runtime | High | Engineering inference | official container is score authority; compare architecture |
| R-17 | No benchmark evidence yet | Critical | Verified status of dossier | P0 baseline experiment before claims |
| R-18 | Peer-agent red-team challenge incomplete | Medium | Verified branch artifact limitation | import A2–A7 reports centrally and append real disagreements |
