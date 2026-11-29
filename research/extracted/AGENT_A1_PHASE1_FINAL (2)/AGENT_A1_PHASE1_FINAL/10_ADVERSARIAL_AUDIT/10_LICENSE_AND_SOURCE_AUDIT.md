# License and source compliance audit

## Findings

- Public paper text and repository source code have different reuse conditions. Reimplementing a described algorithm from a paper is not the same as copying its implementation.
- The 30-repository catalogue is a discovery inventory, not a record of installed tools or permission to copy code.
- Third-party dependency licenses must be collected from the exact versions resolved into the build, including transitive dependencies and bundled data.
- The challenge's public-repository / MIT submission requirement must be applied to original submission code; it does not automatically relicense third-party components or override their notices.
- No comprehensive dependency lockfile, installed environment, source checkout or complete license scan was available in Phase 1. Therefore this is a risk assessment, not a completed legal clearance.

## Required Phase 2 controls

1. Maintain an SBOM / dependency inventory with exact version, source URL, direct/transitive status and license identifier.
2. Preserve upstream copyright and license notices for any retained third-party code.
3. Prefer standard-library Python and small, auditable dependencies when feasible.
4. Do not copy repository snippets until license and attribution terms are checked.
5. Record separately whether an algorithm is paper-derived, independently implemented or code-derived.
6. Run an automated license scanner and manually review unknown, dual, copyleft, non-commercial, research-only and custom licenses.
7. Reconfirm public repository visibility and required MIT license at submission.

## Status

**UNRESOLVED:** exact license status for any not-yet-selected Phase 2 dependencies and all catalogued external repositories not installed or inspected at an exact revision. No third-party repository is asserted to be installed or redistributed in this archive.
