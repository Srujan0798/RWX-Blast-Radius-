# P08 — Runtime Execution Pipeline

## Verified runtime envelope

No network, 2 CPUs, 4 GB RAM, 3 minutes practice batch, 4.5 minutes final batch, user `nobody`, `HOME=/tmp`, read-only disk, empty 64 MB `/tmp`, maximum 256 processes. Exactly one output line per input commit.

```mermaid
flowchart TD
  A[Process starts] --> B[Load tests.json and metadata manifest]
  B --> C{Global input valid?}
  C -- No --> X[stderr diagnostic + controlled nonzero exit]
  C -- Yes --> D[Validate metadata hashes/schema]
  D --> E[Enumerate commit patch files]
  E --> F[Process each commit independently]
  F --> G[Read and parse unified diff]
  G --> H{Patch parsed and paths mapped?}
  H -- No --> R[Select all valid tests]
  H -- Yes --> I[Build ChangeFacts + risk flags]
  I --> J[Query direct/coverage/import/fixture evidence]
  J --> K[Optional AST/name evidence only if approved]
  K --> L[Union positive evidence]
  L --> M[Categorical risk widening]
  M --> N{Candidate set justified?}
  N -- No --> R
  N -- Yes --> O[Deduplicate and validate test IDs]
  R --> O
  O --> P[LPT virtual worker sweep k=1..8]
  P --> Q[Build output record]
  Q --> S[Independent record validation]
  S --> T[Write one JSON line to stdout]
  T --> U{More commits?}
  U -- Yes --> F
  U -- No --> V[Flush and exit]
```

Each patch is independent against the same pinned base. Cache immutable maps once per process; do not cache patch outcomes. Sort commits lexicographically for stable output. Stable unions, scheduler tie-breaks and serialization make runs deterministic.

`workers: []` is valid but safe only if no failing test exists. An empty candidate set is usually missing evidence, not proof of no impact. Default: widen to all tests. Comment-only changes are not guaranteed harmless.

Logs go to stderr only; stdout contains only valid JSON lines.
