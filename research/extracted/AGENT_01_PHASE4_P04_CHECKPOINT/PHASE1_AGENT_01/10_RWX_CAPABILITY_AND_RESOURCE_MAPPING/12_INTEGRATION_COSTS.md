# 12 — INTEGRATION COSTS

**Unit: hours of engineering time on the M4 Pro, by one focused agent, excluding
thinking already done.** Costs are our own estimates from work actually
performed, not from a table.

## 12.1 Costs of the work that is left (Phase 2)

| Call | Work | Cost | Precedent (what we already did, and how long it took) |
|---|---|---|---|
| **P4c / P8c** | branch-coverage rebuild + arc consumer | **build 65 min + 1 day** | our coverage build took 36–40 min; the process-pool correction took ~2 h of diagnosis + 30 min of code |
| **P8e** | import-time state diffing | **2 days** | our symbol index took ~1 h; the value-range and reader machinery is the hard part |
| **P8f** | operator-swap generalisation | **1 day** | Mechanism A took ~1 day including two soundness bugs |
| **P9** | held-out ground truth over ≥25 mutants | **4 h** (mostly unattended) | the oracle runner is written and validated; the coverage-map build is 40 min per run |
| **P8d** | constant-usage reachability | 2 days | — |
| **P12** | image build + verification under the scorer's flags | **1.5 h** | no Docker in this sandbox — **this is the largest unknown** |
| **P12-a** | the compliance email | **30 min** | — |
| **P14** | environment-fidelity audit (durations vs `tests.json`) | **1 h** | — |
| **P13** | insurance-tier calibration | **1 day** | — |
| **P15** | adversarial soundness review | **2 h** | — |
| **P16** | held-out expansion to ≥12 kinds | **3 h** | — |
| **P19–P21** | freeze, final pick, closing material | **2 h** | — |
| | **total** | **≈ 12–14 days of single-agent work** | **against ≈ 28 hours** |

**⇒ This is the most important number in P04, and it says the plan must be
parallel, not sequential.** Four lanes (A2 map, A3 mechanisms, A6 held-out, A5
packaging) running concurrently is the only way 28 hours covers this list.
**And the list itself must be cut**: if we can only afford three lanes, the
cut is (1) held-out ground truth, (2) the branch rebuild, (3) packaging and
first submission.

## 12.2 Cost of integrating each capability class

| Capability | Integration cost | Verification cost | Total | Verdict |
|---|---|---|---|---|
| **Our own map builders** (`brkit/`) | ~3 h each, already spent | the golden gate (0 misses) | — | **ship it** |
| **A recommended skill** (12 of them) | **0.5–2 h** each to install + first task | attribution: did the named task get done? | 0.5–2 h each | **use selectively, one at a time** |
| A **framework** | 4–8 h + permanent maintenance | — | — | **REJECTED** |
| A **model upgrade / routing change** | 0 (config) | regression on the golden gate | minutes | **free** |
| **Branch coverage** | 65 min build + 1 day consumer | golden gate + held-out | ~1.5 d | **do it** (P8c) |
| **Import-time state diffing** | 2 days | golden gate + held-out | 2 d | **do it** (P8e) |
| **Per-test forked coverage (O-12)** | 1 day + a much slower build | compare the two maps | 1 d | **only if P8c/P8e leave a hole** |
| **Docker on the M4 Pro** | 1.5 h | build + run under the scorer's flags | 1.5 h | **do it first** (P12) |

## 12.3 The cost of the *documents* we have produced, honestly

For the record, because P03's red team asked: this session's intelligence
work — five research briefs, three independent verification passes, a 48-file
dossier, a 24-call blueprint and a 100 KB report — is roughly **6–8 hours of
one agent's time**, and it produced:

- the **40-commit** discovery (which changed every ratio in every plan),
- the **three measurement traps** (which were each worth 300 s of score),
- the **≈118 s floor belief** (which moved the target),
- the **tie-break rule** (which is likely to decide first place),
- the **compliance challenge** (which is still open and must be closed by an
  email, not by more analysis).

**That is a good trade — but it is not a repeatable one, and it must stop
now.** The next 28 hours must be engineering. The red team's conclusion is
adopted verbatim in the plan: *past the oracle, more sophistication has
negative expected value.*
