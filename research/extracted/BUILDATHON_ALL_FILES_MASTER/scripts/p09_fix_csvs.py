#!/usr/bin/env python3
"""Regenerate 15_/05 and 15_/14 CSVs with csv.writer so every row has uniform width.
Canonical content; fields containing commas get auto-quoted."""
import csv
from pathlib import Path

P09 = Path("/home/z/my-project/download/PHASE1_AGENT_A1/15_RWX_EXPERIMENTAL_VALIDATION")

# ---------------- 05_ARCHITECTURE_COMPARISON_MATRIX.csv (13 columns) ----------------
H5 = ["EXPERIMENT_ID","COMPARISON","ARCHITECTURE_VARIANTS","DATASET","CONSTANTS_HELD_FIXED",
      "INDEPENDENT_VARIABLE","ALGORITHM_VS_IMPLEMENTATION_CONTROL","METRICS_COLLECTED",
      "PRIMARY_METRIC","SUCCESS_THRESHOLD","FAILURE_CONDITION","DECISION_RULE","STATUS"]
R5 = [
["E-50","FAIRNESS PROTOCOL FREEZE (all comparisons)","ALL (A-G + INTEGRAL + backup)",
 "30 official sample commits + n>=100 generated-corpus patches",
 "patch set; tests.json snapshot; scoring implementation (E-21-certified local_scorer); container flags (Makefile RUN_FLAGS); hardware platform (single x86 CI class); worker-constraint code path; runtime deadline; evaluation repetitions (median of 3)",
 "none (protocol row)",
 "all variants share M1 validator M8 scheduler M9 serializer; ONLY selection logic (M3-M7) differs between variants",
 "n/a (protocol definition)","protocol accepted by AG-4 before any E-51..E-57 row runs",
 "no threshold (protocol row)","any constant not pinned -> comparisons invalid",
 "protocol row: no variant comparison may start until E-50 recorded","PLANNED"],
["E-51","A conservative file+coverage selector vs starter full-run baseline","SENTINEL vs STARTER (all-tests LPT-3)",
 "sample 30 + corpus","per E-50","selection algorithm (full suite vs L1 file/coverage plan)",
 "starter and SENTINEL share scheduler+serializer; delta is purely selection",
 "miss count; aggregate score; selection ratio; duration-weighted savings",
 "aggregate official score (simulated+penalty)","misses=0 AND aggregate < starter full-suite cost on same dataset",
 "any miss -> SENTINEL demoted from fallback floor; no saving if aggregate >= starter",
 "SENTINEL remains floor+fallback only if misses=0","PLANNED"],
["E-52","B import-based dependency selector vs A","B (import closure) vs SENTINEL","sample 30 + corpus","per E-50",
 "added import-graph layer","import graph (A3) identical build for both; only M5 accumulation differs",
 "cost delta per commit; misses; layer CPU","aggregate official score delta",
 "misses=0 AND aggregate improves vs E-51 by >= 2 s/commit median",
 "miss>0 or no improvement -> import layer re-scoped (E-61 ablation cross-check)",
 "keep import layer only on measured aggregate gain","PLANNED"],
["E-53","C AST+symbol-level selector vs B","SCRYER vs B","sample 30 + corpus","per E-50","added AST symbol layer",
 "AST artifacts (A2/A4) shared; symbol propagation only in SCRYER",
 "cost delta; misses; per-class miss matrix (E-49)","aggregate official score delta",
 "misses=0 AND aggregate improves vs E-52","miss>0 -> symbol layer restricted to file granularity",
 "adopt symbol layer only if it pays its CPU (E-58 cross-check)","PLANNED"],
["E-54","D NameRTS-inspired graph selector vs C","NAMER vs SCRYER","sample 30 + corpus","per E-50",
 "added name-graph propagation layer","name graph (A5) shared build; propagation flags differ",
 "skipping %; cost delta; misses; collision stats","aggregate official score delta",
 "misses=0 AND >=30% duration-weighted skipping (E-12/E-44 band)",
 "miss>0 -> L2 restricted; <15% skipping -> demote per 13_/16 trigger",
 "keep name layer only inside BULWARK union if standalone value < CPU cost","PLANNED"],
["E-55","E coverage+dependency hybrid: safety-first vs selective (dual design)","BULWARK vs LANCE vs {A, D alone}",
 "sample 30 + corpus","per E-50","union policy (safety-first superset vs selective intersection+insurance)",
 "same artifacts; only union/gate policy differs (M6/M7)",
 "miss matrix; cost; union overhead; fire rates","aggregate official score at misses=0",
 "BULWARK misses=0; LANCE misses=0 on designated classes AND cost < BULWARK median",
 "any BULWARK miss -> hybrid design unsafe; any LANCE miss outside designated classes -> LANCE demoted to BULWARK (D-042)",
 "BULWARK primary union; LANCE conditional on clean matrix","PLANNED"],
["E-56","F risk-aware hybrid with fallback vs E","AEGIS tier overlay on E winner","sample 30 + corpus + chaos F1-F11",
 "per E-50","tier boundaries + fallback triggers","tier rules only; base selection identical to E winner",
 "misses under chaos; widening fire rate; cost","aggregate official score under stress",
 "misses=0 WITH chaos injections AND widening fully audited",
 "any silent drop -> GATE 4 fail; over-widening > 20% commits to SUITE -> tier retune",
 "tiers adopted only with measured fire-rate and audit completeness","PLANNED"],
["E-57a","G integrated P08 stack vs all candidates","INTEGRAL vs {SENTINEL, SCRYER, NAMER, BULWARK, LANCE, AEGIS, SENTINEL+PIVOT}",
 "sample 30 + corpus","per E-50","full stack composition",
 "INTEGRAL = union of measured layers; each layer ablatable (E-58..E-69)",
 "aggregate score; misses; CPU; wall; memory","aggregate official score (median of 3)",
 "misses=0 AND aggregate <= best individual candidate AND CPU <= 10 s target",
 "any miss -> GATE 4 fail -> fallback to SENTINEL+PIVOT; CPU breach -> downgrade ladder (14_/12)",
 "promote INTEGRAL only past G1-G6; backup stays sealed meanwhile","PLANNED"],
["E-57b","ARCHITECTURE delta vs IMPLEMENTATION delta separation","INTEGRAL-fast-IO vs INTEGRAL-reference-IO",
 "sample 30","per E-50 EXCEPT serialization/CPU micro-optimizations",
 "implementation optimizations only (bitsets vs naive sets; columnar vs JSON artifacts)",
 "same selection output required (byte-identical plans); only runtime differs",
 "CPU seconds; wall; memory; plan digests","CPU seconds at identical plans",
 "plans byte-identical AND CPU delta >= 1 s/batch measured",
 "CPU delta without plan identity -> implementation change leaked into algorithm -> rerun",
 "implementation gains recorded separately from architecture gains in ledger NOTES","PLANNED"],
]

# ---------------- 14_BENCHMARK_LEDGER_SCHEMA.csv (8 columns) ----------------
H14 = ["FIELD_NAME","DATA_TYPE","UNITS","REQUIRED","FILL_RULE","VALIDATION_CONSTRAINT",
       "ILLUSTRATIVE_EXAMPLE","NOTES"]
R14 = [
["EXPERIMENT_ID","string","none","always","E-<num> per 13_ ID space; unique; append-only",
 "must exist in 13_ index; never reused","E-21","ILLUSTRATIVE ONLY - example shows format, not results"],
["COMMIT","string","none","always","commit id or RANGE or BATCH_ALL for whole-mount rows",
 "must match /data/commits ids or declared synthetic corpus id","BATCH_ALL",
 "synthetic corpus ids carry the SYN- prefix"],
["ARCHITECTURE_VERSION","string","none","always",
 "variant tag from 05_ matrix (SENTINEL; SCRYER; NAMER; BULWARK; LANCE; AEGIS; INTEGRAL; BACKUP; STARTER)",
 "must be one of the registered variant tags","INTEGRAL","STARTER = kit selector reference rows"],
["SOURCE_REVISION","string","none","always","git sha of the product repo under test",
 "40-hex or the literal kit for starter-kit rows","kit","submission rows carry the submitted commit hash"],
["DATASET","string","none","always","corpus identifier + content hash",
 "dataset hash recorded for reproducibility","SAMPLE30+a3f19c","content hash of the patch set"],
["CONFIGURATION","string","none","always","tier/layer flags in fixed order (L1; L1b; L2; L2b; L1f; L3; GATE; PIVOT)",
 "flag vocabulary is frozen; an unknown flag invalidates the row","L1+L1b+L2+L2b+L1f+GATE+PIVOT",
 "backup rows use the backup flag set"],
["WORKER_COUNT","integer","workers","always","effective non-empty workers emitted for the row",
 "1..8 after empty-worker drop per official rule","4","counts AFTER empty workers are dropped (SCORING.md rule 8)"],
["SELECTED_TEST_COUNT","integer","tests","always","size of A (selected set) for the row",
 "0..1620 for sample rows","412","ILLUSTRATIVE ONLY"],
["MISSED_TEST_COUNT","integer","tests","always","size of B minus A (failing tests not selected)",
 "0 for any promotable row; >0 is a GATE 4 blocker","0","ILLUSTRATIVE ONLY - no real value exists yet"],
["FALSE_POSITIVE_COUNT","integer","tests","always","size of A minus B against the official failing set (P0 denominator)",
 "integer >= 0","265","ILLUSTRATIVE ONLY"],
["SIMULATED_TEST_SECONDS","decimal","seconds","always",
 "sum of per-commit costs + miss penalty (ms-exact arithmetic then /1000)",
 "must equal local_scorer output exactly for the row","803.457","ILLUSTRATIVE ONLY"],
["WORKER_OVERHEAD_SECONDS","decimal","seconds","always","2000 ms x non-empty workers summed over commits",
 "integer ms so no rounding drift","68.000","ILLUSTRATIVE ONLY"],
["CPU_SECONDS","decimal","seconds","always","container CPU user+sys across all processes start-to-exit",
 "measured in the official envelope only (E-85 rule); median of 3 for submission rows","6.200",
 "ILLUSTRATIVE ONLY - make sample does NOT measure this"],
["WALL_CLOCK_SECONDS","decimal","seconds","always","real elapsed batch time per platform class",
 "never compared across platform classes","171.3","ILLUSTRATIVE ONLY"],
["PEAK_MEMORY","decimal","MB","always","cgroup memory.peak or ru_maxrss maximum",
 "4 GB cap context; 200 MB budget context","142.5","ILLUSTRATIVE ONLY"],
["OFFICIAL_SCORE","decimal","seconds","always","simulated + CPU (median of 3 for submissions) rounded floor((us+50000)/100000)/10",
 "must be reproducible from the row's other fields","809.7","ILLUSTRATIVE ONLY"],
["VALIDATION_STATUS","enum","none","always","PLANNED | RUNNING | COMPLETED | BLOCKED | RETIRED",
 "RESULT-bearing rows must be COMPLETED with execution evidence","PLANNED",
 "this whole schema ships with all rows PLANNED in Phase 1"],
["RESULT_TIMESTAMP","iso8601","none","when COMPLETED","UTC timestamp of result recording",
 "format YYYY-MM-DDTHH:MM:SSZ","(empty while PLANNED)","left empty in Phase 1 by design"],
["REPRODUCTION_COMMAND","string","none","always","exact command sequence to rebuild the row from sources",
 "must be runnable on a fresh clone per E-99","make build && make sample && python3 tools/local_scorer.py ...",
 "commands reference committed scripts only"],
["NOTES","string","none","always","free text: deviations; anomalies; decision references (D-/AD-)",
 "no invented measurements allowed in any field","illustrative row - values are format examples, not measurements",
 "ANY numeric field filled without execution evidence is a protocol violation"],
]

def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        for r in rows:
            assert len(r) == len(header), f"{path.name}: row width {len(r)} != {len(header)}"
            w.writerow(r)
    rows_chk = list(csv.reader(path.open(encoding="utf-8")))
    widths = {len(r) for r in rows_chk if r}
    assert widths == {len(header)}, f"{path.name}: widths {widths}"
    print(f"{path.name}: {len(rows_chk)} rows, widths {widths} OK")

write_csv(P09 / "05_ARCHITECTURE_COMPARISON_MATRIX.csv", H5, R5)
write_csv(P09 / "14_BENCHMARK_LEDGER_SCHEMA.csv", H14, R14)
