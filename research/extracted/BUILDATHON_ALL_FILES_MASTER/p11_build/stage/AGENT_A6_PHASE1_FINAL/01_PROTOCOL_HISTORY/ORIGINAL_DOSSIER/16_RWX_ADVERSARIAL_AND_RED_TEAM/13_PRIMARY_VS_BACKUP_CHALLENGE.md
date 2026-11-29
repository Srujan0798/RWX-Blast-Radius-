# 13 — PRIMARY VS BACKUP CHALLENGE

P10 FILE 13 | COUNCIL STAGE B (all lanes contribute; RT-AG1 writes) | 2026-11-21
Protocol P10 §15. Independent assessment of the P08 PRIMARY (INTEGRAL — Bulwark union core +
L1b + L2 name graph + L2b insurance + L1f + L3 triggers + gate + M8 + fail-safe emitter) vs
the BACKUP (SENTINEL + PIVOT — three enumerated maps + content-hash union + conservative
expansion + exact scheduler). The council is NOT defending prior decisions; the ten questions
are answered from evidence, and the verdict prioritizes actual competition performance over
architectural sophistication (FINAL DIRECTIVE).

---

## 1. The ten questions (P10 §15)

| # | Question | Answer | Evidence |
| --- | --- | --- | --- |
| 1 | Is the primary unnecessarily complex? | PARTLY — yes in three places: six graph structures (two are redundant with ablation duty), the empty-plan gate's current derivation, and the LANCE machinery (OFF, corpus-gated, still carried). No, in its core: union-of-evidence + insurance + exact scheduler is the minimum shape that attacks all six score terms | 04_ §5; 06_ §2/COR-03; 02_ §4 |
| 2 | Can a simpler system score better? | A simpler system can score ALMOST AS WELL with far lower failure risk: file-oracle economics ≈ 342 s/40 vs intra-file floor ≈ 126 s/40 — the ~216 s gap is real but only collectible with zero misses AND low CPU. A simpler competitor (coverage+import union + exact W + zero CPU) plausibly lands between the two and beats us if our complexity produces a single miss or an invalid run | 13_/01 §6.2; 06_ §5 |
| 3 | Does additional analysis actually reduce test execution? | Only where measured: L2/L1b reduce seconds ONLY inside heavy selected files (their value concentrates in 4 heavy test files); everywhere else the union already dominates the plan. The honest answer: the analysis pays only if E-12 shows ≥15% duration-weighted skipping at zero misses — otherwise it is cost without score | 13_/16 §H; E-12 |
| 4 | Is the safety mechanism sufficiently conservative? | The WALL is (union + insurance + config-SUITE + fail-safe emitter). The GATE is not yet: its θ0 derivation used a full-suite constant (COR-03) and an empty plan is the only output that can produce a miss without an exception | 02_ §4.3; 06_ §2 |
| 5 | Is NameRTS-inspired analysis worth the additional work? | UNRESOLVED by design (gated): mechanism is sound and cheap at build time; sqlglot's string-registry/inheritance style may collapse its yield toward import-inflation. Verdict: keep L2 as build-time static core with module-granularity default; function-granularity only after E-12/E-14 pass | 03_ §4 |
| 6 | Is the graph representation justified? | As SEPARATE simple indexes with union at selection time — yes. As a merged/propagation system — no (rejected) | 04_ §3/§5 |
| 7 | Is a combined graph superior to separate indexes? | NO — merging couples failure modes and destroys audit provenance; separate indexes union only at M6 | 04_ §3-M1 |
| 8 | Is adaptive worker scheduling worthwhile? | Per-commit fee-aware W selection is MANDATORY (W=8 provably worse than W=4 on full suite; tiny plans prefer W=1). "Adaptive" beyond the per-commit sweep is optional; the COR-02 improvement (exact W≤2 + bounded local search) is worth up to ~2 s/commit | 06_ §3; desk arithmetic C2/C3 |
| 9 | Does the architecture fit the deadline? | The backup fits in ~1–2 dev-days; the primary needs ~5–8. Under the ~23 h clock with P0 gates, the primary fits ONLY in its corrected, simplified form and only if the backup ships first (D-016 ladder) | R-002/R-034; 09_ §4 |
| 10 | Could an apparently less sophisticated competitor outperform us? | YES — concretely: a competitor with (a) zero misses via union+insurance, (b) exact fee-aware W, (c) ~0 CPU, (d) early tie-band submission beats us IF we ship complexity that misses once (+300 s = 8.15 full-suite commits) or voids once. This is the single most important answer in the dossier | 13_/01 §6.4; 06_ §5 |

## 2. VERDICT: MODIFY PRIMARY

KEEP is rejected (three unsound or unproven components); SIMPLIFY is rejected as a wholesale
step (the union core + insurance is already the winning shape and intra-file precision is
where the remaining market share is); USE BACKUP is rejected as final posture (it forfeits
the intra-file gap ~216 s/40) but REMAINS THE SHIPPING-FIRST DEFAULT and the final
submission if gates fail. MODIFY = the 12 corrections in 15_, with these headline changes:

1. Burden-of-proof flip on precision layers: L2 function-granularity and LANCE start OFF;
   they earn their way in only through E-12/E-14/E-17 at zero misses.
2. Gate re-derivation (COR-03): θ0 from the ACTUAL defensive plan cost per commit class —
   4–18× stricter than the current constant.
3. Scheduler corrected (COR-02): exact W≤2 (bitset DP), LPT + pass-bounded local search
   W≥3; scheduler CPU budget unchanged.
4. Contract hardening (COR-05/06): directory-first enumeration; ID-keyed artifacts with
   live join.
5. Simplification duties: symbol-graph stays an A2 view (no second system); every remaining
   structure must survive its E-58/E-69 ablation or be dropped.

## 3. Evidence discipline

No benchmark result supports either architecture (nothing executed). The comparison above
uses: official kit arithmetic (VERIFIED), mechanism analysis (lanes A–I), and the P09
experimental machinery (E-11..E-155) as the ONLY path by which either design earns the final
submission slot. The council's ranking of decision criteria: zero misses > valid runs >
CPU thrift > intra-file precision > sophistication.

STATUS: STAGE B verdict recorded; cross-lane disagreements in 14_; corrections in 15_.
