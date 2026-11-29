# 10 — DETERMINISM AND REPRODUCIBILITY (VALIDATION STAGE J)

PROTOCOL: P09 | STAGE: J — Determinism and reproducibility | OWNER: AG-7 with AG-4
STATUS: PLANNED. The submission runs 3× and the middle total counts; one invalid run
voids everything. Determinism converts 3 runs into 1 meaningful measurement and makes
every ledger row auditable. This stage designs the experiments that FIND
nondeterminism, and the requirements that make the final submission reproducible and
auditable.

---

## 1. Determinism requirements (product-side, enforced by design per D-043/D-045)

| Requirement | Mechanism | Verification |
| --- | --- | --- |
| Stable ordering | commits sorted by patch stem; tests sorted ascending inside workers; dict iteration replaced by sorted/int-keyed structures | E-95 ordering audit |
| Deterministic graph traversal | fixed adjacency order (int ids), fixed tie-breaks in closures and propagation | E-95 |
| Stable worker assignment | deterministic LPT/k* with index-order tie-breaks; no wall-clock or hash-order influence | E-95 |
| Consistent JSON serialization | single serializer (M9), fixed key order, no float formatting variance (numbers are ints) | E-96 |
| No hidden state | /tmp empty at run start (official); program stateless across commits except read-only artifacts | E-94 |
| RNG absent | no randomness anywhere in the runtime path; no seed control needed — absence is the control | code audit + E-94 |
| Dependency version pinning | requirements.lock; Dockerfile base pinned by digest (python:3.13-slim@sha256:e48f59...); no floating tags; sqlglot at pin eb11aec | E-97 |
| Reproducible Docker builds | digest-pinned base; no network beyond allowed registries at build; timestamp-free artifacts (no embedded build time, no paths baked into binaries) | E-99 |
| Stable CPU measurements | median-of-3 discipline; CPU variance measured, not assumed | E-98 |

## 2. Nondeterminism-hunting experiment (E-94 — the byte-identity drill)

Protocol: identical image + identical /data mount → 3 consecutive runs → sha256 of
stdout each run. Any digest mismatch = nondeterminism found. On mismatch: bisect by
stage (E-79 phase timers), isolate (dict ordering? set iteration? float formatting?
environment-dependent import path?), fix, re-run. Acceptance: 3/3 identical digests on
sample batch AND 60-commit synthetic batch AND chaos-injected batch.

## 3. Stage J ledger (all PLANNED)

| ID | Hypothesis | Procedure | Metrics | Acceptance | Failure condition | Compliance |
| --- | --- | --- | --- | --- | --- | --- |
| E-94 | Repeated runs are byte-identical | §2 drill on 3 batch types | stdout digests ×3 | identical ×3 on all batches | any mismatch → determinism bug, P0-class (invalid-run risk) | no answers involved |
| E-95 | Ordering and traversal are stable | run with shuffled input file order / permuted dict construction in a dev harness | plan digests | plans invariant to input ordering | any variance → ordering leak | harness-only permutation; product untouched |
| E-96 | Serialization is stable | emit plans across 3 runs + across Python patch-level variants of the same 3.13 series | bytes, key order | identical bytes; fixed key order | variance → serializer bug | stdout purity maintained |
| E-97 | Dependency versions are fully pinned | audit Dockerfile + requirements.lock + sqlglot pin | pin inventory | zero floating tags; digest pin present; lockfile complete | any float → rebuild risk after cutoff (S009 rule) | build downloads only from allowed registries |
| E-98 | CPU measurements are stable enough for medians | 3-run CPU on fixed workload; report spread | CPU µs per run, spread % | spread documented; median-of-3 adopted; decisions use medians only | spread so large that target/cap decisions flip within 3 runs → margin widened | measured in official envelope only |
| E-99 | Environment rebuild is reproducible | fresh clone → build → run on a second machine/CI runner | image layer digests, stdout digest | behavior-identical (E-25 parity); artifacts identical modulo documented metadata | rebuild divergence → pinning gap | allowed-registries rule respected |

## 4. Output-difference impact assessment

Any detected nondeterminism is assessed against the official scoring function: (a) if
only SIMULATED seconds could change (plan change) → severity HIGH: a run-to-run plan
difference changes the score and can push a run out of the tie-band (D-016 earliness
loses meaning); (b) if only CPU changes → severity MEDIUM: median-of-3 absorbs noise,
but a spike run still inflates the median; (c) if only stderr changes → NONE (stdout
purity intact). Every E-94 finding gets one of these three classifications in the
ledger row.

## 5. Auditability of the final submission

Reproducibility dossier shipped with the repo (public, MIT, per S009/GATE 7): pinned
build recipe; artifact generation scripts; ledger excerpt with reproduction commands;
the E-94 byte-identity evidence for the exact submitted commit. Top entries are read
by organizers (S009) — the audit trail IS a competitive asset.

STATUS: Stage J PLANNED.
