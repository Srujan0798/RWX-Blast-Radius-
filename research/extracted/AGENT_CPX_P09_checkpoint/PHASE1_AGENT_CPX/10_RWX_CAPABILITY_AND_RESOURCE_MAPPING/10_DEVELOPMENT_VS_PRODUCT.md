# 10 — Development-Time vs Product-Time Matrix

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. Rules referenced: 08/06 (A1–A7 allowed, P1–P5 prohibited/unresolved), 08/07 (runtime), V2 rule ("Do not embed the complete development AI infrastructure into the final competition product").

## Matrix

| Capability | Development-time role | Product-time | Justification |
| --- | --- | --- | --- |
| High-tier LLM reasoning | design, adversarial review, mutant-kind catalogue | **Not shipped.** The run has no network, so an API call is impossible. A local model is not justified: CPU is score, there is no CUDA, and "Top entries are read". | 08/07 (no network); 08/02 (CPU in score) |
| Multi-agent council | gates G1–G3 | **None** | V2 rule |
| Research papers | methods (08) | **Algorithms only**, re-implemented in stdlib: reverse closure, bitset union, LPT packing | ideas, not code |
| Skills (02) | agent discipline | **None** | none touches the product's runtime behaviour |
| MCP and plugins | local dev servers only | **None** | no network; arbitrary-code surface (S-075) |
| Harness (hooks, subagents) | build / test / eval loop | **Only the deterministic validator logic** (output contract checks) is reused inside the selector | the selector must self-check its stdout (08/04) |
| Graphs | G8 task DAG; G9 Graphify exploration | **G2 import, G3 symbol (if E-P4-4 passes), G4 coverage, G5 fixture** as data files; G6/G7 computed at run time | allowed A1–A4 |
| Memory | dossier + git | **Only precomputed maps from eb11aec**, with provenance. No labels, no corpus, no practice feedback. | P1–P4 |
| Orchestration | DAG, gates, retries | **Deterministic control flow** in the selector: no randomness, no time budgets in selection | D-13, D-17 |
| Mutation corpus | held-out evaluation (D-15) | **Never shipped**, not even in a summarised form | P4 (treated as prohibited) |
| Trained models | — | **Never shipped** | P5 (treated as prohibited) |
| coverage.py / sys.monitoring | build maps offline | **Not imported at run time** | CPU, and not needed |
| pytest at run time | — | **Only if E-P3-3 is adopted** (targeted dynamic verification, include-on-timeout, D-17) | allowed A6, charged CPU |

## Compliance issues (complete list I can identify)

| # | Issue | Where it could slip in | Control |
| --- | --- | --- | --- |
| C-1 | A map keyed by **edit kind** (e.g. "comment-only → none") | heuristics learned from sample labels | code review by A2 against 08/06 P3; keys must be code locations |
| C-2 | Patch fingerprints in shipped files (hash, commit id, literal sample hunks) | test fixtures, debug dumps | CI grep for 40-hex strings and sample patch lines in the image file list |
| C-3 | Mutation-outcome tables shipped as "priors" | corpus statistics turned into weights | D-08/D-15: only a handful of global numeric thresholds, each documented |
| C-4 | Shipped learned weights | "small model" for ranking | P5: forbidden for the product |
| C-5 | Run-time network | a dependency that phones home (telemetry, plugin) | `--network none` CI run; stdlib-only import audit |
| C-6 | Dev-tool residue in the image (Graphify JSON, `.claude/`, skills, CLAUDE.md) | `COPY . .` in the Dockerfile | explicit COPY allowlist; image file-list check |
| C-7 | Maps not reproducible from the pinned commit | hand-edited JSON | maps built only by a script that records commit, versions and command (08/06 §6.3) |
| C-8 | Non-determinism | set iteration order, time-based cut-offs, parallel races | sorted iteration; 5-run identical stdout test |
| C-9 | Writes outside /tmp, or > 64 MB in /tmp | bytecode caches, temp trees for dynamic checks | `--read-only --tmpfs /tmp:size=64m` CI run as `nobody` |
| C-10 | stdout pollution (> 2 MB or non-answer lines) | logging | logging to stderr only; 08/04 checklist |
| C-11 | Reused code without attribution | copied snippets from public repos or skills | README "reused code" section (RQ-36); we do not copy competitor code (P03 rule) |
| C-12 | Licence conflicts | AGPL code (e.g. OpenMontage), unlicensed files (Karpathy CLAUDE.md has no declared licence) | product code is ours (MIT). No third-party files are vendored. |
| C-13 | Graphify INFERRED edges entering a shipped map | "cross-check" turning into "copy" | G9 is never an input to the map builder. A3's builder imports only the stdlib. |
| C-14 | Using practice feedback as a lookup | repeated tuning on practice | O-6: practice = measurement. The held-out corpus is the selection metric (D-16). |

## Necessity test for anything that wants to ship
A component may enter the image only if all four hold:
1. It is needed for the selection or for output validity.
2. It runs offline, within 2 cores, 4 GB and a read-only disk.
3. It adds ≤ 10 ms CPU per commit, or it removes misses on the held-out corpus.
4. It is explainable from code structure at eb11aec.

Today, only the selector, its maps and the validator pass this test.
