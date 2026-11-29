# 06 — Build-Time vs Runtime Boundary (and development vs product)
```mermaid
flowchart LR
  subgraph DEV["Development only (never shipped)"]
    H["P06 harness, SYN corpus, council, dashboards"]
  end
  subgraph BUILD["Docker build: 4 cores, 8 GB, 10 min, network"]
    I["install pinned sqlglot + deps"] --> CR["coverage run(s) with contexts,<br/>import hook, audit hook"]
    CR --> MAPS["maps: M_line, M_once, M_module_users, M_open, M_dialect, span index, heavy evidence, XC eligibility, flaky list"]
  end
  subgraph RUN["Runtime: 2 cores, 4 GB, 3 / 4.5 min, no network, read-only, /tmp 64 MB, user nobody"]
    SEL["selector process (stdlib)"] --> OUT["stdout lines"]
    SEL -. "optional XC children" .-> XC["forked runner on overlay"]
  end
  MAPS -->|read-only files in image| SEL
  H -. "designs, validates; not copied" .-> BUILD
```
The build is not charged (VF). Runtime CPU of every process is charged (VF).
