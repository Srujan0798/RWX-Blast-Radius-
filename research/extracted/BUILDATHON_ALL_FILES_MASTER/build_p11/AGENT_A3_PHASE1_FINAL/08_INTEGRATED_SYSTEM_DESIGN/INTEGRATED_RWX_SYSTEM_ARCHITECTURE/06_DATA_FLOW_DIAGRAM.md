# 06 — DATA FLOW DIAGRAM

P08 FILE 06 | AGENT A1 | 2026-11-21 | Protocol §16 item 1/6: end-to-end data flow from official inputs
to scored output, with artifact provenance and per-hop schemas (schemas defined in 07_).

## 1. Master data flow

```mermaid
flowchart TD
    subgraph SRC[Official inputs - read-only]
      TJ[(tests.json: tests[{number,id,file,seconds}], skipped[])]
      PC[(commits/<id>.patch x ~40 practice / ~60 final)]
    end
    subgraph ART[Layer A artifacts - committed at build]
      A1[(A1 coverage_reverse)]
      A2[(A2 function_ranges)]
      A3[(A3 import_graph)]
      A4[(A4 fixture_map)]
      A5[(A5 name_graph + AN t + Visible)]
      A6[(A6 checksums + top symbols)]
      A7[(A7 triggers)]
      A8[(A8 calibration)]
    end
    M1[M1 Environment] --> M2[M2 ChangeSet]
    PC --> M2
    M2 --> M3[M3 FileClasses + ElementDelta + flags]
    A6 --> M3
    M3 --> M5[M5 Evidence: L1 L1b L2 L2b L1f L3]
    A1 --> M4[M4 index queries]
    A2 --> M4
    A3 --> M4
    A4 --> M4
    A5 --> M4
    A7 --> M7
    M4 --> M5
    M5 --> M6[M6 Selection S + audit]
    M6 --> M7[M7 FinalPlan]
    A8 --> M7
    M7 --> M8[M8 Workers]
    TJ --> M8
    M8 --> M9[M9 JSON line]
    M9 --> OUT[(stdout)]
    M10[M10 guard] -.-> M2
    M10 -.-> M9
```

## 2. Hop-by-hop schema summary (full definitions in 07_ §3)

| From → To | Payload | Size class |
| --- | --- | --- |
| tests.json → M1 | 1,620 entries + skipped | ~200 KB |
| artifacts → M1/M4 | A1..A8 binary | ≤ ~11 MB |
| patch → M2 | ChangeSet (files, hunks, statuses) | KB-scale |
| M2 → M3 | ChangeSet object | in-memory |
| A6+M2 → M3 | ElementDelta (changed element ids, structural flag) | ≤ 100s of ids |
| M3+M4 → M5 | Evidence bitsets ×6 layers + tier masks | 203 B per bitset |
| M5 → M6 | Evidence | — |
| M6 → M7 | Selection (bitset + audit record) | — |
| M7 → M8 | FinalPlan (bitset or SUITE or EMPTY) | — |
| M8 → M9 | list[list[int]] (≤8 lists) | ≤ ~8 KB |
| M9 → stdout | JSON line | ≤ ~8 KB; batch ≤ ~0.5 MB |

## 3. Evidence-flow detail (the audit trail — selection must be auditable, protocol §3 M6)

Every selected test carries machine-checkable provenance recorded in the Selection audit record:
`{test_id: [layer_hits]}` where layer ∈ {L1_COVERAGE, L1B_FUNCTION, L2_NAME, L2B_IMPORT, L1F_FIXTURE,
L3_TRIGGER, R_RULE, SELF_TEST_FILE, DEFENSIVE_FLOOR, FULL_SUITE}. The audit record enables E-13
efficiency measurement, E-18 ablation attribution, and the "top entries are read" review (14_ §2).

## 4. Flow invariants (checked by M10)

1. Every commit id in /data/commits appears exactly once in output.
2. Union of all layer bitsets ⊆ valid test numbers (skipped tests are never referenced — they have
   no numbers; numbers 0..N-1 only).
3. No duplicate test numbers across workers (bitset construction guarantees).
4. ≤ 8 non-empty worker lists emitted (M8 range).
5. stdout contains ONLY the JSON lines (stderr otherwise).
6. Every failure path lands on a legal plan (AD-12 ladder, 13_ §3).
