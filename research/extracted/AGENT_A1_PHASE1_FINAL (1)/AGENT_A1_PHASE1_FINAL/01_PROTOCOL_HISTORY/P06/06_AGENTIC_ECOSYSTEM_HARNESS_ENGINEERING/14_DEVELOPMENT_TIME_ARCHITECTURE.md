# Development-Time Architecture

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Purpose

The development-time architecture describes the tools, workflows, and infrastructure used to build the RWX submission. It is distinct from the product architecture (the code that runs in the Docker container). This document ensures the team can work efficiently and safely during the remaining ~35 hours.

---

## 2. Development Environment

### Primary Tools
- **Code Editor:** Claude Code (primary), VS Code (secondary)
- **Version Control:** Git with feature branch workflow
- **Testing:** pytest for unit tests, official evaluator for integration tests
- **Build:** Docker for containerized builds
- **Documentation:** Markdown in the dossier
- **Task Tracking:** Dossier files and execution history

### Repository Structure (Development)
```
rwx-blast-radius/
├─ src/
│   ├── selector.py
│   ├── patch_parser.py
│   ├── selection.py
│   ├── risk_stratifier.py
│   ├── scheduler.py
│   ├── validator.py
│   └── loader.py
├── maps/                    # Precomputed maps (generated at build time)
├── tests/
│   ├── test_selector.py
│   ├── test_patch_parser.py
│   ├── test_scheduler.py
│   └── test_validator.py
├── experiments/
│   ├── e1_coverage_build.py
   ├── e2_import_recall.py
│   ├── e3_coverage_recall.py
│   ├── e4_multi_layer_fusion.py
│   ├── e5_risk_calibration.py
│   ├── e6_name_rts_pruning.py
│   ├── e7_worker_scheduling.py
│   ├── e8_coverage_granularity.py
│   ├── e9_call_graph_marginal.py
│   ├── e10_synthetic_patches.py
│   ├── e11_output_validation.py
│   └── e12_docker_reproducibility.py
├── docker/
│   ├── Dockerfile
│   └── build.sh
├── data/
│   ├── sample_commits/       # 30 sample patches and answers
│   └── sqlglot/              # Pinned commit checkout
└── dossier/                  # Link to PHASE1_AGENT_NAMAZU_RESEARCH_01
```

---

## 3. Development Workflow

### Branch Strategy
- `main`: Production-ready code. Only merged via quality gate.
- `feature/XXX`: Individual feature branches (e.g., `feature/coverage-map`, `feature/name-rts`)
- `experiment/XXX`: Experiment branches (e.g., `experiment/e4-fusion`)
- `hotfix/XXX`: Critical fixes (e.g., `hotfix/validation-bug`)

### Commit Message Convention
```
[AGENT] [TYPE] Brief description

Detailed explanation if needed.

Refs: P07-XX, E#
```
Types: FEAT, FIX, TEST, DOCS, REFACTOR, EXPERIMENT

### Code Review Process
1. Developer (A4/A5) creates feature branch and implements change
2. Developer runs unit tests and smoke tests
3. Developer submits PR with description and test results
4. Quality Gate (A2) reviews code for correctness, compliance, and style
5. Orchestrator (A6) approves merge if experiments pass
6. Submission Agent (A3) rebuilds Docker image after merge

---

## 4. Development Speed Principles

1. **Build maps once, reuse everywhere.** All map generation happens in the build script. Runtime code only reads maps.
2. **Unit tests for every module.** Every Python file in src/ has a corresponding test file.
3. **Smoke test before every commit.** Run selector on 3 sample commits in < 30 seconds.
4. **Experiments are code, not notebooks.** Every experiment is a Python script that can be run from the command line with a single command.
5. **Log everything during development.** DEBUG-level logging is enabled in development. INFO-level in production.
6. **Fail fast on build issues.** If Docker build fails, fix immediately. Do not accumulate build debt.
