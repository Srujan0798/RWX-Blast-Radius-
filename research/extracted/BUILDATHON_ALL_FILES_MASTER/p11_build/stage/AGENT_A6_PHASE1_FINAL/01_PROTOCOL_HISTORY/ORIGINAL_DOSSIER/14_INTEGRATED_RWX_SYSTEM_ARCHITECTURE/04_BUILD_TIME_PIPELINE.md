# 04 — BUILD-TIME PIPELINE AND ARTIFACT REGISTER

P08 FILE 04 | AGENT A1 | 2026-11-21 | Protocol §3 Layer A: all pre-runtime operations; per-artifact
specification with the §3-required fields (filename, purpose, structure, generation, inputs, size,
runtime consumer, compliance). Budget: build = 10 min / 4 cores / 8 GB / network (VERIFIED).

## 1. Pipeline steps

| Step | Operation | Output | Owner | Gate |
| --- | --- | --- | --- | --- |
| B1 | Verify + clone sqlglot at pinned commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` | /workspace/sqlglot | AG-7 | digest asserted |
| B2 | Install exact labeled environment (`requirements.lock` first — kit README warning; sqlglot on PYTHONPATH) | env | AG-7 | import check |
| B3 | Static pass: one AST + bytecode walk over the pin (module scan, symbol tables, import edges incl. conditional/dynamic-site flags, bytecode checksums, top-level symbol table, string-literal registry edge scan, dynamic-construct audit) | A3, A5(edges), A6, A7 | AG-5 | E-12 build checks |
| B4 | Labeled suite run ×1: coverage.py `dynamic_context=test_function` + branch; per-test file sets, function-range join, per-test used-name capture (AN[t]), Visible sets | A1, A2, A5(AN[t], Visible) | AG-5 | E-11 |
| B5 | Fixture closure: pytest collection → fixture → dependent test files (incl. conftest chains) | A4 | AG-5 | E-17 conftest class |
| B6 | Calibration on dev/build synthetic corpus (mutation-class patches; full-suite ground truth at build = free) | A8 | AG-3 (rules) + AG-5 (compute) | E-04/E-08 |
| B7 | Compact columnar serialization of A1..A8 (magic, version, row checksums) | maps/*.bin | AG-5/AG-6 | format test |
| B8 | Validation: integrity replay; 20-test spot-check vs manual traces; changed-element diff vs known sample patches (zero false negatives) | validation report | AG-7 + AG-4 | g2 (P06) |
| B9 | Packaging: artifacts world-readable (kit README trap), size budget assert, Dockerfile finalize (digest-pinned base, no cache mounts) | image | AG-7 | g4 |

## 2. Artifact register (protocol §3 Layer A required fields, per artifact)

**A1 `maps/coverage_reverse.bin`** — file-id → bitset of tests whose recorded run covered it (+ per-test
file-set masks). Structure: string table (paths) + array of (file_id → varint run of test ids) + per-test
masks. Generated: B4. Inputs: labeled run. Size est. 0.3–0.8 MB (E-11 measures). Consumer: M4
`coverage_hits`. Compliance: VERIFIED-permitted (enumerated map type; S002 L29).

**A2 `maps/function_ranges.bin`** — file-id → [(start,end,symbol_id)] + symbol_id → test bitset. B4 join
(AST ranges ∩ line coverage). Size 0.5–1 MB. Consumer: M4 `symbol_hits` (L1b). Compliance: derived from
A1 + pin AST (D-039 class, documented chain).

**A3 `maps/import_graph.bin`** — module-id → imports; module-id → transitive importing test-file masks.
B3. Size ~0.1 MB. Consumer: M4 `importers` (L2b + insurance rule). Compliance: VERIFIED-permitted
(enumerated).

**A4 `maps/fixture_map.bin`** — fixture-id → dependent test masks. B5. Size ~0.1 MB. Consumer: M4
`fixture_hits` (L1f). Compliance: VERIFIED-permitted (enumerated).

**A5 `maps/name_graph.bin`** — element table (module/class/function/module-var), name table, Def/Use
edge lists (incl. string-literal registry edges), per-test used-name masks AN[t], per-test Visible masks.
B3+B4. Size 3–8 MB (largest artifact; E-12 measures). Consumer: M4 `reachable`/`tests_for_names` (L2).
Compliance: pin-derived static analysis + sanctioned labeled run; broad-reading note + drop-ladder (UQ-23).

**A6 `maps/checksums.bin`** — per-file content hashes; per-element bytecode checksums; per-file top-level
symbol table (kind, qualname, arity). B3. Size ~0.5 MB. Consumer: M3 `changed_elements` + structural
delta + import-safety proof. Compliance: pin content fingerprints (no failure info).

**A7 `maps/triggers.bin`** — dynamic-construct sites (dynamic imports, getattr registries, shared-var
writers, eval/exec, module `__getattr__`, conditional imports) with tier {MODULE, DIR, SUITE}. B3 audit.
Size ~0.05 MB. Consumer: M7 `expand_trigger` (L3). Compliance: pin-derived audit.

**A8 `maps/calibration.bin`** — θ0 (or unset), P̂ + Wilson intervals, corpus provenance, per-class rows.
B6. Size ~1 KB. Consumer: M7 `gate`. Compliance: dev-time corpus only; no per-patch mappings (D-039).

Explicitly NOT generated: any patch-specific failure-test mapping; any kind-of-edit→tests table;
anything derived from sample answers at build time beyond aggregate calibration statistics (D-039).

## 3. Build budget arithmetic (TECHNICAL INFERENCE, E-gates verify)

Labeled suite run ≈ 103 s recorded duration + instrumentation overhead (paper band ~10%, NameRTS S035)
≈ 2 min on 1 core; B3 walk ≈ seconds; B5 ≈ seconds; B6 corpus builds spread across builds (E-04
timebox). Total well inside 10 min / 4 cores. Failure of any build step = documented downgrade
(B8 report), never silent omission (13_ §2).

## 4. Reproducible packaging (protocol §3 item 14)

Digest-pinned base image; `requirements.lock` installed verbatim (kit README: sqlglot's own
`pip install -e .[dev]` picks newer versions — NOT used); no cache mounts; artifacts committed as
plain files (no LFS/submodules); `chmod` for `nobody`; final rebuild after cutoff must reproduce
bit-identical artifacts (B8 replay check on rebuild = the audit story).
