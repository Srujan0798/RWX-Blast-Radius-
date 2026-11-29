# 04 — Dependency Graph Representation
Nodes and edges actually used by CPX-1. Coverage edges are measured; the others are rules derived from source semantics.
```mermaid
flowchart LR
  T["Test ID (1620)"] -- "executed (M_line)" --> L["Source line (file,line)"]
  L -- "inside" --> EL["Element span (def/class/class-body stmt)"]
  T -- "imported (M_module_users)" --> M["Module"]
  T -- "opened/listed (M_open)" --> FX["Fixture path"]
  EL -- "reads name (co_names)" --> N["Class-body / module name (SharedVariable)"]
  N -- "defined in" --> M
  DL["Dialect name string"] -- "MODULE_BY_ATTRIBUTE" --> M
  EL -- "overrides (MRO)" --> EL2["Base element"]
```
Storage: each test set is a 1620-bit bitset (203 bytes). Line→bitset uses deduplicated bitset IDs (≈26k unique rows measured in E-P5-4).
