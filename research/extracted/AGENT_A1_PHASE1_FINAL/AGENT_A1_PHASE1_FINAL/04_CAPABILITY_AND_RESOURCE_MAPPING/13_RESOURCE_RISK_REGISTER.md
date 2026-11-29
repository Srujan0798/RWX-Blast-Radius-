# Resource Risk Register

- **RSK-P4-01:** Installing too many skills/harnesses wastes sprint hours. *Mitigation:* Install only the 7 core `Activate` tools; ignore the 20 rejected skills.
- **RSK-P4-02:** Local `coverage.py` per-test collection on all `sqlglot` tests may take >10 min if run inside every Docker build. *Mitigation:* Run once locally on `eb11aec`, compress to `<5 MB`, and commit to git (`SRC-02` explicitly endorses this).
- **RSK-P4-03:** `Headroom` / `Claude-Mem` misconfiguration could truncate critical tracebacks. *Mitigation:* Keep raw `make sample` logs on disk and use Headroom only for LLM context transport.
