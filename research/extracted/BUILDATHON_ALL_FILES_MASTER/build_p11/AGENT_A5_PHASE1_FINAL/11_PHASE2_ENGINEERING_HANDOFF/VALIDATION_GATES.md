# VALIDATION GATES (P11 §10.F) — first milestones to a competitive submission

Authoritative: 09_EXPERIMENTAL_VALIDATION/12_ACCEPTANCE_GATES.md (G1-G7 with criteria,
evidence bindings, task bindings). Never waived: gate failures fall back to the last
green configuration (D-052, R-034).

| Gate | What must hold | On failure |
| --- | --- | --- |
| G1 Environment | container builds (x86 CI, digest-pinned); runs as nobody 65534, HOME=/tmp; no-network run; repo <= 20 MB, MIT + attribution | fix environment before ANY other work |
| G2 Contract | I-01..I-09 + O-01..O-11 batteries green; byte-identity serialization; <= 8 workers, dedup | NO submission of any kind |
| G3 Correctness | `make sample` 0 misses; simulated in the ~1,210.47 s band; 30/30 replay tables; no untested load-bearing assumptions | fix interpretation before comparisons |
| G4 Safety | miss matrix all zeros for submitted config; chaos -> widening + audit reasons, 0 silent drops; fallback ladder legal | demote per D-042 (LANCE -> BULWARK -> SENTINEL-equivalent -> SUITE floor); NEVER waived for score |
| G5 Performance | CPU <= 10 s target / 20 s cap; RSS <= 200 MB; wall <= 3.6 min (>= 20% margin); replay < 1,614.1-band | THRIFT artifact downgrade ladder; else backup stack |
| G6 Generalization | leave-one-category-out 0 misses; overfit audit 3/3 clean (no prohibited lookup tables) | narrow claims; superset laws only |
| G7 Reproducibility | determinism battery green; manifest/checksums verified; submission record complete | re-seal; re-verify |

Milestone ladder for Phase 2 start: G1 -> G2 -> G3 (baseline) -> G4 (SENTINEL+PIVOT
submission 1) -> G5 (competitive target) -> G6 (unseen-kind confidence) -> G7 (freeze).
