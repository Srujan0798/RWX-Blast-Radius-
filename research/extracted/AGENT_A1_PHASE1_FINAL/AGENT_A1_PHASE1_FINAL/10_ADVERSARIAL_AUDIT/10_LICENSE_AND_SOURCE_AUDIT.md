# Adversarial Attack I — License & Source Compliance Audit

| Asset / Dependency | License | Usage Scope | Compliance Risk | Required Action |
| --- | --- | --- | --- | --- |
| **Our Submission Repo** | **MIT** (`VERIFIED` required) | Build + Runtime | Mandatory | Add root `LICENSE` (MIT). |
| [`tobymao/sqlglot`](https://github.com/tobymao/sqlglot) | **MIT** | Target repo | Compatible | Pin `eb11aec`; cite in `README.md`. |
| [`ZJU-CTAG/NameRTS`](https://github.com/ZJU-CTAG/NameRTS) | **Apache-2.0** (`VERIFIED`) | Academic reference only | **`SPECIFICATION VIOLATION` if code copied** | **100% clean-room MIT reimplementation**; cite [arXiv:2605.25356v1](https://arxiv.org/html/2605.25356v1) in `README.md`. |
| `coverage.py` / `pytest` | Apache-2.0 / MIT | **Build-time only** (not redistributed in runtime) | Low | Do not vendor `coverage.py` source into product repo; `pip install` in `Dockerfile` build stage only. |
| Layer B Runtime Deps | Python Stdlib | Runtime | Zero | Zero third-party runtime dependencies! |
