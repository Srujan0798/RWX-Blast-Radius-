# 14 — COMPLIANCE AND SECURITY

P08 FILE 14 | AGENT A1 | 2026-11-21 | Protocol §3 Layer B ("respect every official runtime restriction")
+ §16 item 11. Rules VERIFIED (S002/S005/S047; kit README). Compliance posture inherits P07 D-039
boundary rulings and P04 D-020/D-028; nothing new is invented here — the architecture is mapped onto
the standing rulings.

## 1. Official restriction → enforcing component

| Official restriction | Enforcing component | Mechanism |
| --- | --- | --- |
| ≤ 20 MB repo, no submodules/LFS, maps as plain files | B9 packaging check | size assert + plain-file commit |
| Build: 10 min / 4 cores / 8 GB; registries-only downloads | B1–B6 + Dockerfile | digest-pinned base; requirements.lock exact; no team-controlled URLs |
| Runtime: no network | M1..M10 (stdlib + unidiff only; no sockets imported) | dependency whitelist (AD-06) + CI import check |
| Runtime: 2 cores / 4 GB / 3–4.5 min | 12_ budget + E-16/E-19 gates | single process; allocations with telemetry |
| Read-only disk; /tmp 64 MB | design: no writes except KB scratch | code review rule + chaos test |
| user nobody, HOME=/tmp | B9 chmod artifacts world-readable | kit README trap encoded as build check |
| ≤ 256 processes | single-process design (AD-12/05_ §4) | zero subprocesses |
| stdout ≤ 2 MB, UTF-8, no BOM, JSON-only | M9/M10 | buffered single write + pre-write validation |
| Output contract: ≤8 workers, no dup tests, every commit once | M8/M9/M10 | bitsets + assertions + fail-safe |
| No patch→tests / kind→tests lookup tables | artifact register (04_ §2) + audit | D-039 ruling; "top entries are read" documentation chain |
| One team; public repo retained; MIT-release | governance (P06 file 12) | submission checklist; zero-vendoring (D-028) |

## 2. Audit chain (designed for "top entries are read")

1. Every baked constant traces to a DECISIONS entry (AD-01..AD-14) and a RULE_PROVENANCE row
   (AG-3) with citation + experiment.
2. Every artifact's derivation is documented (04_ §2) and rebuildable from the pin (B8 replay).
3. Every selection carries provenance in the audit record (06_ §3) — measurable, explainable,
   challengeable in review.
4. Sample answers: dev-only; runtime has no mount; calibration outputs are aggregate thresholds
   (D-039).
5. Gray-zone posture (inherited): non-enumerated pin-derived artifacts documented + drop-ladder
   (UQ-23); P10 red-team re-runs the adversarial self-check before submission.

## 3. Security posture (competition context)

- No secrets in the repo or image (nothing to leak: the product needs no credentials).
- No telemetry, no network calls, no dynamic code execution beyond Python stdlib.
- Supply chain: PyPI pins + digest-pinned base; unidiff version fixed; no git submodules.
- Determinism as a security property: identical inputs → identical outputs, 3× runs.

## 4. Development/product wall (protocol §9 preview; detail in 16_/19_)

The agentic infrastructure (P06 harness, hooks, council, worktrees) never enters the image. The
product is: maps (A1..A8) + `selector/` package + Dockerfile + docs. Dev-time tooling lives in the
dev repo lane, not the submission tree (P06 Mode-7 wall, C-1..C-12).
