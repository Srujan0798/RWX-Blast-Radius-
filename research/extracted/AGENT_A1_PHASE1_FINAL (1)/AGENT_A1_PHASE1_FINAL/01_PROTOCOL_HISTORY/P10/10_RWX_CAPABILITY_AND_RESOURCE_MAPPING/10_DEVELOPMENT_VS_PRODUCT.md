# RWX Blast Radius — Development-Time vs Product-Time Matrix

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Purpose

This document defines the strict separation between capabilities used during development and what is permitted inside the submitted competition container. The competition rules explicitly prohibit network access at runtime and restrict the repository to 20 MB. All AI, agent, and research infrastructure must remain in the development layer.

---

## 2. Development-Time Layer

**Definition:** All activities, tools, models, agents, and infrastructure used to design, build, test, and refine the selector BEFORE submission.

**Characteristics:**
- Network access is available
- Multiple models and agents can collaborate
- Research papers and external resources can be consulted
- Iteration is fast and unconstrained (except by local hardware)
- No compliance restrictions beyond what the final product must meet

### Development-Time Capabilities

| Capability | Usage | RWX Application |
|---|---|---|
| High-tier LLM reasoning | Architecture design, algorithm selection, compliance review, adversarial evaluation | A1 (Strategic Architect) makes critical decisions with multi-model review |
| Multi-agent council | Task delegation, parallel investigations, cross-validation of decisions | A1–A7 agent hierarchy coordinates workstreams |
| Research papers | Algorithm validation, approach selection, risk assessment | KG-AST paper informs multi-layer fusion; TSE 2021 validates hybrid static+dynamic approach |
| Skills and tools | Agent capability augmentation, development acceleration | REA, Graphify, gstack, Caveman, Headroom, GSD activated for specific tasks |
| MCP and plugins | Development automation, tool integration | Used for local build/test orchestration; NOT embedded in product |
| Harness | Local build, test, benchmark, validate loop | build.sh, test.sh, benchmark.py, validate.py, profile.sh |
| Graph engineering | Design and construct dependency graphs | A4 builds import graph, coverage map, call graph, fixture map |
| Memory and state | Preserve decisions, sources, risks, intelligence | Dossier documents, decision ledger, risk register, source traceability |
| Orchestration | Protocol sequencing, task management, integration gates | P01 → P02 → P03 → P04 → P05 → implementation → submission |

### Development-Time Artifacts

These artifacts are produced during development but are NOT all included in the submission:

| Artifact | Included in Submission? | Reason |
|---|---|---|
| selector.py (and modules) | YES | Core product |
| Dockerfile | YES | Required by competition |
| import_graph.json | YES | Precomputed map (permitted) |
| coverage_map.json | YES | Precomputed map (permitted) |
| call_graph.json | YES (if built) | Precomputed map (permitted) |
| fixture_map.json | YES (if built) | Precomputed map (permitted) |
| build_maps.py | YES (recommended) | Reproducible build script for auditability |
| requirements-build.txt | YES | Pinned dependencies |
| README.md | YES | Documentation and compliance explanation |
| Dossier documents (08_, 09_, 10_) | NO | Development intelligence, not needed at runtime |
| Agent decision records | NO | Internal process documentation |
| Research paper PDFs | NO | External resources |
| Local test harness scripts | NO | Development tools |
| Benchmark results | NO | Development data |

---

## 3. Product-Time Layer

**Definition:** The submitted Docker image that runs on the competition infrastructure. It must be self-contained, deterministic, and compliant with all rules.

**Characteristics:**
- No network access
- 2 CPUs, 4 GB RAM, 64 MB /tmp
- Read-only disk
- User nobody
- Maximum 256 processes
- Must complete within 3 minutes (practice) or 4.5 minutes (final)
- Repository <= 20 MB

### Product-Time Components

| Component | Source | Size | Purpose |
|---|---|---|---|
| selector.py | Development-time implementation | ~5–20 KB | Main selector logic |
| patch_parser.py | Development-time implementation | ~2–5 KB | Unified diff parsing |
| test_selector.py | Development-time implementation | ~3–8 KB | Map lookup and risk stratification |
| worker_scheduler.py | Development-time implementation | ~2–5 KB | Greedy bin-packing |
| output_generator.py | Development-time implementation | ~1–3 KB | JSON output and validation |
| import_graph.json | Build-time precomputation | ~50–200 KB | Reverse import reachability |
| coverage_map.json | Build-time precomputation | ~2–10 MB | Line-to-test execution mapping |
| call_graph.json | Build-time precomputation (optional) | ~200–1000 KB | Function-to-test reachability |
| fixture_map.json | Build-time precomputation (optional) | ~10–50 KB | Fixture-to-test dependencies |
| build_maps.py | Build-time script | ~5–10 KB | Reproducible map generation |

### Product-Time Prohibitions

**Explicitly NOT permitted in the product:**
1. **AI model inference** — No LLM calls, no agent reasoning, no neural network execution
2. **Network access** — No API calls, no downloads, no external communication
3. **Dynamic code generation** — No `eval`, `exec`, or runtime code compilation from external sources
4. **Patch-specific lookup tables** — No mapping from patch content/hash to precomputed test sets
5. **Agent orchestration** — No multi-agent coordination, no task delegation
6. **Research paper consultation** — No runtime access to external knowledge
7. **Development harness** — No benchmark automation, no profiling, no validation scripts
8. **Subprocess calls to external tools** — No pytest invocation, no shell commands (unless part of the selector's own logic, but these cost CPU time)

**Why these are prohibited or inadvisable:**
- Network access is blocked by the runtime environment
- AI inference would consume significant CPU and memory
- Patch-specific lookup tables violate the rules
- Subprocess calls add CPU time to the score
- The 3-minute time limit makes complex runtime analysis impractical

---

## 4. The Translation Boundary

### How Development-Time Decisions Become Product-Time Code

```
Development-Time                          Product-Time
─────────────────────────────────────────────────────────────────
LLM architecture design        →         Python code in selector.py
Research paper algorithms      →         Concrete implementations
Graph designs                  →         JSON map files + lookup code
Agent risk decisions           →         Hand-crafted heuristic thresholds
Harness benchmark results      →         Optimized algorithm parameters
Compliance review              →         Code comments + README documentation
```

### Translation Rules

1. **All reasoning is precompiled:** The selector contains no AI, no agents, no dynamic reasoning. Every decision is encoded as deterministic code and data.

2. **Maps are precomputed and committed:** All dependency graphs, coverage data, and call relationships are generated at build time and stored as JSON files in the repository.

3. **Risk stratification is rule-based:** Instead of a learned model, the selector uses hand-crafted heuristics (e.g., "if > 3 files changed, add fallback tests") derived from research and sample analysis.

4. **Worker scheduling is algorithmic:** Greedy bin-packing with per-commit dynamic worker count selection — no learning, no adaptation.

5. **Output validation is deterministic:** The selector validates its own output against all 8 rules before printing, using hardcoded validation logic.

---

## 5. Compliance Checkpoint

### Pre-Submission Audit Questions

1. **Does the repository contain any AI model weights or inference code?**
   - Expected answer: NO
   - Verification: Search for `torch`, `tensorflow`, `transformers`, `openai`, `anthropic`, `sklearn` in requirements and code

2. **Does the repository contain any patch-to-test lookup tables?**
   - Expected answer: NO
   - Verification: Search for hardcoded mappings from patch identifiers to test numbers

3. **Does the selector make any network requests at runtime?**
   - Expected answer: NO
   - Verification: Search for `urllib`, `requests`, `http`, `socket` in selector code

4. **Are all maps buildable from the pinned commit via reproducible scripts?**
   - Expected answer: YES
   - Verification: Run `build_maps.py` in a fresh environment; verify it produces identical maps

5. **Does the repository exceed 20 MB?**
   - Expected answer: NO
   - Verification: `du -sh .` in repository root

6. **Does the selector use subprocess calls?**
   - Expected answer: NO (or minimal, justified)
   - Verification: Search for `subprocess`, `os.system`, `os.popen` in selector code

7. **Does the selector complete within 3 minutes on the sample set?**
   - Expected answer: YES
   - Verification: `time docker run ...` with competition-equivalent constraints

---

## 6. Dual-Layer Integration Summary

| Aspect | Development-Time | Product-Time |
|---|---|---|
| Intelligence | High-tier LLMs, multi-agent council, research synthesis | None — all reasoning precompiled |
| Analysis | Dynamic, iterative, research-informed | Deterministic, rule-based, map-driven |
| Network | Full access | None |
| Storage | 512 GB SSD | 20 MB repo + 64 MB /tmp |
| Compute | 24 GB RAM, M4 Pro | 2 CPU, 4 GB RAM |
| Iteration | Fast, frequent, low cost | Slow (1/hour), high cost (submission limit) |
| Validation | Harness, benchmarks, profiling | Self-validation in selector + server validation |
| Compliance | Reviewed by A7 (QA) | Hardcoded rules, deterministic behavior |

**The development-time layer's sole purpose is to produce the best possible product-time artifact.** Every capability in development must justify its contribution to the final submitted selector.
