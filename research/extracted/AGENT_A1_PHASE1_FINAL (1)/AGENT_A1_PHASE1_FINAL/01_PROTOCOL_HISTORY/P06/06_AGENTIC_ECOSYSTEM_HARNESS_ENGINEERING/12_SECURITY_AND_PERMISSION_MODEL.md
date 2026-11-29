# Security and Permission Model

**Protocol:** P06
**Date:** 2026-11-21

---

## 1. Purpose

The security and permission model ensures that the agentic ecosystem operates within safe boundaries, protecting the codebase, credentials, and competition integrity. This is a development-process capability.

---

## 2. Threat Model

### Threat 1: Credential Exposure
Risk: API keys, tokens, or passwords stored in code or logs are exposed.
Mitigation: No credentials in code. All API keys stored in environment variables. No credential logging.

### Threat 2: Malicious Code Injection
Risk: An agent generates or imports code that is harmful, non-compliant, or contains backdoors.
Mitigation: All code reviewed by A2 (Quality Gate) before commit. No external dependencies without approval. Static analysis of all generated code.

### Threat 3: Data Leakage
Risk: Competition data (sample answers, test outcomes) is leaked outside the secure environment.
Mitigation: No data export except through official submission channels. No screenshots, copy-paste, or file transfers of competition data.

### Threat 4: Non-Deterministic Behavior
Risk: Randomness or time-dependent behavior causes inconsistent results.
Mitigation: All algorithms deterministic. Fixed seeds where needed. No time-dependent logic in selector.

### Threat 5: Rule Violation
Risk: Unintentional use of prohibited techniques (patch-to-test lookup tables, ML on sample commits).
Mitigation: Compliance audit (P07-12) for every submission. Code review checklist includes rule verification.

---

## 3. Permission Levels

| Level | Agents | Permissions |
|---|---|---|
| L0 - Read Only | A1 (Research) | Read codebase, read documentation, read research papers. No write access. |
| L1 - Code Generation | A4 (Implementation), A5 (Debugging) | Write code files, run tests, modify implementation. No commit to main without review. |
| L2 - Quality Gate | A2 (Quality Gate) | Approve/reject code changes. Run full validation suite. Merge to main. |
| L3 - Orchestration | A6 (Orchestration) | Trigger builds, run experiments, manage task queue. No direct code changes. |
| L4 - Submission | A3 (Submission) | Build Docker image, submit to competition. No code modification. |
| L5 - System | A7 (System) | Manage infrastructure, monitor resources, handle failures. No code or submission access. |

---

## 4. Code Review Checklist

Every code change must pass:
- No hardcoded test answers or patch-specific data
- No external dependencies beyond Python standard library at runtime
- No runtime network access
- Deterministic output (same input -> same output)
- No credentials or secrets in code
- All unit tests pass
- Output validation passes
- Docker build succeeds within 10 minutes
- Compliance with all 8 output rules
- No prohibited techniques (lookup tables, ML on samples)

---

## 5. Competition Integrity

STRICTLY PROHIBITED (immediate disqualification):
1. Hardcoding sample commit answers into the selector
2. Building patch-to-failing-test lookup tables
3. Training ML models on the 30 sample commit outcomes
4. Submitting code that accesses the network at runtime
5. Modifying the official evaluator or scoring mechanism
6. Sharing competition data with external parties
7. Using non-standard-library dependencies at runtime without permission

PERMITTED and encouraged:
1. General static analysis of the codebase
2. Coverage recording during build time
3. Precomputed dependency maps from baseline analysis
4. Hand-crafted heuristic rules calibrated on sample data
5. Deterministic mathematical optimization (scheduling)
6. Research-based algorithm adaptation (NameRTS, Ekstazi principles)
