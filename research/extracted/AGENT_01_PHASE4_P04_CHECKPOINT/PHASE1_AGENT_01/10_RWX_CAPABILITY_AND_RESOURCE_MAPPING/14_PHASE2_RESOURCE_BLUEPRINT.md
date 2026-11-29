# 14 — PHASE 2 RESOURCE BLUEPRINT

**The plan, in the time we actually have.** Now ≈ **2026-11-21 11:35 UTC**;
the cut-off is **2026-11-22 16:00 UTC** ⇒ **28 h 25 m**.

> **P04's blunt recommendation: this is the last Phase 1 protocol.** The
> intelligence is done — the scoring model is cross-verified, the compliance
> boundary is understood, the competitive landscape is mapped, the resources
> are audited. **Every hour after this one must either close a commit or
> protect the score.**

## 14.1 The four lanes

| Lane | Owner | Work | Parallel because |
|---|---|---|---|
| **L1** | A2 coverage engineer | **branch-coverage rebuild** (P8c) + the environment-fidelity audit (P14) | touches only the map builder and the map files |
| **L2** | A3 graph engineer | **import-time state diffing** (P8e) + **operator-swap generalisation** (P8f) | touches `brkit/equivalence.py` and a new fingerprint module |
| **L3** | A6 test writer / benchmark operator | **held-out ground truth** (P9) + **mutation expansion** (P16) + the ledger | needs only the pinned tree and the mutation generator — **no product code** |
| **L4** | A5 systems engineer | **the Docker image on the M4 Pro** (P12) + the **compliance email** (P12-a) + the final pick | touches the packaging, not the algorithm |
| — | A1 chief architect | the **submission-time rule**, the gates, the final pick, the README | owns scope; writes no code |
| — | A7 adversarial reviewer | attacks the map's soundness and the selector's edge cases | independent; reads the artefacts, not the author's reasoning |

**A4 (implementation) merges from L1/L2 behind the golden gate.** A7 reviews
each merged mechanism.

## 14.2 The hour-by-hour

| Window (T+ offset → UTC) | L1 | L2 | L3 | L4 | A1 |
|---|---|---|---|---|---|
| **T+0:00–0:30** (11:10–11:40) | start the branch rebuild (40 min, unattended) | build the import-time fingerprint | mint the mutation set (38 already minted) | **the compliance email goes out NOW** (30 min) | set the gates; **cut the list if needed** |
| **T+0:30–1:50** (11:40–13:00) | branch map → converter | fingerprint the pinned tree | run the oracle over ≥12 mutants | **build the image on the M4 Pro**; verify under the scorer's flags | review the first branch deltas |
| **T+1:50–3:50** (13:00–15:00) | arc consumer + deltas | diff the fingerprint; implement the reader refinement | more mutants; the first miss-rate numbers | CPU measurement; repo-size check | A7's first adversarial pass |
| **T+3:50–5:50** (15:00–17:00) | merge via the gate | merge via the gate | 25+ mutants labelled | **SUBMIT CANDIDATE #1** (the timestamp is the point) | A7's review of the merge |
| **T+5:50–9:50** (17:00–21:00) | **second coverage build if needed** | operator-swap generalisation | expand to 12+ kinds | second submission if better | decide the insurance tiers from the miss rates |
| **T+9:50–13:50** (21:00–01:00) | held-out verification of L2's merge | held-out verification of L1's merge | held-out ground truth complete | — | A7's full soundness review |
| **T+13:50–17:50** (01:00–05:00) | the remaining hot commits | the remaining hot commits | regression tracking | — | **mid-point gate: are we under 130 s scaled?** |
| **T+17:50–21:50** (05:00–09:00) | operator-swap / residual precision | import-time residual | — | — | — |
| **T+21:50–24:50** (09:00–12:00) | freeze candidate | freeze candidate | final regression | final image | **freeze** |
| **T+24:50–27:50** (12:00–15:00) | — | — | — | — | README, provenance, the final pick under the 1 s band |
| **T+27:50–28:50** (15:00–16:00) | — | — | — | — | **cut-off** — pick the entry, bank the timestamp |

## 14.3 The gates, and what happens when one fails

| Gate | When | If it fails |
|---|---|---|
| **G-map** | T+1:50 | the branch rebuild did not produce a usable map → fall back to the current map; L1 pivots to the environment-fidelity audit |
| **G-0miss** | every merge | the merge is rejected; the lane fixes it. **A merge that misses is never taken.** |
| **G-score** | T+13:50 | we are not on pace for < 130 s scaled → **cut scope**: drop the operator-swap generalisation and the residual precision work, and spend the hours on the held-out set and the compliance ruling instead |
| **G-heldout** | T+2:50 | fewer than 25 mutants labelled → extend the mutation generator rather than label fewer; the held-out number is worth more than any precision work |
| **G-image** | T+1:50 | the image does not build on the M4 Pro → **switch to the remote amd64 builder immediately** (do not debug locally) |
| **G-rule** | T+0:30 (11:40) | the email is not sent → send it; it is the cheapest action with the largest tail-risk reduction |
| **G-final** | T+24:50 (12:00) | the final candidate is not better than the first submission → **submit the earlier entry** (within 1 s, the earlier wins) |

## 14.4 The resource allocation in one table

| Resource | Allocated to | Hours | Must not be spent on |
|---|---|---|---|
| **A1 (chief architect)** | scope, gates, the tie-break rule, the final pick | ~25 (spread) | writing code |
| **A2 (coverage)** | the branch map, the fidelity audit | ~15 | anything but the map |
| **A3 (graph)** | the two mechanisms | ~22 | changing the map format |
| **A4 (implementation)** | merging, the selector | ~12 | redesign |
| **A5 (systems)** | the image, the email, the final packaging | ~10 | the algorithm |
| **A6 (test/benchmark)** | the held-out set, the ledger, the snapshotter | ~12 | product code |
| **A7 (adversarial)** | the soundness review, the edge cases | ~8 | fixing anything itself |
| **the 12 recommended skills** | whoever has the matching task | ~10 total | anything without a named task |
| **the 18 rejected/untested skills** | — | **0** | — |

## 14.5 The three sentences to remember at 03:00 tomorrow

1. **One miss is 300 s. Never trade recall for speed.**
2. **Past the oracle, more sophistication has negative expected value.** When we
   are under ~126 s scaled, stop optimising and bank the timestamp.
3. **The target is the oracle (≈118–126 s scaled), and the tie-break is by
   submission time** — so submit the best validated candidate **early**, and
   at the cut-off pick the earlier entry if it is within 1.0 s of the best.
