# 00 — EXECUTIVE SUMMARY: CAPABILITY, RESOURCE & SKILL-TO-ENGINEERING MAPPING

P04 FILE 00 | AGENT A1 | 2026-11-21 (~11:30Z) | Protocol: P04 v1.0 | Basis: seven parallel investigations (R1-R7) executed this cycle + P01-P03 cumulative dossier. All external facts URL-anchored; evidence classes per P04 Section 11. No product was built; this is the Phase 2 resource blueprint only.

## 1. What P04 established

The 30-skill catalogue, the harness ecosystem, the RTS research literature, the Python
tooling landscape, and the Apple Silicon compute plan are no longer catalogue
hypotheses (P01 status): every item now carries a verification record.

- **30/30 skill entries resolved.** 26 confidently identified repositories (all FOUND,
  all fetched directly), 2 with identification caveats (#4 Karpathy: no official repo
  exists; #7 REA: catalogue description does not match any repo found), and one
  catalogue finding: entries #6 "Agent Skills" and #25 "Anthropic Skills" are the same
  repository (github.com/anthropics/skills). Detail: 02_THIRTY_SKILL_AUDIT.csv.
- **Activation verdict: 4 RECOMMENDED, 2 CONDITIONAL, 24 REJECTED.** Recommended
  dev-time set: Superpowers, Matt Pocock Skills, Ponytail (all installable via the
  official Claude Code plugin marketplace) + anthropics/skills (document/spec skills).
  Conditional: Graphify (repo/dossier graphing; May-2026 staleness), Archify (P08/P11
  diagrams only). The 24 rejections are documented one-by-one with reasons - the
  protocol's anti-decoration rule ("a skill is included only when it improves a
  concrete task") is applied, not assumed. NOTHING is claimed installed.
- **Official contract re-verified at ~10:30Z: NO CHANGES** to any scoring value, limit,
  ban, or DQ text (S002/S005 re-fetched verbatim). One new discrepancy: the page's
  deadline prop reads 2026-11-22T17:00:00+00:00 while the displayed close is
  11:00 -05:00 = 16:00 UTC (R-019; margin policy adopted, D-021).
- **RTS literature now verified at citation level with three corrections** to P02's
  pointer-only claims (V4, non-silent): Ekstazi's ISSTA 2015 paper is "Practical
  regression test selection with dynamic file dependencies" (not "Selective
  Regression Testing at Scale"); STARTS is ASE 2017 Legunsen/Shi/Marinov (not
  "Elbaum et al. 2020"); Meta's paper is Machalica et al., ICSE-SEIP 2019 (not
  "Heron et al. 2018"). Detail: 08_RESEARCH_RESOURCE_MAP.md.
- **Compute plan verified at doc level:** Docker-on-Mac correctness flags are standard
  Engine features; timing fidelity is NOT claimed by any doc -> local numbers are
  smoke signals, GitHub Actions native x64 is the amd64 ground truth (free on public
  repos), and only the official scorer sets absolute expectations.

## 2. The central answer: what resource performs what task

| Task (RWX engineering responsibility) | Resource | Architecture | Expected benefit | Verified by |
| --- | --- | --- | --- | --- |
| Safety backbone: select every test that could break | Ekstazi-style file-level transitive closure (ISSTA 2015, verified) built from G1 import graph + G2 coverage map | Build-time map generation (free CPU); run-time = set intersection | Recall protection against the 300 s miss term; Ekstazi's own result: coarse+cheap beats fine+expensive end-to-end | Literature + Phase 2 replay A/B (miss count) |
| The pivotal artifact: test->source coverage map | coverage.py `--parallel-mode` + `dynamic_context = test_function` (SQLite), one build-time suite run (103 s) | Invert to file->tests table; committed as plain file in the 20 MB repo | Dynamic-grade precision at zero decision-time cost; single highest-leverage artifact | Phase 2: map vs replay miss=0 + score delta |
| Patch parsing | unidiff 1.0.1 (MIT, zero-dep) OR hand-rolled parser; stdlib has NO diff parser (difflib only emits) | Product-time dependency (whitelisted) | Correct changed-file/symbol extraction; fallback rule if exotic diff shapes appear | Parse all 30 sample patches + synthetic mutants |
| Worker allocation | LPT on recorded durations (Graham bound 4/3-1/(3m); m=8 => ~1.29x OPT; 28.8 s max test dominates) | Deterministic packing; try k=1..8 | 2-15 s vs naive splits; near-optimal by construction | Local scorer + arithmetic verifier |
| Decision CPU thrift | Zero-CPU design: precomputed maps, stdlib-only runtime, no subprocesses, lazy map load | Product = maps + selector only | Up to ~10-30 s of score (public configs spend 1.4-2.4 s CPU/run) | py-spy/cProfile under scorer cgroup |
| Sprint execution discipline | Superpowers + Matt Pocock Skills + Ponytail via Claude Code (hooks/skills/subagents/headless) | Dev-time only; never in product | Deterministic gates, TDD discipline, minimal-code bias | Hook fires on every submit attempt; skill review pass |
| Deterministic outer loop | `just`/Make taskfile + GH Actions amd64 CI (free, x64 native) | Wraps every agent invocation with fixed I/O | Reproducible evals; amd64 ground truth | CI run logs; nightly workflow |
| Adversarial assurance | Council of Kangs (premium tier, independent, adjudicated - no majority voting) + held-out mutant harness | AG-4 reviewer gates every submission | Recall risk surfaced before it costs 300 s | Red-team minutes logged; mutant suite miss=0 |
| Measurement backbone | Replay harness: kit score.py + 30 sample commits + ~50 synthetic mutants (>=10 change kinds) | `just` recipe; BENCHMARK_LEDGER append-only | Every config A/B'd before spending an hourly submission slot | Ledger rows; miss=0 gate |

## 3. Decision summary carried to Phase 2

1. **Architecture axis (from P02, now resourced):** build-time-free vs run-time-charged.
   P04 assigns every heavy computation (coverage, import graph, fixture map, optional
   PyCG refinement) to build time; the decision program becomes dict/set lookups + LPT.
2. **Model routing:** 3 tiers. Premium = policy thresholds, unseen-kind rule design,
   audit-boundary judgment, red-team. Standard = bounded implementation. Fast =
   mechanical validation. Council sessions: ~4-6 planned, adjudicated.
3. **Harness stack:** Claude Code (primary) + `just` (outer DAG) + GitHub Actions
   (amd64 oracle) + z-ai coordination environment (this dossier's home).
4. **Product dependency whitelist:** Python stdlib + unidiff (or hand-rolled parser).
   astroid (LGPL) and PyCG (PyPI-stale, checkout-only) are build-time-only; LibCST is
   heavy and unnecessary; nothing else crosses the wall.
5. **Clock discipline:** ~29 h to the displayed 16:00 UTC cutoff. Blueprint timeboxes
   (14_PHASE2_RESOURCE_BLUEPRINT.md) reserve the final entry decision for worst-case
   robustness, not best sample score, and land a defensible submission early (D-016).

## 4. Evidence discipline statement

Nothing in this dossier claims a skill, plugin, model, or service is installed,
connected, or paid for without direct evidence. Every external resource carries one of:
VERIFIED AVAILABLE (operating in our environment now - e.g., the coordination sandbox,
Task subagents, the dossier system itself), PUBLICLY AVAILABLE (repo/service verified
public; our access/operation not established), COMPATIBLE (documented environment
supports our platforms), UNTESTED (functionality not demonstrated by us), RECOMMENDED
(expected contribution justifies Phase 2 evaluation), REJECTED (documented reason).
Subagent findings were URL-anchored and spot-audited; subagent claims are treated as
leads until anchored, per V-rules.
