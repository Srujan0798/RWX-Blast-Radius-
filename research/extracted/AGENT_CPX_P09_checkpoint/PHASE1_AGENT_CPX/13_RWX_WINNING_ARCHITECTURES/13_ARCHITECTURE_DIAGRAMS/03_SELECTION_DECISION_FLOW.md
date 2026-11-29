# 03 — Test-Selection Decision Flow
```mermaid
flowchart TD
  A["Commit patch"] --> B{"Patch parses and maps to known paths?"}
  B -->|no| FB["FALLBACK"]
  B -->|yes| C{"All changed .py AST+bytecode identical,<br/>no other file, no test reads the source?"}
  C -->|yes| E0["emit [] (T1)"]
  C -->|no| D["Classify hunks R1..R8"]
  D --> E{"Any R8?"}
  E -->|yes| FB
  E -->|no| F["S = union of R1–R6 test sets"]
  F --> G{"T3 cost > C_fallback − 2 s?"}
  G -->|yes| FB
  G -->|no| H{"S_h = ∅ and XC budget OK and XC enabled?"}
  H -->|no| PK["Pack S"]
  H -->|yes| I["XC-lite run of S_c"]
  I -->|all pass + checks OK| E1["emit [] (T1x)"]
  I -->|otherwise| PK
  FB --> PK2["Pack fallback set at best k"]
```
