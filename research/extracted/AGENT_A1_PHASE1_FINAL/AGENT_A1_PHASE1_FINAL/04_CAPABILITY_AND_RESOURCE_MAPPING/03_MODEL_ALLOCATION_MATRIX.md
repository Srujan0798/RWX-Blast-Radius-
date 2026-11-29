# Model Allocation Matrix (No Fabricated Benchmarks)

| Task Tier | RWX Tasks | Required Intelligence | Tool Use | Context Need | Review Gate |
| --- | --- | --- | --- | --- | --- |
| **High-Intelligence (Council)** | NameRTS design, dynamic-dispatch/metaclass edge cases, unseen-commit red-teaming, final submission audit | Frontier (GPT / Claude / Kimi) | High | High | Cross-model adversarial review |
| **Medium-Tier (Specialists)** | AST diff parser, `coverage.py` mapper, LPT/MULTIFIT packer, synthetic patch generator | Mid/Fast Frontier | High | Medium | Automated `pytest` + Architect diff check |
| **Low-Cost Execution** | JSONL schema validation, repo size checks, `MANIFEST` updates, log formatting | Fast/Lightweight | Low-Med | Low | Deterministic script exit code |
