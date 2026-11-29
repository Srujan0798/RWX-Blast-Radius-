# 01 — NINE-PART ARCHITECTURE MAPPING

P04 FILE 01 | AGENT A1 | 2026-11-21 | Each component: verified resources -> RWX engineering responsibility -> expected benefit (measurable) -> verification method. Products of this mapping feed 11_CAPABILITY_REQUIREMENT_MATRIX.csv.

## CORE MODE 1 — COUNCIL OF KANGS (independent high-capability reasoning)

- **Verified resources:** the orchestrating model + Task-subagent tiers operating in this
  coordination environment (VERIFIED AVAILABLE - seven investigations executed this
  cycle); principal-stated cloud/API-backed high-capability models on the MacBook
  (VERIFIED FACT principal-stated). GPT / Claude / Kimi / DeepSeek endpoints:
  PUBLICLY AVAILABLE, access UNTESTED - no access is claimed beyond this.
- **RWX responsibility:** adjudicate (1) selection-policy risk thresholds (the
  `expected_saved > P(miss)*300` calibration), (2) the unseen-change-kind rule set,
  (3) audit-boundary interpretation (banned-table gray zone), (4) final-entry choice.
  Independent drafts first; disagreements logged, not voted (V4).
- **Expected benefit:** catches a recall hole before it becomes a +300 s miss (~2.3x an
  entire winning batch budget at the 125-135 s level, P03 file 08).
- **Verification:** red-team minutes in the dossier; every council decision gets a
  DECISIONS.md entry; mutant-suite miss=0 as the empirical backstop.
- **What does NOT deserve premium intelligence:** map generation mechanics, CSV/ledger
  upkeep, formatting, simple tooling - routed down (03_MODEL_ALLOCATION_MATRIX.md).

## CORE MODE 2 — HIERARCHICAL MULTI-AGENT ORCHESTRATION

- **Verified resources:** Claude Code subagents + hooks + headless mode (official docs,
  R4); the A1 protocol ladder already proven through P01-P04.
- **RWX responsibility:** the seven-agent build architecture AG-1..AG-7
  (04_AGENT_RESPONSIBILITY_MATRIX.md): strategic architect, technical planner,
  research authority, critical reviewer, static-analysis/map specialist, algorithm
  engineer, benchmark & reliability operator.
- **Parallelism verdict:** safe in parallel: AG-3 (research) || AG-5 (maps) ||
  AG-7 (harness) from T0; AG-6 (selector) joins after the map contract is frozen;
  AG-4 (reviewer) is a gate, not a peer. Conflicts prevented by single-writer file
  ownership + append-only ledgers.
- **Expected benefit:** map generation, selector implementation, and harness build are
  independent work streams; wall-clock compression on a ~29 h budget.
- **Verification:** each AG task has an acceptance artifact checked at integration gates.

## CORE MODE 3 — RESEARCH-PAPER INTEGRATION

- **Verified resources:** R5 verified citations (Crossref/Semantic Scholar/OpenAlex/
  arXiv/PyPI direct fetches): Rothermel-Harrold safe RTS (TOSEM'97), Ekstazi (ISSTA'15,
  corrected title), STARTS (ASE'17, corrected attribution), Zhang hybrid RTS (ICSE'18),
  Meta Predictive Test Selection (Machalica et al., ICSE-SEIP'19, corrected authors),
  Graham LPT bounds (1966/1969), Weiser/Horwitz slicing, PyCG (ICSE'21),
  coverage.py docs.
- **RWX responsibility:** convert method -> rule: Ekstazi file-dependency closure ->
  the selection backbone; coverage.py dynamic_context -> the pivotal map; Graham bound
  -> LPT justification; slicing/PyCG -> build-time refinement ONLY (69.9% recall
  disqualifies it as a safety mechanism); Meta's method -> explicitly NOT transferable
  (no failure history; a trained patch->tests mapping would brush the banned table).
- **Expected benefit:** every non-obvious design choice cites a mechanism, which is
  exactly the derivation-chain documentation the audit ("top entries are read")
  demands.
- **Verification:** 08_RESEARCH_RESOURCE_MAP.md maps citation -> decision -> experiment.

## CORE MODE 4 — SKILLS, TOOLS AND PLUGINS (30 entries)

- **Verified resources:** 02_THIRTY_SKILL_AUDIT.csv (30/30 resolved; 26 FOUND, 2
  caveats, 1 duplicate pair #6/#25; all with URL, license, platform, install path).
- **RWX responsibility:** dev-time sprint tooling only: Superpowers (methodology/TDD),
  Matt Pocock Skills (engineering review, diagnosing-bugs), Ponytail (minimal-code
  discipline = the zero-CPU product ethos), anthropics/skills (skill-creator + doc
  skills). Conditional: Graphify (comprehension graphs), Archify (P08/P11 diagrams).
  24 rejections documented per item.
- **Expected benefit:** bounded - discipline and review quality, not algorithmic
  advantage. No skill touches product-time (Mode 7 wall).
- **Verification:** post-install smoke test per activated skill; activation proposals
  name the concrete task served; skip-cost documented.

## CORE MODE 5 — HARNESS AND LOOP ENGINEERING

- **Verified resources:** Claude Code (hooks/skills/subagents/headless -p stream-json;
  official docs), Aider (scripted eval loop pattern), Hermes Agent (self-improving
  skill loop idea), Codex CLI (layered config hooks idea), just/Make (deterministic
  outer DAG), GitHub Actions (amd64 oracle), MCP (protocol; selective use).
- **RWX responsibility:** the replay-eval harness (selector image -> RUN_FLAGS run ->
  kit score.py -> BENCHMARK_LEDGER row), pre-submission validation hook (format rules
  1-8 checked locally before an hourly slot is burned), CI gate.
- **Expected benefit:** every configuration A/B'd locally for the cost of minutes
  instead of burning 1-of-1 hourly submissions; submission slots reserved for
  hypothesis-level validation (R-005 mitigation).
- **Verification:** harness reproduces kit ground truth (LPT baseline ~1210.5 s local
  reproduction) before it is trusted; then gate: miss=0 required to advance a config.

## CORE MODE 6 — GRAPH ENGINEERING

- **Verified resources:** grimp 3.20 (BSD-2, active), modulefinder (stdlib),
  coverage.py 7.17.4 (SQLite, parallel mode, dynamic_context), ast (stdlib), LibCST /
  astroid / jedi / PyCG (verified, with fit caveats - see 05).
- **RWX responsibility:** seven candidate graphs G1-G7 specified node/edge/weight/
  construction/cost/benefit in 07_GRAPH_ENGINEERING_MAP.md. Product-time graphs: G1
  import graph, G2 test->source coverage map, G3 change-impact closure, G5 fixture
  map; G4 (symbol/call graph) is build-time refinement only; G6 (packing) is a
  policy, G7 (agent task DAG) is dev-time only.
- **Expected benefit:** the selection decision becomes a precomputed-reachability
  lookup; Ekstazi-grade recall with milliseconds of decision CPU.
- **Verification:** map vs full-suite replay A/B on 30 sample commits + mutant set.

## CORE MODE 7 — DUAL-LAYER INTEGRATION

- **Verified resources:** the official two-phase contract (build free/run charged -
  VERIFIED, re-fetched 10:30Z) + the Mode 4/5/6 inventories.
- **RWX responsibility:** enforce the wall in 10_DEVELOPMENT_VS_PRODUCT.md: product =
  maps (plain files, <=20 MB) + stdlib+unidiff selector + deterministic packing;
  everything else stays dev-time. Network restrictions and stdout discipline are
  design constraints, not runtime afterthoughts.
- **Expected benefit:** zero-CPU decision path worth ~10-30 s of score; rejection-proof
  packaging (burned hourly slots are unrecoverable).
- **Verification:** every product dependency justified as necessary AND permitted;
  pre-submission hook enforces the checklist (04 file of P02 dossier).

## FOUNDATION 8 — MEMORY AND STATE ENGINEERING

- **Verified resources:** the cumulative dossier itself (operational through P01-P04:
  append-only ledgers, SOURCE_REGISTER, MANIFEST sha256), git on the dev machine,
  product-side map provenance.
- **RWX responsibility:** single source of truth: no agent works from contradictory
  state; every baked constant in the product carries a derivation chain to a
  pinned-commit analysis (audit-readiness); versioned agent outputs.
- **Expected benefit:** audit survival = total-loss protection (R-012); deterministic
  rebuilds at finals (build from nothing, digest-pinned base).
- **Verification:** manifest regeneration each protocol; derivation chain reviewed at
  the AG-4 gate; grep-clean scans.

## FOUNDATION 9 — DETERMINISTIC ORCHESTRATION AND CONTROL

- **Verified resources:** the protocol ladder (P01-P04 executed in order with
  acceptance gates - verified), `just` taskfiles, Claude Code hooks as deterministic
  control points (official docs: "certain actions always happen rather than relying
  on the LLM").
- **RWX responsibility:** Phase 2 pipeline as a state machine:
  bootstrap -> maps -> selector v1 -> validate(mutants) -> package -> submit ->
  record(feedback) -> iterate -> freeze; one central authority (orchestrator) merges;
  integration gates block advancement.
- **Expected benefit:** no step skipped under clock pressure (R-002 mitigation);
  submission slots never burned on invalid output.
- **Verification:** EXECUTION_HISTORY entries per gate; failed gate = no submission.
