# Phase 2 Operating Blueprint — RWX

## Gate 0 — Choose host and lock workspace

**Owner:** A1 + team owner  
**Input:** Existing installed coding environment  
**Actions:** Confirm actual Claude Code/Grok/Hermes access; choose one primary host; create Git repo/worktrees; inspect official starter and scorer in Phase 2.  
**Pass:** One stable, reproducible workspace; no new harness installation required.

## Gate 1 — Initialize control plane

**Owner:** A1  
**Actions:** Create `AGENTS.md`, `tasks.yaml`, `DECISIONS.md`, `RISKS.md`, `runs/`, SQLite schema (or simpler JSON if SQLite adds friction), append-only JSONL log.  
**Pass:** Every task has owner, reviewer, dependencies, outputs and acceptance criteria.

## Gate 2 — Configure harness safeguards

**Owner:** A6 + A7  
**Actions:** Verify read-only agent mode, scoped write permissions, worktree isolation, pre-merge tests, no secret access, network controls.  
**Pass:** One test task demonstrates that a reviewer cannot modify the primary branch and worker cannot write outside its scope.

## Gate 3 — Define seven roles and route tasks

**Owner:** A1  
**Actions:** Create agent descriptions and model routing per P03/P04; use one agent per owned workstream.  
**Pass:** Work ownership and file paths do not conflict; high-risk tasks have independent reviewers.

## Gate 4 — Activate minimal skill set

**Owner:** A6  
**Actions:** Pin skill sources and versions; choose TDD/debug/review/graph exploration skills only as needed. Inspect any skill scripts and licenses.  
**Pass:** Each activated skill passes a trigger/usefulness test; unused skills remain inactive.

## Gate 5 — Baseline and experiment loop

**Owner:** A6 + A4  
**Actions:** Run official baseline and capture environment, scorer and output manifests. Execute Phase 2 experiment queue from P05.  
**Pass:** Repeatable runs and metrics recorded; no claims based on an unpinned run.

## Gate 6 — Development and integration loops

**Owners:** A2/A3/A4/A6; A7 review; A1 merge  
**Actions:** Separate worktrees, small diffs, targeted tests, independent review, full integrated scorer.  
**Pass:** No unresolved blocker, clean output validation, product remains compliant/offline.

## Phase 2 state files

Minimum:
- `AGENTS.md`
- `PROJECT_STATE.md`
- `DECISIONS.md`
- `RISKS.md`
- `tasks.yaml`
- `skills.lock.yaml`
- `tools.lock.yaml`
- `runs/manifest.jsonl`
- `benchmarks/`
- `reports/`

## Operational resource plan

- Local Mac: IDE, repository, AST/index scripts, small unit tests, documentation and integration.
- Remote high-tier model calls: architecture, complex debugging, independent reviews; no credentials in shared worktree.
- Local concurrency: keep bounded and observe memory; serialize full container/scorer runs if they contend for CPU.
- Native amd64 environment: use for final runtime timing and Linux-specific behavior.
- Storage: preserve at least sufficient free disk for Docker images, repository, test output and artifacts; do not let duplicate harness caches or all-model local weights consume the 512 GB SSD.

## Final submission gate

A1 checks exact selected commit, build reproducibility, repository/image size, stdout, no runtime network, runtime resource restrictions, scorer output and MIT licensing requirement under official event rules. A7 performs an independent clean-room audit.
