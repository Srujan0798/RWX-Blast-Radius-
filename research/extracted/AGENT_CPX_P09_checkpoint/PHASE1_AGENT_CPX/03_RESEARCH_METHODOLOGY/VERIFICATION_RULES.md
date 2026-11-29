# Verification Rules

1. **Live over cached.** Competition pages are fetched with caching disabled. The retrieval time goes in the IR.
2. **Hash official artefacts.** A rule file whose hash changed is re-read in full and the diff is logged.
3. **Reproduce numbers.** A score, timing or count is only VERIFIED or EXPERIMENTALLY VALIDATED if I re-derive it or rerun it. The exact command goes in the IR.
4. **Separate environments.** Each result is tagged with its environment: `sandbox-py3.14`, `mac-arm64`, `docker-amd64-emulated`, `official-server`. Results do not transfer across tags without a note.
5. **Leaderboards.** Record team count, baseline and top entries with the retrieval time. The leading digits in board rows are rank numbers; confirm by checking score monotonicity. Never treat practice rank as a final-rank prediction.
6. **Outdated information.** Anything older than the last page re-fetch is presumed stale for live data (boards, team counts, queue). Rule files are presumed current until their hash changes.
7. **Contradictions.** When two sources disagree, both are recorded. Precedence follows SOURCE_VALIDATION.md. Unresolved conflicts become a risk entry.
8. **No fabricated results.** If a run did not happen, the IR says "not run".
