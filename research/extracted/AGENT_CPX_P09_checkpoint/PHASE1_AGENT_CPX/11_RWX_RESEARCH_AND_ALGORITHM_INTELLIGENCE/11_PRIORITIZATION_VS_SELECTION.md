# 11 — Prioritisation vs Selection (Tier 4) (P05 v1.0)

## 1. Definitions (VERIFIED, B03)
- Selection finds T′ ⊆ T (modification-aware).
- Prioritisation finds a permutation that maximises f, assuming testing may stop at any point. It "does not involve selection".
- Classic f = APFD (B21). The cost-aware variant (APFDc, Elbaum/Malishevsky et al.) appears in B22's reference list, metadata only.

## 2. Evidence on prioritisation (ABSTRACT+REFS level for B22; METADATA for B21, B23)
- **B22** (Cheng, Wang, Jabbarvand, Marinov, ISSTA 2024), on LRTS (21,255 CI builds, 57,437 runs, 10 Jenkins projects, average run 6.5 h):
  - 59 TCP techniques studied; 9 prior findings confirmed, 2 refuted, 3 new.
  - "prioritizing faster tests that recently failed performs the best, outperforming the sophisticated techniques" (PAPER-REPORTED).
  - I read only the abstract and reference list (the full text was not retrieved). Coverage gap U-P5-05.
- **B23** (Machalica et al., Facebook): predictive test selection learned from historical change/failure outcomes (industry, proprietary).

## 3. Transfer to RWX (INFERENCE)
| Prioritisation idea | RWX status | Reason |
| --- | --- | --- |
| Reorder within a worker (APFD) | **no value** | score = summed recorded durations; order irrelevant (08/02) |
| Recently-failed / history-based (B22 winner) | **not available / not permitted** | no failure history exists at run time; a table keyed by past failing tests per patch is P1/P2 |
| Learned change→failure model (B23) | **treated as prohibited** for the product (P5) | compressed patch→failure table |
| "Faster tests first" | useful only as a **budgeted selection** criterion | under the max-load cost, cheap tests can fill idle worker capacity at 0 cost (10 §6) |
| Risk ranking from code-map features (distance, fan-in) with global weights | ALLOWED (A7) | keys are code locations, not patches |

## 4. Where a ranking enters our objective
Only when we choose to drop tests from the safe closure (file 09 §2). Then a ranking orders tests by estimated risk per second saved. That ranking:
- must be calibrated on a blind held-out corpus (09 §3);
- may use only A7-style features;
- is evaluated against the break-even bound \(\Pr[\text{miss}] < \Delta/300\).
It is not prioritisation in the B03 sense, and the TCP literature's effectiveness results (APFD-style) do not measure what RWX pays for.
