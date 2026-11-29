# LICENSE AUDIT (P11 §7/§14) — consolidated

Authoritative records: 05_RESEARCH_AND_ALGORITHMS/13_REPRODUCIBILITY_AND_LICENSE_AUDIT.md
(P05 per-source audit) and 10_ADVERSARIAL_AUDIT/10_LICENSE_AND_SOURCE_AUDIT.md (P10
per-source audit + MIT release conformance). This file is the P11 synthesis and the
Phase 2 checklist anchor.

## Submission licensing (VERIFIED rules + decided posture)

1. The competition requires a public repository; our release is MIT with attribution
   retained for everything referenced (README credits + SOURCE_REGISTER.csv links).
2. ZERO-VENDORING LINE (P10, binding): research code is NOT copied into the product.
   NameRTS (Apache-2.0 with unfilled copyright field) and PyCG (no license) are cited
   and reimplemented-from-principle only where a rule cites them; paper ideas are fine,
   paper code is not.
3. sqlglot is CLONED at the pinned commit inside the official build allowlist
   (kit README: "sqlglot's own repository at the pinned commit") — never vendored into
   our tree.
4. Third-party skills/tools (04_ 02_THIRTY_SKILL_AUDIT.csv, 30/30 rows) are dev-time
   only; none enters the product tree; the 24 REJECTED verdicts stand, including all
   AGPL/proprietary/paid items (OpenMontage AGPLv3, Headroom paid product).
5. Catalogue duplicates and mismatches are logged decisions (D-023), not silent drops.

## Compliance surfaces carried into Phase 2

- No prohibited lookup tables (patch/kind -> tests) — spec violation class.
- UQ-23 posture: non-enumerated artifacts A5/A6/A7 carry a pre-committed drop-ladder
  (COR-08) so a hardening of the audit reading costs score, never compliance.
- Build network restricted to public registries; nothing from team-controlled addresses.
