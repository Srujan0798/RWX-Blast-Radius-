# Evidence standard and classification

## Evidence classes

- **VERIFIED FACT (VF):** Directly supported by an official or directly inspectable source.
- **INDEPENDENTLY VERIFIED FACT (IVF):** Confirmed through multiple credible sources or independent reproduction.
- **TECHNICAL HYPOTHESIS (TH):** Plausible method awaiting experimental validation.
- **ASSUMPTION (A):** Unverified premise used temporarily for planning.
- **EXPERIMENTALLY VALIDATED (EV):** Reproduced under a recorded command, environment, code/input version and measurable output.
- **REJECTED (R):** Found unsuitable or contradicted; reason and evidence recorded.
- **UNKNOWN / UNVERIFIED (U):** Not yet established.

## Claim record format

For every important finding, record:

```yaml
claim_id: AG01-CLM-0001
statement: concise falsifiable statement
classification: VF | IVF | TH | A | EV | R | U
source_ids: [SRC-001]
source_location: section or page lines
access_date: YYYY-MM-DD
observed_value: exact value or concise extract
interpretation: what it means for selection
limitations: scope, time, or uncertainty
owner: AGENT_01
last_reviewed: YYYY-MM-DD
```

## Recommendation confidence

- **High:** Direct official support plus reproducible implementation/benchmark evidence.
- **Medium:** Official rules understood and multiple technical signals support the conclusion, but key performance/generalization unknowns remain.
- **Low:** Conclusion relies mainly on assumptions, incomplete data or untested hypotheses.

## Decision rule

A recommendation cannot be labeled high-confidence solely because several models agree. Confidence depends on source quality and the strength of the experiments.
