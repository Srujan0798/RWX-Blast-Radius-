# Runtime Data Flow Diagram

```mermaid
flowchart LR
    P["/data/commits/<id>.patch"] --> M2["M2: PatchParser"]
    T["/data/tests.json"] --> M1["M1: InputValidator"]
    META["/app/meta/*"] --> M1
    M1 -- "ValidatedEnv + TestCatalog" --> M4["M4: DependencyGraph"]
    M1 -- "TestCatalog" --> M6["M6: TestSelector"]
    M1 -- "Durations" --> M8["M8: WorkerScheduler"]

    M2 -- "ChangeSet" --> M3["M3: ChangeIntelligence"]
    M3 -- "ClassifiedChanges" --> M5["M5: ImpactAnalyzer"]
    M4 -- "Bitsets & Adjacency" --> M5

    M5 -- "ImpactEvidence" --> M7["M7: RiskFallbackEngine"]
    M3 -- "UncertaintyFlags" --> M7
    M7 -- "GuardedBitset + Tier" --> M6
    M6 -- "SelectedTests" --> M8
    M8 -- "WorkerAssignments" --> M9["M9: OutputSerializer"]
    M9 --> STDOUT["stdout: JSONL"]

    M10["M10: ErrorControl & Validator"] -. "Supervises & Tier-4 Fallback" .-> M2
    M10 -.-> M5
    M10 -.-> M9
    M10 -.-> STDERR["stderr: Logs"]
```
