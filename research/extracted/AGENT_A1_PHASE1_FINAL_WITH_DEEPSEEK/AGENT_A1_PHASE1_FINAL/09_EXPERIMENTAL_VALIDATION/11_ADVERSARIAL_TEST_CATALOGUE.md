# Adversarial Test Catalogue

The following are **planned test cases**, not executed results. Synthetic malformed cases are internal robustness tests; they are not claims about the official input distribution.

| ID | Input / failure injection | Expected system behavior | Gate |
|---|---|---|---|
| ADV-01 | Malformed unified diff | Parser reports uncertainty; broad fallback for valid commit | Contract/safety |
| ADV-02 | Empty patch | Do not assume harmless; use structural policy, likely conservative candidates | Safety |
| ADV-03 | Comment-only change | Do not return no tests solely because no AST symbol changed; official page says not promised harmless | Safety |
| ADV-04 | File renamed between modules | Detect rename if parser supports; otherwise unknown path broad fallback | Safety |
| ADV-05 | Deleted function/class | Use old-side line/symbol spans; broaden if old symbol cannot resolve | Safety |
| ADV-06 | Shared variable changed | Expand to known usage/coverage relationships; unresolved usage broadens | Safety |
| ADV-07 | Import changed / alias / re-export | Include importer/dependent scope | Safety |
| ADV-08 | Cyclic imports | Traversal terminates with visited set/SCC-safe logic | Runtime |
| ADV-09 | Unknown symbol | Mark unresolved; do not prune based on absent node | Safety |
| ADV-10 | Dynamic attribute / reflection | Widen to module/file scope or all tests by policy | Generalization |
| ADV-11 | Decorator / descriptor change | Include decorated definitions and users conservatively | Generalization |
| ADV-12 | Monkey patch / callback registry | Mark dynamic uncertainty; broad fallback | Generalization |
| ADV-13 | Missing coverage record | Absence is not evidence of irrelevance; use alternate map or fallback | Safety |
| ADV-14 | Missing fixture map | Include tests under relevant fixture scope or broader fallback | Safety |
| ADV-15 | Stale metadata hash | Reject metadata and use validated broad fallback; do not continue with stale graph | Compliance |
| ADV-16 | All tests selected | Valid if IDs unique and count valid; score impact measured | Score |
| ADV-17 | No tests selected with non-empty answer | Offline scorer must show one 300s miss penalty for that commit | Scoring |
| ADV-18 | One failing test missed; several missed | Exactly one 300s commit miss penalty, but report all missed IDs | Scoring |
| ADV-19 | Test duration rounds at integer ms boundary | Use official `round(seconds*1000)` rule | Scoring |
| ADV-20 | One extreme-duration test | LPT places longest first and worker sweep evaluated | Scheduling |
| ADV-21 | Equal durations | Deterministic tie-breaking | Determinism |
| ADV-22 | Fewer tests than candidate workers | `k` never exceeds non-empty worker count | Contract |
| ADV-23 | Eight-worker boundary | Accept exactly eight non-empty; drop empty arrays before count | Contract |
| ADV-24 | Nine non-empty workers | Validator rejects | Contract |
| ADV-25 | Duplicate test across workers | Serializer/validator rejects | Contract |
| ADV-26 | Unknown test ID | Validator rejects; never emit unrecognized ID | Contract |
| ADV-27 | Missing patch file for listed commit | Controlled fatal / pre-output error; exact official expected handling to be checked in starter | Robustness |
| ADV-28 | Corrupt `tests.json` | Controlled fatal; do not fabricate tests | Robustness |
| ADV-29 | Missing optional metadata artifact | Broad fallback if core inventory valid | Recovery |
| ADV-30 | Read-only filesystem, empty tmp | Runs without writes or only permitted bounded tmp usage | Runtime |
| ADV-31 | Runtime network disabled | Completes without external service | Compliance |
| ADV-32 | Memory pressure | Avoid uncontrolled OOM; measure; simplify or broad fallback if possible | Runtime |
| ADV-33 | CPU budget saturation | Stay within runtime deadline; remove expensive layer | Runtime |
| ADV-34 | Serializer exception | Retry deterministic safe serialization path; never emit partial invalid JSON | Contract |
| ADV-35 | Stdout diagnostic contamination | Test catches invalid JSON; logs moved to stderr | Contract |
| ADV-36 | >2 MB stdout | Pre-submit validator rejects | Contract |

## Fallback invariant

For a fixed patch, if uncertainty increases, selected tests must be a superset or remain equal. A property-based test should assert this monotonicity across generated combinations of uncertainty flags.
