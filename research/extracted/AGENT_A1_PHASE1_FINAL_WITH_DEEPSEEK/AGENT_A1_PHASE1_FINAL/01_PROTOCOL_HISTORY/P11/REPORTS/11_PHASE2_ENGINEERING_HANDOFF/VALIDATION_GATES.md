# Phase 2 — validation gates

| Gate | Pass condition | Block condition | Evidence retained |
|---|---|---|---|
| G0: starter and contract | starter, evaluator, versions, paths and rules inventoried | unresolved scoring or entrypoint mismatch | hashes, inventory, contract |
| G1: official baseline | unchanged starter valid; scorer run reproducible; discrepancy explained | invalid output or unexplained score drift | raw output, CPU, scorer reports |
| G2: parser and inventory | all sample diffs parsed or explicitly flagged; inventory validated | silent omitted path, invalid IDs | parser tests, fuzz cases |
| G3: A+E+F correctness | no public sample failing ID omitted; fallback covers unknowns | any known failing ID omitted | recall report, candidate traces |
| G4: output contract | all lines and commits valid; deterministic | schema, uniqueness or completeness violation | independent validator |
| G5: scheduler/score | best measured k/scheduler selected on complete objective | lower simulated cost but higher total CPU/score | k-sweep ledger, CPU profile |
| G6: resource | within official wall, CPU, RSS, process, stdout and temp constraints | any official cap exceeded | container metrics |
| G7: generalization | synthetic holdouts behave conservatively; no unexplained narrow fallback | unsupported scenario narrows unsafely | adversarial test report |
| G8: compliance/license | permitted artifact provenance; no runtime network/answer leakage; licenses reviewed | unresolved prohibited dependency/metadata or secret | compliance audit, SBOM |
| G9: final release | public repo, MIT notice, reproducible build, three valid image runs, clean-room verification | any invalid run / inconsistent commit | release checklist and raw runs |

A gate may pass only with preserved artifacts and an accountable reviewer. Planned tests are not evidence of passing.
