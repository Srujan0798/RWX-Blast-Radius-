# P08 — Compliance and Security

## Official RWX rules embedded in design

- Public GitHub repo with root Dockerfile; repo ≤20 MB.
- Build downloads only from public package registries, fixed-tag GitHub releases and pinned sqlglot commit; no team-controlled download endpoint.
- Runtime has no network; offline deterministic program.
- Runtime user `nobody`; read-only disk; 64 MB `/tmp`; max 256 processes.
- One JSON line per input commit; exact `commit`/`workers` shape; known unique commit/test IDs; no duplicate tests; ≤8 non-empty workers; stdout ≤2 MB and logs to stderr.
- Prohibited: answers solved ahead of time and looked up by patch or kind of edit.
- Permitted examples: maps from pinned base commit for coverage, imports and fixtures; build may run sqlglot tests to make coverage/import maps.
- Team's own repository/code; no sharing between teams; preserve submitted commits.
- MIT release requirement applies to hackathon-built work; audit third-party code/licenses.

## Artifact status

| Artifact | Status | Reason |
|---|---|---|
| `tests.json` runtime inventory | Allowed input | Official input |
| Test durations | Allowed input | Official input/scoring |
| Source file → test file coverage map | Explicitly permitted category | Record baseline provenance |
| Module import map | Explicitly permitted category | Record baseline provenance |
| Fixture/provider → consumer map | Explicitly permitted category | Record baseline provenance |
| Static AST interval index | Unresolved/approval gate | Baseline-derived but not named explicitly |
| Static symbol definition/use graph | Unresolved/approval gate | Exact artifact boundary needs clarification |
| NameRTS-style code/name graph | Unresolved/approval gate | Do not assume permitted solely because baseline-derived |
| Per-test dynamic accessed-name traces | Unresolved/high caution | May exceed ordinary coverage-map wording |
| Patch ID → failing tests | Prohibited | Direct answer lookup |
| Edit kind → failing tests | Prohibited | Direct answer lookup |
| Sample answers in runtime image | Prohibited/unsafe | Ground truth stays in local evaluator |

## Provenance requirements

Every product artifact states source commit, generation method, file hashes, schema version and evidence class. Scan for commit IDs, patch hashes or change-kind keys mapped to failing labels. Keep answers outside the product repo/image.

## Development safeguards

- One primary coding harness.
- Agent-specific worktrees/branches; no overlapping write ownership.
- Reviewers do not silently merge their own changes; A1 controls integration.
- Pin skill versions/commits; inspect skill scripts and licenses before running.
- Never expose API keys or secrets in prompts/logs.
- Restrict shell/filesystem permissions; destructive actions require owner approval.
- Keep source attribution/copyright notices. MIT release does not override upstream license conditions.

## Organizer clarifications

1. Are baseline AST/symbol/name indexes accepted as general baseline characterization, or only named coverage/import/fixture maps?
2. Are per-test dynamic coverage contexts allowed?
3. Are dynamic import traces/test-specific accessed-name summaries allowed?
4. Are compact transitive dependency closures allowed if generated only from baseline source?
5. What attribution/third-party licensing requirements apply to pre-existing modules?

Until clarified, optional metadata stays outside the competition image; use A+E+F.
