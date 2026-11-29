# 10 — DEVELOPMENT-TIME VS PRODUCT-TIME SEPARATION

P04 FILE 10 | AGENT A1 | 2026-11-21 | The mandatory Mode 7 wall. Product = what runs inside the scored container (no network, 2 CPU/4 GB/3 min, read-only, 64 MB tmpfs, <=256 processes, stdout <=2 MB JSON lines, CPU-seconds charged). Everything else is development infrastructure.

## 1. The matrix (P04 Section 8, filled)

| Capability | Development-time | Product-time |
| --- | --- | --- |
| High-tier LLM reasoning | Architecture, policy calibration, red-team, audit judgment (03 file) | NOT INCLUDED - no LLM in the container (not needed; CPU-charged; adds nondeterminism + audit surface) |
| Multi-agent council | AG-1..AG-7 + Mode 1 sessions | Not assumed; nothing agent-like ships |
| Research papers | Investigate methods, cite mechanisms (08 file) | Implement the relevant ALGORITHMS (closure, LPT) as plain code |
| Skills (30 catalogue) | Agent capabilities/playbooks (02 CSV) | Not automatically embedded; product needs zero skills |
| MCP and plugins | Development tools | No runtime network dependency; none shipped |
| Harness | Build/test/evaluate loops (06 file) | Only deterministic required components: selector + maps |
| Graphs | Plan/organize (G7) | G1-G5 tables as data files; G6 as code logic |
| Memory | Dossier, ledgers, decision records (F8) | Only necessary precomputed info (maps + provenance notes) |
| Orchestration | `just` DAG, hooks, CI (F9) | Deterministic single-process execution; no orchestration framework |

## 2. Product manifest (what the container actually contains)

1. `selector.py` - stdlib + unidiff; reads /data/commits/*.patch + /data/tests.json;
   consults precomputed maps; emits one JSON line per commit; logs to stderr only.
2. Maps (plain files, total <=20 MB WITH code): file->tests coverage inversion (G2),
   module import closure (G1), fixture map (G5), optional symbol refinement (G4).
3. Nothing else. No requirements beyond unidiff (pip-declared, pure Python).

## 3. Compliance issues identified (each with control)

| # | Issue | Control |
| --- | --- | --- |
| C-1 | Banned artifacts: patch->tests or edit-kind->tests lookup tables | Every map derives from the PINNED COMMIT analysis (coverage/imports/fixtures - the explicitly permitted classes); selection at run time from live patch parsing; RULE_PROVENANCE.md documents derivation chain of every baked constant |
| C-2 | "Top entries are read" audit exposure | Derivation chains + no answer-derived tuning; AG-4 red-team before submission (P10) |
| C-3 | Same repo/commit/archive as another team = DQ (later entry) | Independent implementation; no competitor code consultation beyond public README intelligence (P03 read-only rule respected) |
| C-4 | MIT license required; repo public until results | License file from T0; no GPL/LGPL/AGPL dependencies ship (astroid, OpenMontage rejected on license grounds) |
| C-5 | stdout discipline (JSON lines only; >2 MB or non-JSON rejects; BOM breaks parsing) | Logs to stderr; no library prints; pre-submission hook checks format rules 1-8 locally (kit rules) |
| C-6 | Determinism across 3 scored runs | No timing-based heuristics, no thread races, no /tmp persistence between runs; CI byte-identical assertion |
| C-7 | CPU thrift is score | Decision = set lookups + LPT in integer ms; no subprocesses; lazy map loading; py-spy budget check; target: decision CPU within the ~2 s/batch envelope documented publicly |
| C-8 | 64 MB /tmp, read-only disk, 256 processes | No scratch-heavy strategies; single process; maps mmap/lazy-loaded |
| C-9 | Runtime network absence | Container gets --network none; nothing in the product fetches; maps are committed, not downloaded |
| C-10 | 20 MB repo cap, no submodules/LFS | Maps as plain committed files; clone sqlglot in Dockerfile (official instruction); size audit in CI |
| C-11 | Final = unseen commits, broader change kinds, 4.5 min | Conservative fallback: changed file outside tracked universe (new file, conftest, dynamic import, non-code) -> full-suite-or-superset selection for that commit (fail-safe rule) |
| C-12 | Build from nothing at finals; unpinned floats change behavior | Digest-pinned base; uv lock; no cache mounts; CI rebuild-from-scratch test |

## 4. Crossing-the-wall test (for any future proposal)

A dev-time capability may enter the product only with a written answer to all four:
(1) NECESSITY: what score delta does it buy (measured on replay)? (2) PERMISSION: is
it a permitted artifact class under the rules? (3) COST: CPU/size/determinism impact
under the run envelope? (4) AUDIT: is its derivation chain documentable? Default
answer: no.

## 5. Development-time-only inventory (never ships)

LLM orchestration, council sessions, skills/plugins/MCP, replay + mutant harness,
CI, ledgers/dossier, mutation self-audits, benchmarking, profiling.
