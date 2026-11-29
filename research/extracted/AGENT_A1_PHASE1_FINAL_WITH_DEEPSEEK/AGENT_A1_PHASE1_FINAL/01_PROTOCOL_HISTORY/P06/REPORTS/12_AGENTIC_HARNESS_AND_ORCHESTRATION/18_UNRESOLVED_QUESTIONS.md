# P06 — Unresolved Questions and Verification Queue

| ID | Unknown | Why it matters | Verification needed | Owner / priority |
|---|---|---|---|---|
| U-01 | Which coding harness is actually installed and authenticated on the user's Mac? | Avoid costly harness switch | Inspect local CLI versions, config and one safe no-write task | Team owner/A1, P0 |
| U-02 | Actual access to Claude Code, Grok Build, Hermes, DeepSeek Harness and model endpoints | Do not assume accounts/quotas | Login/provider and usage check, without sharing secrets | Team owner, P0 |
| U-03 | Which model APIs are usable and within budget/limits? | Routing and parallelism | Run small structured tool/use test; record quotas and latency | A1, P0 |
| U-04 | Whether the primary host supports isolated worktrees and custom subagent permissions in installed version | Safe concurrent work | Verify version-specific capability | A6/A7, P0 |
| U-05 | Exact compatibility of the 30 image-listed skill repositories with the chosen host and current commit | Installation and conflict risk | Verify pin + host + sample skill invocation | A6, P1 |
| U-06 | Whether all chosen skills can be used under Buildathon licensing/distribution rules | Product code and licensing | Keep skills dev-only; audit generated code and dependencies | A7, P0 |
| U-07 | Docker Desktop availability and Buildx multi-platform builder setup | linux/amd64 package test | Check `docker version`, Buildx; run minimal target architecture probe | A6, P0 |
| U-08 | Native linux/amd64 timing environment availability | Emulated timing may mislead | Confirm cloud runner or official scoring platform; compare architecture | A6, P0 |
| U-09 | Whether the competition environment has any hidden runtime anti-cheat checks beyond P02 docs | Compliance | Recheck official rules in Phase 2 before final package | A1/A7, P0 |
| U-10 | Need for OpenTelemetry vs JSONL only | Avoid overengineering | Start JSONL; add OTel only if trace query needs it | A6, P2 |
| U-11 | SQLite single-writer vs JSON task file enough for 7 agents | Control-plane complexity | Choose simplest system that avoids state races | A1, P0 |
| U-12 | Whether any persistent-memory plugin is needed | Cross-session knowledge continuity | Test Git docs first; adopt memory only if retrieval is a demonstrated blocker | A1, P2 |

## Current verified boundary

Public docs establish features on paper, not the user's installation or entitlements. All four named ecosystems are investigated at documentation level only. No command was run on the user's Mac; no tool, extension, MCP server or plugin was installed or connected.
