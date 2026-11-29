# P09 Completion Report

**Agent:** A1 — Independent Competition Selector & Strategic Analyst  
**Protocol:** P09 — Proof-of-Work, Benchmark Engineering & Experimental Validation  
**Status:** COMPLETE as an experimental planning dossier; no experiments were executed.

## Deliverables

- Baseline reproduction plan.
- Input/output contract test plan.
- Selection correctness and sample-label usage methodology.
- Safety validation catalogue.
- Candidate architecture comparison CSV.
- Ablation plan.
- Worker scheduling benchmark plan.
- CPU/memory/runtime profiling plan.
- Generalization and determinism plans.
- Adversarial test catalogue.
- Seven final acceptance gates.
- Priority queue.
- Benchmark ledger schema.
- Decision rules and Phase 2 validation runbook.
- Source traceability.

## Critical source verification

Official `SCORING.md` was directly reopened on 2026-11-21. The score uses integer-millisecond test durations, busiest virtual worker plus 2 seconds per non-empty worker, one 300-second penalty per missed commit, container user+system CPU seconds, and the middle of three valid runs rounded to one decimal half-up. The official page identifies a 1,614.1 simulated-second baseline and 30 sample commits with sample answers.

## Limits

No starter archive was unpacked or executed during P09. No local scorer was run. No test-answer labels were read for any benchmark. No simulated score, CPU, wall-time, memory or miss count is claimed. All experiment entries are PLANNED.

## Acceptance conclusion

P09 is complete as requested because the experiment architecture and reproducible runbook are specified. The actual experimental gates remain open and must be completed in Phase 2 before any architecture is described as validated.
