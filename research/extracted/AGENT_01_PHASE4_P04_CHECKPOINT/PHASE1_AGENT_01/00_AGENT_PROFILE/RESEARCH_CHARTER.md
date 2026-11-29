# RESEARCH CHARTER — AGENT_01

## 1. The question this seat answers

> *Which track offers the strongest credible path to first place, and what is
> the shippable system that gets us there — and how do we know, before the
> cut-off, that it is working?*

## 2. Method

**Measurement before argument.** No track recommendation leaves this seat
without either (a) a reproduced measurement on that track's own data, or
(b) a documented statement that the measurement is impossible in the time
available — which is itself a finding and changes the scorecard.

**The smallest valid working experiment.** Before any architecture document is
written for a candidate track, the seat attempts the experiment the track's
scoring function makes decisive, using the organisers' own scorer on the
organisers' own sample data.

**Rejecting our own tools.** Import-graph reachability, file-level selection
and ML prioritisation were all measured and rejected against the actual cost
function. Rejections are recorded with their numbers, not deleted.

**Asymmetric cost is the whole design.** A missed failing test costs 300 s —
**2.9× the entire suite's recorded test time (103.047 s)**. That single ratio
determines the architecture: soundness first, precision second, and a
*tunable* insurance tier rather than a fixed strategy.

## 3. Standards of proof

| Claim type | Requirement |
|---|---|
| Official rule | Quoted from the organisers' own file, with retrieval time |
| Arithmetic | Reproducible from the official artefacts; agrees with the official scorer |
| Performance | Measured by the official scorer on the official sample set |
| Generalisation | Measured on a **held-out** set we built ourselves and labelled with the real test suite |
| Architecture | Shipped, and reproducible under the container's exact flags |

## 4. Stopping rule

An iteration ends when it either appends a **number** to the benchmark ledger
or records a **written reason** that it changed nothing. "Feels better" is not
a stopping reason.
