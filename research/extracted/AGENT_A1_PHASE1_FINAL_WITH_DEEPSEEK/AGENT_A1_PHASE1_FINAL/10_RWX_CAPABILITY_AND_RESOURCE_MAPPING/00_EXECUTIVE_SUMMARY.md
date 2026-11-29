# P04 — Executive Capability & Resource Blueprint

**Agent:** AGENT_01 — Independent Competition Selector & Strategic Analyst  
**Target:** RWX — Blast Radius only  
**Protocol:** P04 v1.0  
**Snapshot:** 2026-11-21  
**Phase boundary:** Research and resource mapping only. No starter archive was opened or executed; no product code or benchmark was created.

## 1. Executive finding

Our useful advantage is not “30 plugins” or “seven models”. It is a controlled pipeline that converts high-quality reasoning into a small, reproducible, testable RWX artifact:

1. **High-tier models** resolve hard design questions, investigate research, and red-team risky test omissions.
2. **Specialist and mid-tier agents** perform bounded source inspection, static-analysis implementation, test writing, and documentation.
3. **Skills** provide repeatable development procedures (TDD, debugging, code review, architecture mapping); they are not product dependencies.
4. **Harness and deterministic scripts** maintain work ownership, clean worktrees, tests, build checks, logs, and score records.
5. **Base-repository graph and baseline maps** can describe code structure and allowed test/fixture relationships. Patch-specific answer tables are prohibited.
6. **The actual product** should be a compact deterministic selector and worker assigner, offline at runtime, not an embedded LLM council.

The official challenge documentation describes a 20 MB repository limit, build-time allowance of 4 CPUs/8 GB/10 minutes, runtime allowance of 2 CPUs/4 GB, no network, read-only filesystem, 64 MB `/tmp`, `nobody`, ≤256 processes, 2 MB stdout, and a practice/final time cap. Reconfirm exact values against the current scorer before Phase 2; the existing P02 technical specification records these constraints. See `../08_OFFICIAL_COMPETITION_INTELLIGENCE/02_RWX_BLAST_RADIUS_SPEC.md` and `07_SCORING_AND_FINAL_EVALUATION.md`.

## 2. Highest-value development resources

| Priority | Resource | Why it maps to RWX | Proposed action |
|---|---|---|---|
| P0 | Official scorer + reproducible local harness | Only the scorer defines success; prevents optimizing intuition | Inspect in Phase 2; make authoritative |
| P0 | Superpowers | TDD, systematic debugging, verification, subagent workflows | Selectively activate for implementation |
| P0 | Matt Pocock Skills | TDD, diagnosis, codebase design, task graph, parallel subagents, code review | Select workflows that do not duplicate Superpowers |
| P0 | Graphify **or** Understand Anything | Maps files/functions/imports/relationships for codebase comprehension | Evaluate one first; retain one as optional second opinion |
| P0 | A small deterministic harness + Git/worktrees | Stable state, test and build records, integration gates | Build lightweight project-specific development tooling in Phase 2 |
| P1 | ECC selected subset | Cross-harness skills/agents/hooks/memory patterns | Audit its features; do not install its whole surface by default |
| P1 | Addy Osmani Agent Skills | Portable engineering skills including review/TDD | Select individual skills if useful and host-compatible |
| P1 | Karpathy Skills + Ponytail | Simplicity, surgical diffs and goal-driven verification | Adopt as concise guardrails; avoid competing always-on prompt layers |
| P1 | Claude-Mem or Git-backed records | Session continuity | Prefer Git-backed source-of-truth first; memory is optional and advisory |
| P2 | Archify / Diagram Design | Human-readable architecture diagrams | Use only for planning/hand-off; no score effect by itself |
| P2 | Last 30 Days / Agent Reach | External public research | Optional P03/P05 research only; not part of product |

All 30 catalogue items are audited in `02_THIRTY_SKILL_AUDIT.csv`. Public repository existence is not proof of installation. **No skill or plugin was installed or tested on the user's Mac in this protocol.**

## 3. Product-time priorities

For the submitted artifact, resources that plausibly affect score are:

- Parser for unified diffs and changed-file/changed-symbol extraction.
- Static baseline repository structures (imports, definitions, calls if soundly resolved).
- Allowed test-to-source coverage and fixture relationships derived from the pinned baseline.
- Conservative impact propagation to candidate tests.
- Cost-aware test grouping across up to eight workers.
- Strict output validator and bounded runtime initialization.

The scoring trade-off is not simply “run fewer tests”. A missed commit incurs 300 simulated seconds; selected test loads, two seconds per active worker, and total CPU time also count. Eight workers are a cap, not a default. See P03 `08_SCORE_ECONOMICS.md`.

## 4. Nine-part operating architecture — recommended placement

| Architecture element | Development-time | Product-time |
|---|---|---|
| 1. Council of Kangs | Independent designs, review and red-team | No remote model dependency assumed |
| 2. Hierarchical agents | Research, coding, tests, review | Not embedded; deterministic modules only |
| 3. Research integration | Papers → technical hypotheses → acceptance tests | Only implemented algorithms/structures |
| 4. Skills/tools/plugins | Reusable developer procedures | Not copied into executable unless code is truly needed and licensed |
| 5. Harness/loops | Build/test/score/trace/refine | Small input→select→schedule→JSON pipeline |
| 6. Graph engineering | Explore source/test relationships | Static baseline maps + runtime traversal as permitted |
| 7. Dual-layer integration | Govern separation | Offline compact binary/code + data maps |
| 8. Memory/state | Git records and optional session memory | Small, immutable baseline artifacts only; no remote memory |
| 9. Deterministic control | Ownership, DAG, retries, gates | Deterministic execution and bounded scheduling |

## 5. Hardware conclusion

The M4 Pro/24 GB/512 GB machine is suitable for source inspection, agent coordination, local Python work, test harness authoring and integration. It is not the authoritative performance environment. Apple Silicon is ARM64; the competition image is Linux/amd64. Docker documents QEMU emulation as convenient but potentially much slower for compilation/compression-heavy work. Use amd64 CI/remote runner or competition-like scoring container for final timing, and cap CPU/RAM to the competition limits where possible. GitHub-hosted public Linux x64 runners are documented as 4 CPU/16 GB; that is not automatically equivalent to RWX runtime. See `09_HARDWARE_AND_COMPUTE_PLAN.md`.

## 6. P04 decisions

- Do not install all 30 skills.
- Do not run multiple overlapping harness frameworks in parallel without a measured reason.
- Treat Graphify and Understand Anything as alternatives until a small source-map quality comparison justifies both.
- Use the existing primary IDE/harness already available to the team; do not migrate the entire workflow mid-competition solely for trend adoption.
- Use a Git-backed, versioned decision/evidence/task state as the authoritative memory. Any agent memory service remains secondary.
- The product must not require network access, cloud models, plugin services, or runtime skill loading.
- No patch→failing-test or edit-kind→failing-test lookup table. Baseline-derived static maps are distinct from memorized patch answers; keep provenance and derivation auditable.

## 7. What remains for Phase 2

1. Inspect actual starter archive, README, scorer and sample data locally.
2. Verify exact current allowed/prohibited map boundaries in the starter/scoring files.
3. Run the starter to reproduce its baseline.
4. Compare Graphify versus Understand Anything on the pinned codebase, checking missed edges and false edges.
5. Establish baseline coverage maps only through permitted build-time procedures.
6. Implement the smallest deterministic proof-of-work and measure recall, simulated seconds, CPU, memory, startup and artifact size.

P04 does not assert that any candidate algorithm improves the score. All expected benefits require Phase 2 measurement.
