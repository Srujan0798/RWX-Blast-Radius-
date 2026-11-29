# Integration Cost and Priority Register

Scales: complexity = Low / Medium / High; priority = P0 (must), P1 (valuable), P2 (optional), Reject (no RWX value).

| Capability | Complexity | Priority | Main integration cost | Decision |
|---|---|---|---|---|
| Official scorer / exact output validator | Medium | P0 | Starter inspection, fixtures, schema alignment | Mandatory |
| Small custom evaluation harness | Medium | P0 | Scripts, logs, reproducibility, cgroup metrics | Mandatory |
| Superpowers selected skills | Low | P0 | Install/pin, skill instructions, host validation | Adopt selectively |
| Matt Pocock TDD/debug/review skills | Low | P0 | Skill overlap and host configuration | Select complementary workflows |
| Graphify | Low–Medium | P1 | Python environment, parser fidelity, graph data size | Test as primary code-map option |
| Understand Anything | Medium | P1 | Multi-agent graph build, dashboard/runtime deps | Alternative to Graphify; optional cross-check |
| ECC | Medium–High | P1 | Broad configuration, hooks, agents and host-specific adapters | Select components only |
| Addy Agent Skills | Low–Medium | P1 | Skill choice and install compatibility | Choose TDD/review if not duplicated |
| Karpathy Skills / Ponytail | Low | P1 | Additional always-on instruction overlap | Merge principles into one concise project rule |
| Claude-Mem | Medium | P2 | Worker/service, provider, session recording/security | Git ledger first; optional after need established |
| GSD / BMAD | Medium–High | P2 | Large workflow surface/process overhead | Use planning concepts, not both full stacks |
| Hermes Agent | High | P2 | New runtime, permission model, providers, services | Study only if native harness is insufficient |
| DeepSeek Harness | High | P2 | Developer preview, plugin APIs, breaking changes | Not default for short competition work |
| Grok Build | Medium | P2 | Account/API entitlement, new CLI integration | Use only if already provisioned and demonstrably useful |
| Agent Reach / Last 30 Days | Medium | P2 | Auth, cookies/API credentials, data provenance | Optional research; no scoring/product use |
| Archify / Diagram Design | Low | P2 | Renderer/Node/browser dependencies | Docs only; skip if Markdown/Mermaid enough |
| UI/design/video/marketing tools | Variable | Reject | Irrelevant installation and context cost | Do not activate for RWX |

## Rule for adopting another tool

A tool is retained only if a bounded comparison demonstrates at least one of:
- more acceptance tests pass;
- a serious defect or false-negative risk is found earlier;
- research turnaround improves without loss of source quality;
- code review catches additional actionable defects;
- engineering time is reduced without increased rework;
- final artifact or run score demonstrably improves.

“More context”, “more agents”, star count or impressive demos are not sufficient acceptance criteria.
