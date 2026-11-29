# Phase 2 — baseline reproduction runbook

## Experiment B0: reproduce the official starter unchanged

**Inputs:** untouched starter archive; official Docker/build scripts; all official sample input files; exact scorer/evaluator; immutable archive/source hashes.

**Environment:** clean Linux/amd64-compatible container matching starter; resource limits and user matching official environment; network disabled for runtime; no code changes.

**Procedure:**
1. Hash the downloaded starter archive and every sample input.
2. Extract into a clean directory; record file inventory and Git state.
3. Read Makefile/README/Dockerfile and use only documented command(s). Public page lists `make sample`; confirm target and actual effect first.
4. Build unchanged and record build output, image digest, elapsed time and exit status.
5. Run the official sample three times where the official process permits; store exact stdout/stderr, exit code, scorer output, simulated total and charged container CPU separately.
6. Validate output contract independently and run the official scorer if supplied.
7. Compare reproduced simulated value with the public 1,614.1-second starter reference. Investigate any difference in test inventory, data revision, worker assignment, duration rounding or scorer version before changing code.
8. Confirm whether the reference includes CPU; the public page labels it simulated seconds, while the full formula adds selector CPU separately. Keep the ledgers separate.

## Required measurements

- Simulated test cost.
- Missed commit count / missed failing IDs using sample oracle outside product.
- User CPU and system CPU in container.
- Wall-clock runtime.
- Peak RSS, process count, output byte count, `/tmp` usage.
- Build duration and image/repo size (build CPU not charged).
- Output validity and deterministic repeatability.

## Expected output

Untouched baseline report, raw run artifacts, three-run comparison, exact scorer version and a decision to proceed or diagnose. Do not invent a target output beyond the documented reference; scorer details and samples control.

## Failure conditions

- Official invocation fails or cannot be identified.
- Output invalid under official scorer.
- Reference cannot be reproduced or difference unexplained.
- Input hashes differ from expected snapshot.
- Runtime requires forbidden network access.
- Results vary materially without explanation.

Do not begin selector feature work until B0 passes or the central orchestrator records an accepted baseline discrepancy.
