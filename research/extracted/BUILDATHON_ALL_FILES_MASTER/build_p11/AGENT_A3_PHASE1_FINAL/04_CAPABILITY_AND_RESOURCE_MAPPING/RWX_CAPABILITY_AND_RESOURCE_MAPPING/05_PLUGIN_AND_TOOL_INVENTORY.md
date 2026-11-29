# 05 — PLUGIN AND TOOL INVENTORY

P04 FILE 05 | AGENT A1 | 2026-11-21 | Verified tooling for Phase 2, separated by layer. Evidence classes: VERIFIED AVAILABLE = operating in our environments; PUBLICLY AVAILABLE = repo/service verified public, our operation not yet demonstrated; COMPATIBLE = documented environment fits; UNTESTED = not demonstrated; RECOMMENDED / REJECTED = Phase 2 verdict with reason.

## 1. Product-time dependency whitelist (competition container)

| Dependency | Version evidence | License | Why permitted | Alternative |
| --- | --- | --- | --- | --- |
| Python stdlib (json, sys, pathlib, math, sqlite3 if needed) | Base image python:3.13-slim (digest-pinned) | PSF | Zero risk, zero cost, deterministic | - |
| unidiff 1.0.1 (unified-diff parser) | PyPI, last upload 2026-09-15; py>=3.9; pure Python, zero deps | MIT | The stdlib has NO diff parser (difflib only emits diffs); correct parsing is recall-critical | Hand-rolled line parser (T1 A/B decides; default unidiff if it parses all 30 sample patches + mutants cleanly) |

Product-time ban list (with reasons): astroid (LGPL-2.1 - avoid shipping; also unnecessary
at run time), PyCG (PyPI-stale 2023; maintained version needs py>=3.12 + checkout install;
69.9% recall - build-time refinement only), LibCST (heavy native wheel - build-time only,
and even there ast suffices), pytest/coverage/grimp (dev/build-time), anything with network,
subprocess spawning, or nondeterministic output. Every ban = smaller CPU + audit surface.

## 2. Build-time tooling (inside the free 10-minute build window; not shipped in the decision path unless whitelisted)

| Tool | Verified facts | License / py | Maintenance | Fit verdict |
| --- | --- | --- | --- | --- |
| coverage.py 7.17.4 | branch coverage arcs; SQLite data; `--parallel-mode` + combine; `dynamic_context = test_function` gives per-test contexts | Apache-2.0 / >=3.11 | last upload 2026-11-20, 202 releases | RECOMMENDED - the pivotal map (G2) in ONE suite run |
| grimp 3.20 | queryable import graph of a package | BSD-2 / >=3.11 | 2026-11-13, 55 releases | RECOMMENDED - G1 import graph |
| modulefinder (stdlib) | script import scan | PSF | stdlib | SUPPORT - conservative cross-check of grimp |
| ast (stdlib) | AST parse for defs/imports | PSF | stdlib | RECOMMENDED - symbol extraction, zero deps |
| PyCG | static call graph; 0.38 s/kLoC, precision ~99.2%, recall ~69.9%; repo archived 2023, revived 2026; PyPI stale (0.0.8), new version py>=3.12 checkout-only | Apache-2.0 | mixed signals | CONDITIONAL - optional G4 refinement at build time; never a safety mechanism |
| LibCST 1.9.0 | lossless CST | MIT / >=3.9 | 2026-08-11 | REJECT (build-time too) - ast suffices; wheel weight without benefit |
| astroid 4.3.4 | AST + inference | LGPL-2.1 / >=3.10 | 2026-10-08 | REJECT - license + inference unneeded |
| jedi 0.20.1 | static analysis/goto/references | MIT / >=3.10 | 2026-10-12 | REJECT - heavyweight for this need |

## 3. Dev-time sprint tooling (MacBook + coordination environment)

| Tool | Evidence class | Verdict | Reason |
| --- | --- | --- | --- |
| Claude Code (CLI harness) | PUBLICLY AVAILABLE; features verified from official docs (subagents, hooks, skills, headless -p stream-json, MCP, model aliases) | RECOMMENDED - primary harness | Only verified harness with all five needed capabilities (hooks+skills+subagents+headless+MCP) |
| `just` (or Make) | PUBLICLY AVAILABLE, CC0/MIT | RECOMMENDED - outer deterministic DAG | Fixed-I/O recipes around every agent invocation; no workflow engine needed |
| GitHub Actions | VERIFIED free/unlimited on public repos; ubuntu-latest = native x64 4 CPU/16 GB; ubuntu-24.04-arm also free | RECOMMENDED - amd64 ground truth | Free native-amd64 build + scorer-flag smoke test; nightly + pre-submission |
| uv 0.13.9 | universal lockfile, uv sync --locked/--frozen, python pin | RECOMMENDED - reproducibility | Cross-arch lockfile arm64 dev / amd64 CI |
| Docker Desktop + Rosetta | Official docs verified; Apple Virtualization VMM required for Rosetta amd64 | RECOMMENDED (correctness only) | Timing fidelity NOT claimed by docs -> smoke signals only |
| Aider | PUBLICLY AVAILABLE; --message/Python API eval-loop pattern; git-per-edit | INCORPORATE IDEAS, not install | Design reference for the eval loop |
| Hermes Agent | PUBLICLY AVAILABLE (NousResearch/hermes-agent, MIT); self-improving skills loop | INCORPORATE IDEAS, not install | Borrowable loop concept; ops footprint too heavy |
| OpenAI Codex CLI | PUBLICLY AVAILABLE, Apache-2.0, non-interactive exec + layered hooks | INCORPORATE IDEAS, not install | Redundant next to Claude Code |
| MCP (protocol) | spec 2026-07-28; reference servers educational-grade | INCORPORATE IDEAS (selective) | Plain CLI tools cover filesystem/git; add only on a real gap |
| Gemini CLI | mid-migration (free tier moved to Antigravity 2026-06-18; enterprise-oriented) | SKIP | Transition churn + model-tuning mismatch |
| Grok CLI (community superagent-ai/grok-cli) | community, explicitly unaffiliated with xAI | SKIP | No official harness; nothing unique |
| OpenHands (Agent Canvas + SDK) | MIT; event-stream agent architecture | INCORPORATE IDEAS, not install | Heavier than a one-laptop sprint |
| DeepSeek Anthropic-compatible endpoint | PUBLICLY AVAILABLE (official docs); access UNTESTED (needs key) | CONDITIONAL cheap-tier backend | Only if principal supplies a key |
| Prefect / Dagster | PUBLICLY AVAILABLE | SKIP | Data-platform overkill |
| kit score.py + Makefile (official) | VERIFIED AVAILABLE (archived from S009) | USE DIRECTLY | The scorer's own arithmetic; basis of the replay harness |

## 4. Dev-time utilities verified in THIS coordination environment

Used for intelligence/authoring only (never product): Task subagents (7 parallel
investigations this cycle), z-ai SDK skills (web fetch/search, image tools, ASR/TTS),
browser automation, the cumulative dossier + manifest scripts. All VERIFIED AVAILABLE
by operation.

## 5. Installation-status declaration

As of P04: nothing new is installed. The Phase 2 bootstrap (T0 in file 14) installs:
Claude Code + 3 skills (Superpowers, Matt Pocock, Ponytail) via the official plugin
marketplace, uv, just, Docker Desktop config, GH Actions workflow. Each install gets a
smoke test before being trusted. Catalogue presence != installation (P04 Section 11).
