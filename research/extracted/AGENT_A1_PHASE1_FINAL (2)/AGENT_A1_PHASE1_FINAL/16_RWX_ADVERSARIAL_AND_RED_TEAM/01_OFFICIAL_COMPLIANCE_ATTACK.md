# P10 — Official Compliance Attack

**Sources rechecked:** official RWX challenge and scoring pages on 2026-11-21. Explicit rules are `SPECIFICATION FACT`; unmentioned artifact types are `UNKNOWN`.

| Component | Rule status | Attack assessment / action |
|---|---|---|
| Pinned sqlglot base `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` | Explicit build source | Pin exact SHA and verify source tree. |
| Baseline coverage map | Explicitly allowed | Generate during build; record test IDs, tool version and provenance. |
| Baseline import map | Explicitly allowed | Use pinned-source relationships; account for aliases and unresolved imports. |
| Baseline fixture map | Explicitly allowed | Preserve fixture/test provenance; include indirect and `conftest` behavior where resolvable. |
| Run sqlglot tests during build | Explicitly allowed | Build window is 10 minutes; make regeneration deterministic. |
| AST/symbol indexes | Not explicitly named in permitted-map examples | Treat as unresolved; clarify with organizer or omit from submission. |
| NameRTS accessed-name / bytecode maps | Not explicitly named; may rely on instrumentation | Higher compliance and Python-version risk; do not ship without written clarification. |
| Runtime tracing/probes | Not specifically resolved by explicit map examples | Avoid assuming permission; instrumentation may add CPU. |
| Sample answers | Evaluation-only | Keep outside repo, build context, generated maps and runtime. |
| Patch/edit-kind → failing-test lookup | Prohibited by ahead-of-time answer lookup rule | Reject categorically; no answer-derived fingerprints. |
| Runtime network/API/LLM | Runtime network prohibited | Product must be offline and deterministic. |
| Package registries / fixed-tag GitHub releases | Allowed sources as described | Pin versions/tags; preserve license notices. |
| Worker allocation | Up to 8 non-empty workers | Output virtual assignments; do not spawn processes solely to simulate them. |
| Stdout | Strict JSON lines only, ≤2 MB | Logs only to stderr; validate full batch before writing. |
| Submission | Public GitHub repository, top-level Dockerfile | Preserve every submitted commit; clean-room rebuild. |

## Hard limits

| Resource | Official limit |
|---|---:|
| Build | 4 cores, 8 GB RAM, 10 minutes |
| Runtime | 2 cores, 4 GB RAM |
| Runtime batch time | 3 minutes practice; 4.5 minutes final |
| Network | None at runtime |
| User / HOME | `nobody` / `/tmp` |
| Filesystem | Read-only; empty 64 MB `/tmp` |
| Processes | ≤256 |
| Repository | ≤20 MB |
| Stdout | UTF-8, valid JSON lines, ≤2 MB |

## Output-contract attack

The scorer checks JSON syntax; exact keys `commit` and `workers`; known unique commit IDs; list-of-lists of whole-number test IDs; known IDs; no duplicate tests; no more than eight non-empty workers after empty workers are dropped; and a line for every commit. UTF-8 is required, BOM is not stripped, and `NaN`/`Infinity` are invalid JSON. A final newline is accepted.

## Required compliance control

Every metadata artifact must record generating command, pinned inputs, tool versions and file hash. Before release, scan the repository, Docker context and image for answer files, derived lookup data, credentials and network dependencies.
