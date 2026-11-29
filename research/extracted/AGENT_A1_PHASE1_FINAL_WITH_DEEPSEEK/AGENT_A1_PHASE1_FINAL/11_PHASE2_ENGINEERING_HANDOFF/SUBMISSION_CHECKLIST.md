# Submission readiness checklist

## Repository and license
- [ ] Public GitHub repository exists and contains the exact release commit.
- [ ] Top-level Dockerfile and documented build path are present.
- [ ] MIT license file is present for original code as required; upstream notices are retained.
- [ ] Dependencies pinned; SBOM generated; unknown licenses resolved.
- [ ] Repository is within 20 MB and excludes caches, answer files and secrets.
- [ ] All commits preserved; no force-push / deleted history after scoring unless permitted.

## Runtime and output
- [ ] Runtime makes no network calls and installs no dependencies.
- [ ] Executes as required user, with read-only filesystem and bounded `/tmp` use.
- [ ] Runtime stays within 2 CPU / 4 GB and time/process constraints.
- [ ] Stdout contains only valid UTF-8 JSONL, exact keys, every commit, no duplicate IDs, ≤8 nonempty workers and ≤2 MB.
- [ ] Stable deterministic output across repeated runs.
- [ ] All three final image runs valid; official median total and rounding reproduced.
- [ ] User+system CPU included in measured total.

## Selection safety
- [ ] Zero known sample failing-test omissions.
- [ ] Unknown or unsupported patch paths widen or full-fallback.
- [ ] Coverage absence is never used as negative proof.
- [ ] Metadata base SHA and hashes validated.
- [ ] No sample answer data or derived lookup is included in product, build context or runtime.

## Final verification
- [ ] Clean clone and clean-room build succeed.
- [ ] Official scorer used on exact final image.
- [ ] Build/runtime versions and image digest recorded.
- [ ] FMEA and unresolved risks signed off by red-team reviewer.
- [ ] Final repository URL and immutable commit recorded by orchestrator.
