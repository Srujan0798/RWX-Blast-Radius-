# Product-Time Boundary — Offline RWX Submission

## Strict separation

```mermaid
flowchart LR
    subgraph DEV[Development-time — network/tools permitted under host policy]
      LLM[LLMs and model council]
      AG[Agents / harness / skills / MCP]
      RES[Research papers / docs]
      GIT[Git history / CI / scorer / profiler]
    end
    DEV -->|accepted source code + permitted baseline-derived artifacts only| PKG[Deterministic build / package]
    subgraph PROD[Product-time — official RWX sandbox]
      IN[Patch + tests.json]
      PAR[Patch parser / change extraction]
      IDX[Local permitted baseline maps]
      SEL[Deterministic impact + conservative selection]
      SCH[Score-aware worker partitioning]
      OUT[Strict JSONL output]
      IN --> PAR --> IDX --> SEL --> SCH --> OUT
    end
    PKG --> PROD
```

## Development-only components

- Claude/GPT/Kimi/etc. model APIs;
- AI council, agents and subagent runtimes;
- Hermes/Grok/DeepSeek/Claude harness binaries;
- MCP servers and external plugins;
- persistent conversational memory and vector stores;
- web search and remote research;
- GitHub/CI APIs;
- observability SaaS and remote telemetry.

These are not dependencies of the scored executable and must not be called at runtime.

## Product-time candidates (only after P02 compliance review)

- deterministic patch parsing;
- Python AST/symbol/import analysis;
- baseline-derived code/test/fixture/coverage/dependency metadata, if allowed;
- local graph traversal / indexes;
- conservative test selector;
- deterministic worker scheduling;
- strict input/output validation;
- necessary pinned libraries only.

## No-leakage and provenance gate

Every generated map must record:
- pinned baseline commit;
- source paths used;
- test suite / command used to derive it;
- tool versions;
- output hash;
- derivation command;
- review that it is a general baseline artifact, not a patch-to-failing-test answer table.

Never encode known sample patch identifiers or edit-kind → failure-test mappings. P02/P05 official constraints remain controlling. Unresolved rule interpretation must be escalated before an artifact is embedded.

## Packaging gate

Clean rebuild should prove:
- no network access at runtime;
- no LLM/API/MCP/agent framework dependency;
- only files and writable paths permitted by official runtime;
- exact CPU, memory, time, process and output constraints;
- deterministic output for fixed input;
- product container is Linux/amd64 compatible.
