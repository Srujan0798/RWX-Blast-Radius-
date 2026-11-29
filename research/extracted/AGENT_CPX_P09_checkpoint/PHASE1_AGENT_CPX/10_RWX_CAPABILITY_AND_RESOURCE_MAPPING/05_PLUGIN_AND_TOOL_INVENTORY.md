# 05 — Plugin and Tool Inventory

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. The classes are the P04 evidence classes. "Team Mac" means the MacBook Pro M4 Pro. I have no access to it, so everything on it is UNTESTED unless the team confirms it.

## A. Verified in my sandbox (E-P4-0, `evidence/E-P4-0_sandbox_inventory.txt`)
| Tool | Version | Class | RWX use | Ships? |
| --- | --- | --- | --- | --- |
| Linux x86_64, 2 vCPU, ~7.8 GB RAM, 13 GB free | — | VERIFIED AVAILABLE | native-x86 Python CPU measurements (same ISA as the scorer, not the same image) | — |
| Python | 3.14.8 | VERIFIED AVAILABLE | map-builder prototyping, scorer | No: the product uses the image's Python. The labels were made on `python:3.13-slim` (08/07). |
| uv | 0.13.4 | VERIFIED AVAILABLE | install dev tools in isolation | No |
| Node / npm | 20.20.2 / 10.8.2 | VERIFIED AVAILABLE | needed only by npx-installed skills | No |
| git | 2.53.0 | VERIFIED AVAILABLE | worktrees, provenance | No |
| gh | 2.103.3, **not logged in** | VERIFIED AVAILABLE (no auth) | public API reads only | No |
| pytest / coverage.py | 9.2.0 / 7.17.4 (C ext.) | VERIFIED AVAILABLE | coverage-map prototype (pre-P01 IR-010) | pytest only as the scorer's tool. coverage.py is not used at run time. |
| Graphify | 0.9.114 | VERIFIED AVAILABLE (installed in P04, E-P4-2) | dev-time code graph of sqlglot | No |
| Docker / Podman | — | **NOT AVAILABLE** in sandbox | — | — |
| Bun / Cargo | — | NOT AVAILABLE | (gstack needs Bun; Grok Build source builds need Rust) | — |

## B. Team Mac (UNTESTED)
| Tool | Documented status | Class | RWX use |
| --- | --- | --- | --- |
| Docker Desktop for Mac (Apple silicon) | Rosetta 2 recommended. The "Use Rosetta for x86_64/amd64 emulation" setting is available with the Apple Virtualization framework VMM (S-078, S-081). Docker VMM does **not** support Rosetta, "so emulation of amd64 architectures is slow" (S-079). | COMPATIBLE, UNTESTED | build and run the image as `linux/amd64` for **correctness only** |
| docker buildx `--platform linux/amd64` | documented. QEMU "can be much slower than native builds" (S-080) | COMPATIBLE | reproduce the scorer's architecture |
| `--cpus`, `--memory` run flags | documented (S-082) | COMPATIBLE | mimic 2 cores / 4 GB |
| Claude Code CLI | install script, Homebrew or winget. npm install is deprecated (S-073) | COMPATIBLE, UNTESTED | primary coding harness (06) |
| Codex CLI | public, Apache-2.0 (S-074) | COMPATIBLE, UNTESTED | alternative harness / second model family |
| Grok Build (xAI CLI) | prebuilt binaries for macOS/Linux. MCP, skills, plugins, hooks and headless mode per README (S-072) | COMPATIBLE, UNTESTED | alternative harness |
| Hermes Agent | Linux/macOS installer. Subagents, cron, six terminal backends incl. Docker/SSH (S-070) | COMPATIBLE, UNTESTED | not needed (06) |
| DeepSeek Harness | **developer preview**, "THERE WILL BE COMPATIBILITY-BREAKING CHANGES" (S-071) | REJECTED for this window | — |

## C. MCP servers and plugins
| Item | Class | Decision |
| --- | --- | --- |
| MCP (spec 2026-07-28, JSON-RPC 2.0; hosts/clients/servers; tools/resources/prompts) | PUBLICLY AVAILABLE (S-075) | Use **only local stdio servers we can read**. The spec warns: "Tools represent arbitrary code execution and must be treated with appropriate caution" (S-075). |
| `graphify-mcp` (ships with Graphify) | VERIFIED AVAILABLE as a binary (E-P4-0); server behaviour UNTESTED | optional: lets agents query the dev-time sqlglot graph. Adopt only if agents re-read the same code often (measure tool calls per question). |
| GitHub MCP / connectors | UNTESTED; no connector evidence | not needed. `git` + public API are enough. |
| Official Claude plugin directory (`anthropics/claude-plugins-official`) | PUBLICLY AVAILABLE (S-096) | install path for Superpowers (`/plugin install superpowers@claude-plugins-official`, README) |
| Any runtime plugin / MCP in the product | **REJECTED** | the run has no network, and anything non-stdlib adds CPU and compliance surface (10) |

## D. Tooling recommendations (RECOMMENDED unless stated)
1. **Harness:** one primary harness (Claude Code) plus one second-family model for review via a separate CLI or API. Do not install Hermes, DeepSeek Harness or ECC (06, 12).
2. **Dev graph:** Graphify AST mode, no LLM layer. The product graph comes from our own stdlib scripts (E-P4-1).
3. **Coverage:** coverage.py with per-test contexts. Alternative: a `sys.monitoring` tracer (PEP 669, Python ≥ 3.12, S-083). Measure both in the labelling image at build time or offline. **Never at run time.**
4. **Containers:** Docker Desktop with the Apple Virtualization framework + Rosetta for correctness runs. A GitHub Actions `ubuntu-latest` runner (x64, 4 CPU, 16 GB, S-092) is the reproducible native-x86 build-and-time check.
5. **Remove after use:** `uv tool uninstall graphifyy` in the sandbox once Phase 2 no longer needs it, to keep a clean environment.
