# 01 — Individual Architectures A–H (Mermaid)
Edge labels are the data passed between components (inputs/outputs).

## A — Conservative file-level baseline
```mermaid
flowchart LR
  P["Patch parser<br/>in: diff bytes<br/>out: changed paths"] -->|paths| C["Path classifier<br/>out: module/test/fixture/other"]
  C -->|modules, fixtures| L["File map lookup<br/>in: module→test files, fixture→test files<br/>out: test numbers"]
  C -->|other| RA["RUN_ALL"]
  L -->|test set| F["Packer F<br/>out: workers"]
  RA -->|all tests| F
  F -->|workers| V["Validator + emitter<br/>out: JSON line"]
```

## B — AST static symbol reach
```mermaid
flowchart LR
  P["Patch applier (in memory)<br/>in: diff + base text<br/>out: new text"] -->|old/new text| D["AST differ<br/>out: changed symbols or NO_OP"]
  D -->|NO_OP| E0["emit []"]
  D -->|symbols| S["Static reach engine<br/>in: symbol graph, dispatch rules<br/>out: reached symbols"]
  S -->|reached symbols| T["Test index<br/>out: test numbers"]
  T -->|test set| F["Packer F"]
  S -->|unresolved dynamic construct| FB["Fallback A / RUN_ALL"]
```

## C — NameRTS-inspired name propagation
```mermaid
flowchart LR
  X["Element extractor<br/>in: patched files<br/>out: elements + checksums"] -->|modified elements M| G["Bipartite name/def graph walk<br/>in: graph, Visible, AN<br/>out: reached elements per test"]
  I["Invocation map (build)<br/>test → invoked functions"] -->|prune evidence| G
  G -->|tests with Reach ∩ M ≠ ∅| F["Packer F"]
  X -->|extraction error| FB["Fallback"]
```

## D — Hybrid coverage + static rules
```mermaid
flowchart LR
  P["Patch parser"] -->|hunks| SI["Span index lookup<br/>out: hunk class R1..R8"]
  SI -->|R1| CV["M_line lookup<br/>out: tests"]
  SI -->|R2| MU["M_module_users ∩ name readers"]
  SI -->|R3| OP["M_open lookup"]
  SI -->|R4/R5/R6| RL["test-edit / override / registry rules"]
  SI -->|R7| NOOP["T1 no-op check → []"]
  SI -->|R8| FB["Fallback"]
  CV & MU & OP & RL -->|test bitsets| U["Union + tier labels"] -->|S| F["Packer F"]
```

## E — Uncertainty tiers (policy over D)
```mermaid
flowchart LR
  EV["Rule hits + tier per hunk<br/>(from D)"] --> T{"max tier"}
  T -->|T1 / T1x| E0["emit []"]
  T -->|T2| INC["include S"]
  T -->|T3| CAP{"cost(S) > C_fallback − 2?"}
  CAP -->|no| INC
  CAP -->|yes| FB["Fallback"]
  T -->|T4| FB
```

## F — Scheduling
```mermaid
flowchart LR
  S["S + durations"] --> Z{"S empty?"}
  Z -->|yes| E0["[]"]
  Z -->|no| K["k sweep 1..8<br/>LPT / exact B&B"] -->|best packing| SF["Slack fill<br/>in: borderline tests<br/>out: workers (max load unchanged)"] --> V["Validator"]
```

## G — Incremental hybrid (collapses to D+E+F; see 08 §2)
```mermaid
flowchart LR
  B["Build caches<br/>(maps, sharded)"] -->|lazy shard load| R["One process per batch<br/>per-commit delta vs pinned base"] --> DEF["D → E → F"]
```

## H — Execute-to-certify (XC-lite)
```mermaid
flowchart LR
  S["Candidate S from D/E"] --> SP{"S_h = ∅ and budget ok?"}
  SP -->|no| OUT["emit S"]
  SP -->|yes| OV["Overlay in /tmp<br/>changed files + symlinks"] --> CH["Forked child runner<br/>assert sqlglot.__file__ in overlay"]
  CH -->|all pass| E0["emit []"]
  CH -->|any fail / timeout / assertion| OUT
```
